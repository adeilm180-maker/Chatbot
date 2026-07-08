# AI FAQ Chatbot

This project implements a simple, modern FAQ Chatbot using Python, Flask, NLTK, and Scikit-learn.

## Features
- **FAQ Collection:** Contains a predefined set of frequently asked questions and answers related to e-commerce (shipping, returns, hours, etc.).
- **NLP Preprocessing:** Uses NLTK for tokenization, lemmatization, and punctuation removal.
- **Intent Matching:** Uses Scikit-learn's `TfidfVectorizer` and `cosine_similarity` to match the user's question with the best FAQ in the knowledge base.
- **Modern UI:** A beautiful, responsive chat interface with a dark glassmorphism aesthetic using HTML, CSS, and JS.
- **Typing Indicator:** Simulates a real chat experience with an animated typing indicator.

## How to Run

1. Open your terminal and navigate to the project directory:
   ```bash
   cd "Chatbot codealpha"
   ```

2. Install the required dependencies:
   ```bash
   pip install -r requirements.txt
   ```

3. Run the Flask application:
   ```bash
   python app.py
   ```

4. Open your web browser and go to:
   ```
   http://127.0.0.1:5000/
   ```

## How it works
1. The system builds a TF-IDF matrix of the predefined questions.
2. When a user asks a question, it is preprocessed and vectorized.
3. The cosine similarity is calculated between the user's question and all FAQs.
4. If the highest similarity score is above a certain threshold (0.2), the system returns the corresponding answer. Otherwise, it prompts the user to rephrase.
