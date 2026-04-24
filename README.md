# Medical AI Agent 🏥

A full-stack application powered by AI that provides professional medical consultations through an interactive chat interface. This project combines a **React frontend** with a **FastAPI backend** using Groq's Llama 3.1 model for accurate and fast medical insights.

## 🌟 Features

- **AI-Powered Medical Consultations**: Real-time chat with an AI doctor powered by Groq's Llama 3.1 8B model
- **Session Management**: Maintains conversation history for each user session
- **Professional UI**: Clean and intuitive interface for symptom analysis
- **Response Accuracy**: Low temperature (0.2) ensures precise medical responses
- **CORS Enabled**: Seamless frontend-backend communication
- **Memory Storage**: In-memory chat history for session continuity

## 📁 Project Structure

```
medical-ai-agent/
├── backend/              # FastAPI Server
│   ├── main.py          # Main application file
│   ├── .env             # Environment variables
│   ├── requirements.txt  # Python dependencies
│   └── venv/            # Virtual environment
│
├── frontend/            # React Application
│   ├── src/
│   │   ├── App.js       # Main React component
│   │   ├── App.css      # Styling
│   │   ├── index.js     # Entry point
│   │   └── index.css    # Global styles
│   ├── package.json     # NPM dependencies
│   └── public/          # Static assets
│
└── README.md            # This file
```

## 🚀 Getting Started

### Prerequisites

- **Python 3.9+** (for backend)
- **Node.js 16+** (for frontend)
- **npm or yarn** (for package management)
- **Groq API Key** (free from [Groq Console](https://console.groq.com))

### Backend Setup

1. **Navigate to the backend directory:**
   ```bash
   cd backend
   ```

2. **Create a virtual environment:**
   ```bash
   python3 -m venv venv
   source venv/bin/activate  # On Windows: venv\Scripts\activate
   ```

3. **Install dependencies:**
   ```bash
   pip install -r requirements.txt
   ```
   
   Or install manually:
   ```bash
   pip install fastapi uvicorn langchain-groq python-dotenv
   ```

4. **Create a `.env` file in the backend directory:**
   ```
   GROQ_API_KEY=your_groq_api_key_here
   ```

   Get your Groq API key from [Groq Console](https://console.groq.com/api-keys)

5. **Run the backend server:**
   ```bash
   ./venv/bin/python3 -m uvicorn main:app --reload
   ```

   The backend will be available at `http://127.0.0.1:8000`

### Frontend Setup

1. **Navigate to the frontend directory:**
   ```bash
   cd frontend
   ```

2. **Install dependencies:**
   ```bash
   npm install
   ```

3. **Start the development server:**
   ```bash
   npm start
   ```

   The frontend will open at `http://localhost:3000`

## 🔧 Configuration

### Backend Configuration

- **Model**: Llama 3.1 8B (free tier by Groq)
- **Temperature**: 0.2 (for strict medical accuracy)
- **Port**: 8000 (default)

### Frontend Configuration

- **Backend URL**: `http://127.0.0.1:8000`
- **Default Session ID**: `user_alaa_01`
- **Port**: 3000 (default)

To change the backend URL, modify the API endpoint in [frontend/src/App.js](frontend/src/App.js):
```javascript
const res = await axios.post('http://YOUR_BACKEND_URL/consult', formData);
```

## 📚 API Endpoints

### POST `/consult`

Sends a message to the medical AI and receives a consultation response.

**Request Parameters:**
- `message` (string, required): Patient's symptom description or question
- `session_id` (string, optional): Session identifier for chat history (default: "default")

**Example Request:**
```bash
curl -X POST "http://127.0.0.1:8000/consult" \
  -H "Content-Type: application/x-www-form-urlencoded" \
  -d "message=I have a headache and fever" \
  -d "session_id=user_alaa_01"
```

**Example Response:**
```json
{
  "reply": "I understand you're experiencing a headache and fever. These symptoms often go together and can indicate several conditions... [full medical response]"
}
```

## 🎯 How It Works

1. **User Input**: Patient describes symptoms via the chat interface
2. **Frontend Processing**: React captures input and sends to backend API
3. **Backend Processing**: FastAPI receives the message and session ID
4. **AI Processing**: Groq's Llama model analyzes symptoms with medical context
5. **Response Generation**: AI provides professional, step-by-step guidance
6. **Memory Management**: Conversation stored in session history for context
7. **Display**: Response shown in chat interface with proper formatting

## 🛡️ Medical Disclaimer

⚠️ **Important**: 
- This application is designed for educational and informational purposes only
- It is **NOT** a substitute for professional medical diagnosis or treatment
- Always consult a qualified healthcare provider for medical advice
- The AI system includes this disclaimer in all responses

## 📦 Dependencies

### Backend
- `fastapi` - Modern web framework
- `uvicorn` - ASGI server
- `langchain` - LLM framework
- `langchain-groq` - Groq integration
- `python-dotenv` - Environment variable management

### Frontend
- `react` - UI library
- `react-scripts` - Build tools
- `axios` - HTTP client

## 🐛 Troubleshooting

### Backend Won't Start
- Ensure Groq API key is set in `.env`
- Check if port 8000 is not in use: `lsof -i :8000`
- Verify all dependencies: `pip install -r requirements.txt`

### Frontend Can't Connect to Backend
- Ensure backend server is running on `http://127.0.0.1:8000`
- Check CORS settings in `backend/main.py`
- Clear browser cache and try again

### API Key Errors
- Verify `GROQ_API_KEY` is correctly set in `.env`
- Get a new key from [Groq Console](https://console.groq.com/api-keys)
- Ensure .env file is in the backend directory

## 🚀 Production Deployment

For production use:

1. **Backend**:
   - Use a production ASGI server (Gunicorn + Uvicorn)
   - Set appropriate CORS origins (not `["*"]`)
   - Use environment-based configuration
   - Deploy to AWS, GCP, Azure, or Render

2. **Frontend**:
   - Build optimized version: `npm run build`
   - Deploy to Vercel, Netlify, or AWS S3
   - Update API endpoint to production backend URL

## 📝 License

This project is open source and available for educational purposes.

## 👨‍💻 Author

Developed by Alaa Abdallah

## 💬 Support

For issues or questions:
1. Check the troubleshooting section above
2. Review backend logs: `backend/*.log`
3. Check browser console for frontend errors (F12)
4. Ensure all prerequisites are installed

---

**Happy Consulting!** 🏥✨
