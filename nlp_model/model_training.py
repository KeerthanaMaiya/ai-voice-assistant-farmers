import tensorflow as tf
from tensorflow.keras.models import Sequential
from tensorflow.keras.layers import Dense, Embedding, LSTM

def create_model(vocab_size, embedding_dim, max_length):
    model = Sequential([
        Embedding(vocab_size, embedding_dim, input_length=max_length),
        LSTM(128),
        Dense(64, activation='relu'),
        Dense(32, activation='relu'),
        Dense(6, activation='softmax')  # 6 intents
    ])
    return model

def predict_intent(text_input):
    # This is a placeholder function
    # In real implementation, you would process the text and use your model
    intents = ['weather', 'pests', 'crops', 'prices', 'soil', 'irrigation']
    # Simple keyword matching for demonstration
    text_lower = text_input.lower()
    if 'weather' in text_lower:
        return 'weather'
    elif 'pest' in text_lower:
        return 'pests'
    elif 'crop' in text_lower:
        return 'crops'
    elif 'price' in text_lower:
        return 'prices'
    elif 'soil' in text_lower:
        return 'soil'
    elif 'water' in text_lower or 'irrigation' in text_lower:
        return 'irrigation'
    else:
        return 'unknown'