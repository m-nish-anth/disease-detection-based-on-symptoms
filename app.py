# ==========================================
# ULTIMATE DISEASE PREDICTION ENGINE (MODERN FIX)
# ==========================================
import os
import random
import numpy as np
import tensorflow as tf

# 1. LOCK SEEDS (Reproducibility)
# Note: We REMOVED the "Legacy Keras" flag to fix the AttributeError.
np.random.seed(42)
random.seed(42)
tf.random.set_seed(42)

# ==========================================
# 2. IMPORTS
# ==========================================
import pandas as pd
from flask import Flask, render_template, request, jsonify
from tensorflow.keras.layers import Dense, Dropout, BatchNormalization
from tensorflow.keras.callbacks import EarlyStopping
from tensorflow.keras.models import load_model
from sklearn.preprocessing import LabelEncoder
from tensorflow.keras.utils import to_categorical
from itertools import combinations
import nltk
from nltk.stem import WordNetLemmatizer
from nltk.tokenize import RegexpTokenizer
from nltk.corpus import wordnet

# Connect to Gemini Doctor Module (Graceful Fallback)
try:
    from Treatment import diseaseDetail
except ImportError:
    def diseaseDetail(x): return f"Treatment info for {x} is currently unavailable."

# Initialize Flask
app = Flask(__name__)

# --- CONFIGURATION & GLOBALS ---
nltk.download('stopwords', quiet=True)
nltk.download('wordnet', quiet=True)
nltk.download('omw-1.4', quiet=True)

# Global State
model = None
lb = LabelEncoder()
dataset_symptoms = []
lemmatizer = WordNetLemmatizer()
splitter = RegexpTokenizer(r'\w+')

# Path Configuration (Dynamic & Modern)
BASE_DIR = os.path.dirname(os.path.abspath(__file__))
DATA_DIR = os.path.join(BASE_DIR, 'data_files', 'processed_data')
# CHANGED: Using .keras extension for modern TensorFlow compatibility
MODEL_PATH = os.path.join(BASE_DIR, 'model_brain.keras') 

# ==========================================
# 3. ADVANCED NLP ENGINE (Offline)
# ==========================================
def get_synonyms(term):
    """Retrieves synonyms using WordNet (Offline/Fast)."""
    synonyms_set = set()
    for syn in wordnet.synsets(term):
        for lemma in syn.lemmas():
            cleaned_lemma = lemma.name().replace('_', ' ').lower()
            synonyms_set.add(cleaned_lemma)
    return synonyms_set

def preprocess_input(user_input):
    """Tokenizes and lemmatizes user input."""
    processed = []
    if not user_input: return []
    
    for sym in user_input.split(','):
        sym = sym.strip().lower().replace('-', ' ').replace("'", '')
        tokens = [lemmatizer.lemmatize(word) for word in splitter.tokenize(sym)]
        processed.append(' '.join(tokens))
    return processed

# ==========================================
# 4. AI CORE (Smart-Load Logic)
# ==========================================
def load_or_train_brain():
    global model, lb, dataset_symptoms
    
    print("\n [SYSTEM] Initializing Knowledge Base...")
    
    # Load Dataset
    try:
        comb_path = os.path.join(DATA_DIR, 'dis_sym_dataset_comb.csv')
        df_comb = pd.read_csv(comb_path)
        
        # Extract Features & Labels
        X = df_comb.iloc[:, 1:]
        Y = df_comb.iloc[:, 0:1]
        dataset_symptoms = list(X.columns)
        
        # Fit Label Encoder
        Y_indices = lb.fit_transform(Y['label_dis'])
        
    except FileNotFoundError:
        print(f" [CRITICAL] Data files not found at {DATA_DIR}. Check folder structure.")
        return

    # --- CHECK: DOES A TRAINED MODEL EXIST? ---
    if os.path.exists(MODEL_PATH):
        print(f" [SYSTEM] Found saved brain ({MODEL_PATH}). Loading...")
        model = load_model(MODEL_PATH)
        print(" [SYSTEM] Brain Loaded Successfully.")
        
    else:
        print("\n [SYSTEM] No brain found. Training Neural Network...")
        
        # Prepare Data
        Y_cat = to_categorical(Y_indices)
        X_array = np.array(X)
        
        # Define Architecture (Modern Keras)
        inputs = tf.keras.Input(shape=(len(dataset_symptoms),))
        
        x = Dense(1024, activation='relu')(inputs)
        x = BatchNormalization()(x)
        x = Dropout(0.3)(x)
        
        x = Dense(512, activation='relu')(x)
        x = BatchNormalization()(x)
        x = Dropout(0.3)(x)
        
        outputs = Dense(len(set(Y['label_dis'])), activation='softmax')(x)
        
        model = tf.keras.Model(inputs=inputs, outputs=outputs)
        model.compile(optimizer='adam', loss='categorical_crossentropy', metrics=['accuracy'])
        
        # Training
        early_stop = EarlyStopping(monitor='loss', patience=3, restore_best_weights=True)
        model.fit(X_array, Y_cat, epochs=20, batch_size=32, verbose=1, callbacks=[early_stop])
        
        # SAVE THE BRAIN (Modern Format)
        model.save(MODEL_PATH)
        print(" [SYSTEM] Training Complete. Brain Saved.")

# ==========================================
# 5. FLASK ROUTING
# ==========================================

@app.route('/')
def home():
    return render_template('index.html')

@app.route('/analyze_symptoms', methods=['POST'])
def analyze():
    """Phase 1: NLP Matching"""
    data = request.json
    raw_symptoms = data.get('symptoms', '')
    
    processed_list = preprocess_input(raw_symptoms)
    expanded_candidates = set()

    # Expansion Logic
    for term in processed_list:
        tokens = term.split()
        for r in range(1, len(tokens) + 1):
            for subset in combinations(tokens, r):
                subset_str = ' '.join(subset)
                expanded_candidates.add(subset_str)
                expanded_candidates.update(get_synonyms(subset_str))
                
    # Matching Logic
    matched_symptoms = set()
    for data_sym in dataset_symptoms:
        clean_data_sym = data_sym.replace('_', ' ').lower()
        data_tokens = clean_data_sym.split()
        
        if not data_tokens: continue
        
        for candidate in expanded_candidates:
            if candidate in clean_data_sym:
                matched_symptoms.add(data_sym)
                break
            
            candidate_tokens = candidate.split()
            overlap = sum(1 for t in candidate_tokens if t in data_tokens)
            if overlap / len(data_tokens) > 0.6:
                matched_symptoms.add(data_sym)
                break
                
    return jsonify({'matched': list(matched_symptoms)})

@app.route('/predict', methods=['POST'])
def predict():
    """Phase 2: Deep Learning Inference"""
    data = request.json
    final_symptoms = data.get('final_symptoms', [])
    
    if not final_symptoms: return jsonify([])

    input_vector = np.zeros((1, len(dataset_symptoms)))
    for sym in final_symptoms:
        if sym in dataset_symptoms:
            idx = dataset_symptoms.index(sym)
            input_vector[0][idx] = 1
            
    raw_predictions = model.predict(input_vector)[0]
    
    # Temperature Scaling (T=2.5)
    TEMPERATURE = 2.5 
    top_k = 10
    top_indices = raw_predictions.argsort()[-top_k:][::-1]
    
    selected_probs = [float(raw_predictions[i]) for i in top_indices]
    tempered_probs = [p ** (1 / TEMPERATURE) for p in selected_probs]
    sum_tempered = sum(tempered_probs)
    
    top_diseases = lb.inverse_transform(top_indices)
    results = []
    
    for i in range(len(top_diseases)):
        final_score = (tempered_probs[i] / sum_tempered) * 100
        results.append({
            'disease': str(top_diseases[i]),
            'probability': round(final_score, 2)
        })
        
    return jsonify(results)

@app.route('/consult_doctor', methods=['POST'])
def consult():
    data = request.json
    disease = data.get('disease')
    info = diseaseDetail(disease)
    return jsonify({'info': info})

# ==========================================
# 6. EXECUTION
# ==========================================
if __name__ == '__main__':
    load_or_train_brain()
    app.run(debug=True, port=5000)