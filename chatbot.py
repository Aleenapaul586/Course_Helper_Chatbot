from transformers import BlenderbotTokenizer, BlenderbotForConditionalGeneration
from topic_knowledge import knowledge_base
import re
import random

class CourseHelperChatbot:
    def __init__(self):
        # Load BlenderBot
        model_name = "facebook/blenderbot-400M-distill"
        self.tokenizer = BlenderbotTokenizer.from_pretrained(model_name)
        self.model = BlenderbotForConditionalGeneration.from_pretrained(model_name)
        self.knowledge_base = knowledge_base
        self.chat_history = []
        
    def preprocess_input(self, user_input):
        """Clean and normalize user input"""
        # Remove extra spaces and convert to lowercase
        cleaned = re.sub(r'\s+', ' ', user_input.strip().lower())
        # Remove punctuation for better matching
        normalized = re.sub(r'[^\w\s]', '', cleaned)
        return cleaned, normalized
    
    def find_best_match(self, user_input):
        """Find the best matching question in knowledge base"""
        cleaned_input, normalized_input = self.preprocess_input(user_input)
        
        # Direct match
        if cleaned_input in self.knowledge_base:
            return self.knowledge_base[cleaned_input]
        
        # Partial match - check if any key contains the input
        for key in self.knowledge_base.keys():
            if normalized_input in key or any(word in key for word in normalized_input.split()):
                return self.knowledge_base[key]
        
        # Check for keywords
        keywords = {
            'oop': ['what is oop', 'explain oop concepts'],
            'data structure': ['what is data structure', 'explain array', 'what is linked list'],
            'algorithm': ['define algorithm', 'explain recursion', 'what is sorting'],
            'database': ['what is database', 'explain sql', 'what is normalization'],
            'network': ['what is computer network', 'explain osi model', 'what is tcp ip'],
            'os': ['what is operating system', 'explain process', 'what is memory management'],
            'study': ['study tips', 'coding practice', 'resources', 'interview preparation']
        }
        
        for keyword, questions in keywords.items():
            if keyword in normalized_input:
                return self.knowledge_base[questions[0]]
        
        return None
    
    def get_blenderbot_response(self, user_input):
        """Get response from BlenderBot for casual conversation"""
        inputs = self.tokenizer([user_input], return_tensors="pt")
        reply_ids = self.model.generate(
            **inputs,
            do_sample=True,
            top_k=50,
            top_p=0.95,
            temperature=0.7,
            max_length=100
        )
        bot_reply = self.tokenizer.decode(reply_ids[0], skip_special_tokens=True)
        return bot_reply
    
    def get_suggestions(self):
        """Provide topic suggestions to the user"""
        topics = [
            "OOP concepts", "Data Structures", "Algorithms", "Database", 
            "Computer Networks", "Operating Systems", "Software Engineering",
            "Study tips", "Coding practice", "Interview preparation"
        ]
        return f"💡 Try asking about: {', '.join(topics[:5])}"
    
    def show_help(self):
        """Show help information"""
        help_text = """
📚 Course Helper Chatbot - Your MCA Study Assistant

🎯 What I can help with:
• Computer Science concepts (OOP, Data Structures, Algorithms)
• Database and Networking topics
• Operating Systems and Software Engineering
• Study tips and resources
• Interview preparation guidance

💬 Example questions:
• "What is OOP?"
• "Explain data structures"
• "Study tips for CS"
• "Algorithm complexity"

Type 'help' for this message, 'suggestions' for topic ideas, or 'quit' to exit.
        """
        return help_text.strip()
    
    def chat(self):
        """Main chat loop"""
        print("🎓 Welcome to Course Helper Chatbot!")
        print("Your AI assistant for MCA/Computer Science studies")
        print("Type 'help' for guidance or 'quit' to exit.\n")
        
        while True:
            user_input = input("You: ").strip()
            
            if not user_input:
                continue
                
            if user_input.lower() == "quit":
                print("Bot: Thank you for using Course Helper! Good luck with your studies! 🎓👋")
                break
            
            if user_input.lower() == "help":
                print(self.show_help())
                continue
            
            if user_input.lower() == "suggestions":
                print("Bot:", self.get_suggestions())
                continue
            
            # Try to find answer in knowledge base
            bot_reply = self.find_best_match(user_input)
            
            if bot_reply:
                print("Bot:", bot_reply)
                # Add helpful suggestions
                if any(word in user_input.lower() for word in ['oop', 'data structure', 'algorithm']):
                    print("💡 Tip: Try asking for specific examples or more details!")
            else:
                # Use BlenderBot for casual conversation
                casual_response = self.get_blenderbot_response(user_input)
                print("Bot:", casual_response)
                print("Bot: I'm focused on Computer Science topics. Ask me about OOP, Data Structures, Algorithms, etc. Type 'help' for more guidance!")

def main():
    chatbot = CourseHelperChatbot()
    chatbot.chat()

if __name__ == "__main__":
    main()
