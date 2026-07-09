import tkinter as tk
from tkinter import scrolledtext
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity
import re

# ---- FAQ Knowledge Base (edit/add your own Q&A pairs here) ----
FAQS = {
    "What is CodeAlpha?": "CodeAlpha is an ed-tech platform offering internships in domains like AI, Web Development, and more.",
    "How do I apply for an internship?": "You can apply through the CodeAlpha website by filling out the internship application form.",
    "What is the duration of the internship?": "The internship duration is mentioned in your offer letter, usually around 4 weeks.",
    "How many tasks do I need to complete?": "You need to complete a minimum of 2 or 3 tasks out of the 4 listed for your domain.",
    "Do I get a certificate?": "Yes, a certificate is issued once you complete the minimum required tasks and submit them correctly.",
    "How do I submit my project?": "You submit your project using the submission form shared in your WhatsApp group.",
    "Is the internship paid?": "No, this is an unpaid internship focused on learning and skill development.",
    "What should my GitHub repo be named?": "Your GitHub repository should be named CodeAlpha_ProjectName.",
    "Do I need to post on LinkedIn?": "Yes, you must share your internship status and post a video explanation tagging @CodeAlpha.",
    "Who do I contact for help?": "You can contact CodeAlpha via WhatsApp at +91 9336576683 or email services@codealpha.tech.",
}

questions = list(FAQS.keys())
answers = list(FAQS.values())


def preprocess(text):
    text = text.lower()
    text = re.sub(r'[^a-z0-9\s]', '', text)
    return text


processed_questions = [preprocess(q) for q in questions]

vectorizer = TfidfVectorizer()
question_vectors = vectorizer.fit_transform(processed_questions)


def get_best_answer(user_question):
    user_q_processed = preprocess(user_question)
    user_vector = vectorizer.transform([user_q_processed])
    similarities = cosine_similarity(user_vector, question_vectors)
    best_idx = similarities.argmax()
    best_score = similarities[0][best_idx]
    if best_score < 0.2:
        return "Sorry, I couldn't find a matching answer. Please contact services@codealpha.tech for help."
    return answers[best_idx]


def send_message(event=None):
    user_msg = entry.get().strip()
    if not user_msg:
        return
    chat_box.config(state="normal")
    chat_box.insert(tk.END, "You: " + user_msg + "\n", "user")
    bot_response = get_best_answer(user_msg)
    chat_box.insert(tk.END, "Bot: " + bot_response + "\n\n", "bot")
    chat_box.config(state="disabled")
    chat_box.see(tk.END)
    entry.delete(0, tk.END)


root = tk.Tk()
root.title("CodeAlpha - FAQ Chatbot")
root.geometry("500x550")

tk.Label(root, text="FAQ Chatbot", font=("Arial", 16, "bold")).pack(pady=10)

chat_box = scrolledtext.ScrolledText(root, state="disabled", width=58, height=25, wrap=tk.WORD)
chat_box.pack(padx=10, pady=5)
chat_box.tag_config("user", foreground="blue")
chat_box.tag_config("bot", foreground="green")

frame = tk.Frame(root)
frame.pack(pady=10, fill="x", padx=10)

entry = tk.Entry(frame, width=45)
entry.pack(side="left", padx=5, fill="x", expand=True)
entry.bind("<Return>", send_message)

tk.Button(frame, text="Send", command=send_message, bg="#1565c0", fg="white").pack(side="left")

root.mainloop()
