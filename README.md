# AI Chatbot with Gemini API

A full-stack AI chatbot application with Google Gemini API integration, conversation history, and search functionality.

## Features

✨ **Core Features:**
- 💬 Real-time chat with Google Gemini AI
- 📜 Persistent conversation history
- 🔍 Search past conversations
- 🗑️ Delete conversations
- 📱 Responsive design
- 🎨 Beautiful modern UI

## Tech Stack

- **Frontend:** HTML5, CSS3, Vanilla JavaScript
- **Backend:** Python Flask, Flask-CORS
- **AI:** Google Generative AI (Gemini)
- **Database:** SQLite
- **API:** RESTful API

## Project Structure

```
ai-chatbot-gemini/
├── app.py                 # Flask backend
├── index.html            # Frontend UI
├── requirements.txt      # Python dependencies
├── .env.example         # Environment variables template
├── chatbot.db           # SQLite database (auto-generated)
└── README.md           # This file
```

## Setup Instructions

### 1. Get Gemini API Key

1. Go to [Google AI Studio](https://makersuite.google.com/app/apikey)
2. Click "Create API key"
3. Copy your API key

### 2. Install Dependencies

```bash
# Clone the repository
git clone https://github.com/Omrajput149/ai-chatbot-gemini.git
cd ai-chatbot-gemini

# Create virtual environment (optional but recommended)
python -m venv venv

# Activate virtual environment
# On Windows:
venv\Scripts\activate
# On macOS/Linux:
source venv/bin/activate

# Install requirements
pip install -r requirements.txt
```

### 3. Configure Environment

```bash
# Create .env file
cp .env.example .env

# Edit .env and add your Gemini API key
# GEMINI_API_KEY=your_api_key_here
```

### 4. Run the Application

```bash
# Start the Flask backend
python app.py

# The backend will run on http://localhost:5000
```

Then open `index.html` in your web browser (or serve it with a local server):

```bash
# Using Python (in another terminal)
python -m http.server 8000

# Then visit http://localhost:8000
```

## API Endpoints

### Chat Endpoints

**Send Message**
```
POST /api/chat
Content-Type: application/json

{
  "message": "Your message here",
  "conversation_id": 1  // optional
}

Response:
{
  "response": "AI response",
  "conversation_id": 1,
  "timestamp": "2024-01-01T12:00:00"
}
```

**Get All Conversations**
```
GET /api/conversations

Response:
[
  {
    "id": 1,
    "title": "First message...",
    "created_at": "2024-01-01T12:00:00",
    "updated_at": "2024-01-01T12:05:00"
  }
]
```

**Get Specific Conversation**
```
GET /api/conversations/<conversation_id>

Response:
{
  "id": 1,
  "title": "First message...",
  "messages": [
    {"role": "user", "content": "Hello"},
    {"role": "assistant", "content": "Hi there!"}
  ],
  "created_at": "2024-01-01T12:00:00"
}
```

**Delete Conversation**
```
DELETE /api/conversations/<conversation_id>

Response:
{
  "message": "Conversation deleted"
}
```

**Search Conversations**
```
POST /api/search
Content-Type: application/json

{
  "keyword": "python"
}

Response:
[
  {
    "id": 1,
    "title": "python programming...",
    "created_at": "2024-01-01T12:00:00"
  }
]
```

**Health Check**
```
GET /api/health

Response:
{
  "status": "ok"
}
```

## Usage

1. **Start a New Chat:** Click "New Chat" button in the sidebar
2. **Send a Message:** Type your message and press Enter or click Send
3. **View History:** All conversations are saved and displayed in the sidebar
4. **Search Conversations:** Use the search box to find past conversations
5. **Delete a Chat:** Click the Delete button next to a conversation

## Features Explained

### 🔄 Persistent Conversations
- All conversations are stored in SQLite database
- Each conversation maintains full message history
- Auto-saves on every message

### 🔍 Search Functionality
- Search conversations by keywords
- Search across conversation titles
- Results sorted by most recent

### 💾 Database Schema
```
conversations table:
- id (INTEGER PRIMARY KEY)
- title (TEXT) - First 50 chars of first message
- messages (TEXT) - JSON array of messages
- created_at (TIMESTAMP)
- updated_at (TIMESTAMP)

Message format:
{
  "role": "user" | "assistant",
  "content": "message text"
}
```

## Troubleshooting

### "GEMINI_API_KEY not found"
- Make sure `.env` file exists with `GEMINI_API_KEY=your_key`
- Verify your API key is valid

### CORS Error
- Ensure Flask-CORS is installed
- Backend should allow requests from frontend

### Database Errors
- Delete `chatbot.db` to reset database
- Database will be auto-created on first run

### Frontend not loading responses
- Check that backend is running on port 5000
- Verify network tab in browser dev tools
- Check Flask console for errors

## Deployment

### Deploy Backend (Heroku, Render, etc.)
```bash
# Make sure requirements.txt is up to date
pip freeze > requirements.txt

# Add Procfile for deployment
echo "web: python app.py" > Procfile
```

### Deploy Frontend (GitHub Pages, Netlify, etc.)
- Upload `index.html` to your hosting service
- Update `API_URL` in `index.html` to point to deployed backend

## Future Enhancements

- [ ] User authentication and accounts
- [ ] Conversation tags/categories
- [ ] Export conversations to PDF
- [ ] Voice input/output
- [ ] Dark/Light theme toggle
- [ ] Conversation sharing
- [ ] Multiple AI model support

## License

This project is open source and available under the MIT License.

## Support

For issues and questions:
1. Check the Troubleshooting section
2. Review the GitHub issues
3. Create a new issue with details

## Credits

- Built with [Google Generative AI](https://ai.google.dev/)
- UI inspired by modern chat applications
- Created as a college project

---

Made with ❤️ by Omrajput149
