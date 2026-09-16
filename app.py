from flask import Flask, request, jsonify
from flask_cors import CORS
import google.generativeai as genai
import sqlite3
import os
from datetime import datetime
from dotenv import load_dotenv
import json

load_dotenv()

app = Flask(__name__)
CORS(app)

# Configure Gemini API
API_KEY = os.getenv('GEMINI_API_KEY')
if not API_KEY:
    raise ValueError("GEMINI_API_KEY not found in .env file")

genai.configure(api_key=API_KEY)

# Database setup
DATABASE = 'chatbot.db'

def init_db():
    """Initialize database with conversations table"""
    conn = sqlite3.connect(DATABASE)
    c = conn.cursor()
    c.execute('''CREATE TABLE IF NOT EXISTS conversations
                 (id INTEGER PRIMARY KEY AUTOINCREMENT,
                  title TEXT,
                  messages TEXT,
                  created_at TIMESTAMP,
                  updated_at TIMESTAMP)''')
    conn.commit()
    conn.close()

def get_db_connection():
    """Get database connection"""
    conn = sqlite3.connect(DATABASE)
    conn.row_factory = sqlite3.Row
    return conn

@app.route('/api/chat', methods=['POST'])
def chat():
    """Send message and get AI response"""
    try:
        data = request.json
        user_message = data.get('message')
        conversation_id = data.get('conversation_id')
        
        if not user_message:
            return jsonify({'error': 'No message provided'}), 400
        
        # Get conversation history
        messages = []
        if conversation_id:
            conn = get_db_connection()
            c = conn.cursor()
            c.execute('SELECT messages FROM conversations WHERE id = ?', (conversation_id,))
            row = c.fetchone()
            conn.close()
            if row:
                messages = json.loads(row['messages'])
        
        # Build conversation history for context
        chat_history = []
        for msg in messages:
            chat_history.append({
                "role": msg['role'],
                "parts": [msg['content']]
            })
        
        # Add current user message
        chat_history.append({
            "role": "user",
            "parts": [user_message]
        })
        
        # Get response from Gemini
        model = genai.GenerativeModel('gemini-pro')
        response = model.generate_content(
            contents=chat_history
        )
        
        ai_response = response.text
        
        # Save to database
        conn = get_db_connection()
        c = conn.cursor()
        
        # Add messages to history
        messages.append({'role': 'user', 'content': user_message})
        messages.append({'role': 'assistant', 'content': ai_response})
        
        if conversation_id:
            # Update existing conversation
            c.execute('UPDATE conversations SET messages = ?, updated_at = ? WHERE id = ?',
                     (json.dumps(messages), datetime.now(), conversation_id))
        else:
            # Create new conversation
            title = user_message[:50] + '...' if len(user_message) > 50 else user_message
            c.execute('INSERT INTO conversations (title, messages, created_at, updated_at) VALUES (?, ?, ?, ?)',
                     (title, json.dumps(messages), datetime.now(), datetime.now()))
            conversation_id = c.lastrowid
        
        conn.commit()
        conn.close()
        
        return jsonify({
            'response': ai_response,
            'conversation_id': conversation_id,
            'timestamp': datetime.now().isoformat()
        })
    
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@app.route('/api/conversations', methods=['GET'])
def get_conversations():
    """Get all conversations"""
    try:
        conn = get_db_connection()
        c = conn.cursor()
        c.execute('SELECT id, title, created_at, updated_at FROM conversations ORDER BY updated_at DESC')
        conversations = c.fetchall()
        conn.close()
        
        return jsonify([dict(conv) for conv in conversations])
    
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@app.route('/api/conversations/<int:conv_id>', methods=['GET'])
def get_conversation(conv_id):
    """Get specific conversation with all messages"""
    try:
        conn = get_db_connection()
        c = conn.cursor()
        c.execute('SELECT id, title, messages, created_at FROM conversations WHERE id = ?', (conv_id,))
        conversation = c.fetchone()
        conn.close()
        
        if not conversation:
            return jsonify({'error': 'Conversation not found'}), 404
        
        return jsonify({
            'id': conversation['id'],
            'title': conversation['title'],
            'messages': json.loads(conversation['messages']),
            'created_at': conversation['created_at']
        })
    
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@app.route('/api/conversations/<int:conv_id>', methods=['DELETE'])
def delete_conversation(conv_id):
    """Delete a conversation"""
    try:
        conn = get_db_connection()
        c = conn.cursor()
        c.execute('DELETE FROM conversations WHERE id = ?', (conv_id,))
        conn.commit()
        conn.close()
        
        return jsonify({'message': 'Conversation deleted'})
    
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@app.route('/api/search', methods=['POST'])
def search_conversations():
    """Search conversations by keyword"""
    try:
        data = request.json
        keyword = data.get('keyword', '')
        
        if not keyword:
            return jsonify({'error': 'No keyword provided'}), 400
        
        conn = get_db_connection()
        c = conn.cursor()
        c.execute('SELECT id, title, created_at FROM conversations WHERE title LIKE ? ORDER BY updated_at DESC',
                 ('%' + keyword + '%',))
        conversations = c.fetchall()
        conn.close()
        
        return jsonify([dict(conv) for conv in conversations])
    
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@app.route('/api/health', methods=['GET'])
def health():
    """Health check endpoint"""
    return jsonify({'status': 'ok'})

if __name__ == '__main__':
    init_db()
    port = int(os.getenv('FLASK_PORT', 5000))
    app.run(debug=True, port=port)
