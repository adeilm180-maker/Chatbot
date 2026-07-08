import json
import nltk
from flask import Flask, request, jsonify, render_template
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity
import string

# Download necessary NLTK data
try:
    nltk.data.find('tokenizers/punkt')
except LookupError:
    nltk.download('punkt')

try:
    nltk.data.find('tokenizers/punkt_tab')
except LookupError:
    nltk.download('punkt_tab')

try:
    nltk.data.find('corpora/wordnet')
except LookupError:
    nltk.download('wordnet')

try:
    nltk.data.find('corpora/omw-1.4')
except LookupError:
    nltk.download('omw-1.4')

from nltk.stem import WordNetLemmatizer

app = Flask(__name__)

# Sample FAQ Knowledge Base
faqs = [
    {"question": "What are your hours of operation?", "answer": "We are open from 9 AM to 5 PM, Monday through Friday."},
    {"question": "How can I track my order?", "answer": "You can track your order by clicking the tracking link sent to your email after purchase."},
    {"question": "What is your return policy?", "answer": "We offer a 30-day money-back guarantee. You can return any unused item within 30 days of receipt."},
    {"question": "Do you ship internationally?", "answer": "Yes, we ship to over 50 countries worldwide. Shipping costs will apply and will be added at checkout."},
    {"question": "How do I reset my password?", "answer": "To reset your password, click 'Forgot Password' on the login screen and follow the instructions sent to your email."},
    {"question": "Can I cancel my subscription?", "answer": "Yes, you can cancel your subscription at any time from your account settings page."},
    {"question": "How can I contact customer support?", "answer": "You can reach us at support@example.com or call us at 1-800-123-4567."},
]

lemmer = WordNetLemmatizer()

def lemTokens(tokens):
    return [lemmer.lemmatize(token) for token in tokens]

remove_punct_dict = dict((ord(punct), None) for punct in string.punctuation)

def lemNormalize(text):
    return lemTokens(nltk.word_tokenize(text.lower().translate(remove_punct_dict)))

# Combine questions and answers to improve matching
faq_corpus = [faq["question"] + " " + faq["answer"] for faq in faqs]
# Use custom tokenizer in TfidfVectorizer
vectorizer = TfidfVectorizer(tokenizer=lemNormalize, stop_words='english', token_pattern=None)
tfidf_matrix = vectorizer.fit_transform(faq_corpus)


def get_best_match(user_query):
    # Vectorize user query
    user_tfidf = vectorizer.transform([user_query])
    
    # Calculate cosine similarity
    vals = cosine_similarity(user_tfidf, tfidf_matrix)
    
    # Get the index of the most similar question
    idx = vals.argsort()[0][-1]
    
    # Check max similarity score
    flat = vals.flatten()
    flat.sort()
    similarity = flat[-1]
    
    if similarity < 0.1:
        return "I'm sorry, I don't understand your question. Could you please rephrase or ask something else related to our store policies?"
    else:
        return faqs[idx]["answer"]

@app.route('/')
def home():
    return render_template('index.html')

@app.route('/ask', methods=['POST'])
def ask():
    data = request.get_json()
    user_query = data.get('message', '')
    
    if not user_query:
        return jsonify({'response': "Please ask a question."})
        
    bot_response = get_best_match(user_query)
    
    return jsonify({'response': bot_response})

if __name__ == '__main__':
    app.run(debug=True, port=5000)
