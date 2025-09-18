# 🎓 Course Helper Chatbot

A simple AI-powered chatbot designed to help MCA/Computer Science students with their studies. The chatbot can answer questions about various CS topics and provide study guidance.

## ✨ Features

- **Comprehensive Knowledge Base**: Covers OOP, Data Structures, Algorithms, Database, Networks, OS, and Software Engineering
- **Smart Question Matching**: Uses intelligent matching to find relevant answers
- **Web Interface**: Beautiful, responsive chat interface
- **Study Tips**: Provides study guidance and resource recommendations
- **Fallback Chat**: Uses BlenderBot for casual conversation when topic-specific answers aren't available

## 🚀 Quick Start

### 1. Install Dependencies
```bash
pip install -r requirements.txt
```

### 2. Run the Web Application
```bash
python app.py
```

### 3. Open Your Browser
Navigate to: `http://localhost:5000`

## 🎯 Usage

### Web Interface
- Open the web interface in your browser
- Start chatting about Computer Science topics
- Use the quick action buttons for common questions
- Click on suggestion chips for topic ideas

### Terminal Interface (Alternative)
```bash
python chatbot.py
```

## 📚 Topics Covered

- **Object-Oriented Programming**: OOP concepts, inheritance, polymorphism
- **Data Structures**: Arrays, linked lists, stacks, queues, trees
- **Algorithms**: Sorting, searching, recursion, complexity analysis
- **Database Management**: SQL, normalization, DBMS concepts
- **Computer Networks**: OSI model, TCP/IP, HTTP protocols
- **Operating Systems**: Process management, memory management, scheduling
- **Software Engineering**: SDLC, testing methodologies
- **Study Resources**: Tips, practice platforms, interview preparation

## 🛠️ Technical Details

- **Backend**: Flask web framework
- **AI Model**: BlenderBot-400M-distill for conversational AI
- **Frontend**: HTML, CSS, JavaScript with responsive design
- **Knowledge Base**: Dictionary-based with intelligent matching

## 📝 Example Questions

- "What is OOP?"
- "Explain data structures"
- "How does recursion work?"
- "What is database normalization?"
- "Study tips for CS"
- "Algorithm complexity"
- "Help with interview preparation"

## 🔧 Customization

### Adding New Topics
Edit `topic_knowledge.py` to add new questions and answers:

```python
knowledge_base = {
    "your new question": "Your detailed answer here",
    # ... existing entries
}
```

### Modifying the Interface
Edit `templates/index.html` to customize the web interface styling and layout.

## 📋 Requirements

- Python 3.7+
- Flask 2.2.0+
- Transformers 4.21.0+
- PyTorch 1.12.0+

## 🤝 Contributing

Feel free to contribute by:
- Adding more CS topics to the knowledge base
- Improving the web interface
- Adding new features
- Fixing bugs

## 📄 License

This project is open source and available under the MIT License.
