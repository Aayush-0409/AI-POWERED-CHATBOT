import nltk
import random

# Download required NLTK data
nltk.download('punkt')

# Sample responses for basic questions
faq_responses = {
    "hello": ["Hi there!", "Hello!", "Hey!"],
    "how are you": ["I'm good, thanks!", "Doing great!", "All good here."],
    "what is your name": ["I'm your assistant.", "Call me ChatBot."],
    "bye": ["Goodbye!", "See you later!", "Bye! Have a nice day!"],
    "default": ["Sorry, I didn't understand that.", "Can you please rephrase?", "I'm not sure what you mean."]
}

def generate_response(user_input):
    user_input = user_input.lower()
    for question in faq_responses:
        if question in user_input:
            return random.choice(faq_responses[question])
    return random.choice(faq_responses["default"])
