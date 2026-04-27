# 🤖 Gemma Chatbot

A minimal, fully functional chatbot built with Google's **Gemma 3 (27B)** model and deployed through a clean **Streamlit** web interface.

Live demo → https://gemma-chatbot-j2ejcsrkhjspajkqpxdeca.streamlit.app/

---

## 📌 Overview

This project was built as part of a technical assessment. 

- Accept a user query as input
- Pass it to the Gemma model
- Return the generated response to the user
---

## 🧠 Approach

- Model: Gemma 3 27B via Google AI Studio API for chatbot responses.
- Why Google AI Studio: Free hosted access with no local GPU or infrastructure required.
- Why Streamlit: Quickly builds a clean interactive web app using only Python.
- Conversation Memory: Chat session stores previous messages to maintain context.
- Secret Management: API key stored securely in .env locally or deployment secrets in production.

---

## 🗂️ Project Structure

```
gemma-chatbot/
├── app.py              # Main application 
├── requirements.txt    # Python dependencies
├── .env                # API key (local only, never committed)
├── .gitignore          # Keeps secrets and venv out of Git
└── README.md           
```

---

## ⚙️ Local Setup

### Requirements
- Python 3.9+
- A free Google AI Studio API key → [aistudio.google.com/apikey](https://aistudio.google.com/apikey)

### Steps

```bash
# 1. Clone the repo
git clone https://github.com/Adolph1999v/gemma-chatbot.git
cd gemma-chatbot

# 2. Create and activate a virtual environment
python3 -m venv venv
source venv/bin/activate        # For Mac/Linux
# venv\Scripts\activate         # For Windows

# 3. Install dependencies
pip install -r requirements.txt

# 4. Add your API key
echo "GOOGLE_API_KEY=your_key_here" > .env

# 5. Run the app
streamlit run app.py
```

---

## 🚀 Deployment (Streamlit Cloud)

This app is deployed on **Streamlit Community Cloud** — deploys directly from GitHub.

## 📦 Tech Stack

| Layer | Tool |
|---|---|
| Model | Google Gemma 3 27B  |
| Model API | Google AI Studio (free tier) |
| Frontend | Streamlit |
| Language | Python 3.11 |

---


## 📬 Contact

Built by **Adolph Vijay**  
[https://github.com/Adolph1999v](https://github.com/your-username)
