from voice_utils.speech_to_text import listen
from voice_utils.text_to_speech import speak
from nlp_model.model_training import predict_intent
import json

def load_knowledge_base():
    with open('knowledge_base/farming_data.json', 'r') as f:
        return json.load(f)

def main():
    knowledge_base = load_knowledge_base()
    
    while True:
        # Listen to user input
        user_input = listen()
        if not user_input:
            continue
        
        # Predict intent
        intent = predict_intent(user_input)
        
        # Get response from knowledge base
        response = knowledge_base.get(intent, "I'm not sure how to help with that.")
        speak(response)

if __name__ == "__main__":
    main()