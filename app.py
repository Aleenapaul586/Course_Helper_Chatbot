from flask import Flask, render_template, request, jsonify
from chatbot import CourseHelperChatbot
import json

app = Flask(__name__)

# Initialize the chatbot
chatbot = CourseHelperChatbot()

@app.route('/')
def index():
    """Serve the main chat interface"""
    return render_template('index.html')

@app.route('/chat', methods=['POST'])
def chat():
    """Handle chat messages"""
    try:
        data = request.get_json()
        user_message = data.get('message', '').strip()
        
        if not user_message:
            return jsonify({'response': 'Please enter a message!'})
        
        # Handle special commands
        if user_message.lower() == 'help':
            response = chatbot.show_help()
        elif user_message.lower() == 'suggestions':
            response = chatbot.get_suggestions()
        else:
            # Try to find answer in knowledge base
            bot_reply = chatbot.find_best_match(user_message)
            
            if bot_reply:
                response = bot_reply
                # Add helpful tips for certain topics
                if any(word in user_message.lower() for word in ['oop', 'data structure', 'algorithm']):
                    response += "\n\n💡 Tip: Try asking for specific examples or more details!"
            else:
                # Use BlenderBot for casual conversation
                casual_response = chatbot.get_blenderbot_response(user_message)
                response = casual_response + "\n\nI'm focused on Computer Science topics. Ask me about OOP, Data Structures, Algorithms, etc. Type 'help' for more guidance!"
        
        return jsonify({'response': response})
    
    except Exception as e:
        return jsonify({'response': f'Sorry, I encountered an error: {str(e)}'})

@app.route('/suggestions')
def get_suggestions():
    """Get topic suggestions"""
    suggestions = [
        "What is OOP?", "Explain data structures", "What is recursion?",
        "Database normalization", "OSI model layers", "Study tips",
        "Algorithm complexity", "Process scheduling", "Software testing"
    ]
    return jsonify({'suggestions': suggestions})

if __name__ == '__main__':
    print("🚀 Starting Course Helper Chatbot Web Server...")
    print("📱 Open your browser and go to: http://localhost:5000")
    app.run(debug=True, host='0.0.0.0', port=5000)
