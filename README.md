# CodeAlpha FAQ Chatbot

A desktop chatbot application (Python Tkinter) that answers frequently asked questions
by matching user input to the most similar known question using TF-IDF and cosine similarity.

## Features
- Simple chat-style GUI
- NLP preprocessing (lowercasing, punctuation removal)
- TF-IDF vectorization + cosine similarity for intent matching
- Falls back to a "couldn't find an answer" message for unmatched queries

## Tech Stack
- Python 3
- Tkinter (GUI)
- scikit-learn (TF-IDF Vectorizer, cosine similarity)

## How to Run
1. Install dependencies:
   ```
   pip install -r requirements.txt
   ```
2. Run the app:
   ```
   python chatbot.py
   ```
3. Type a question in the input box and press Enter or click **Send**.

## Customizing
Edit the `FAQS` dictionary at the top of `chatbot.py` to add your own
question-answer pairs for any topic or product.

## Author
Prisha — AIML Internship Project, CodeAlpha
