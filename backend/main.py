import os
from dotenv import load_dotenv
from fastapi import FastAPI, Form
from fastapi.middleware.cors import CORSMiddleware

# LangChain & Groq Imports
from langchain_groq import ChatGroq
from langchain_core.messages import HumanMessage, SystemMessage
from langchain_core.chat_history import InMemoryChatMessageHistory

# 1. Load environment variables from .env
load_dotenv()

app = FastAPI()

# 2. Enable CORS for React Frontend communication
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
)

# 3. Initialize the Groq Cloud Model (Using Llama 3.1 8B)
# This model is free, fast, and currently supported by Groq.
llm = ChatGroq(
    model_name="llama-3.1-8b-instant", 
    groq_api_key=os.getenv("GROQ_API_KEY"),
    temperature=0.2 # Strict temperature for better medical accuracy
)

# 4. Chat History Management (Memory)
sessions_history = {}

def get_history(session_id: str):
    if session_id not in sessions_history:
        sessions_history[session_id] = InMemoryChatMessageHistory()
    return sessions_history[session_id]

# 5. The Main Endpoint for Medical Consultation
@app.post("/consult")
async def medical_consult(message: str = Form(...), session_id: str = Form("default")):
    
    # Retrieve existing chat history for this user
    history = get_history(session_id)
    
    # Define the System Persona
    system_prompt = SystemMessage(content=(
        "You are a professional Medical Assistant Agent. "
        "Your goal is to help patients analyze their symptoms with empathy. "
        "Follow these rules strictly: "
        "1. Speak like a real doctor (Professional & Empathetic). "
        "2. Guide the user step-by-step; do not jump to conclusions. "
        "3. If symptoms are vague, ask relevant follow-up questions. "
        "4. MANDATORY: Always include this disclaimer: 'This is not a medical diagnosis. Consult a doctor.' "
        "5. Keep responses concise and structured."
    ))
    
    # Prepare the messages sequence (System + History + Current Message)
    messages = [system_prompt]
    messages.extend(history.messages) # Add previous conversation context
    messages.append(HumanMessage(content=message))

    # Invoke the model via Groq Cloud
    try:
        response = llm.invoke(messages)
        
        # Save the interaction to memory
        history.add_user_message(message)
        history.add_ai_message(response.content)
        
        return {"reply": response.content}
    
    except Exception as e:
        return {"reply": f"Sorry, I encountered an error: {str(e)}"}

