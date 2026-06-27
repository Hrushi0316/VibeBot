# 🤖 PersonaGPT - Emotion Aware AI Assistant

PersonaGPT is a conversational AI assistant built using **LangChain**, **Mistral AI**, and **Streamlit**. The chatbot dynamically adapts its responses based on the personality selected by the user, creating unique conversational experiences.

## 🚀 Features

- Multiple AI Personalities
  - 😊 Happy
  - 😡 Angry
  - 😢 Sad
  - 😂 Funny
  - 💪 Motivational

- Interactive Chat Interface
- Conversation Memory
- Real-time Response Generation
- User-Friendly Streamlit UI
- Powered by Mistral AI

---

## 🛠️ Tech Stack

- Python
- Streamlit
- LangChain
- Mistral AI
- python-dotenv

---

## 📂 Project Structure

```text
PersonaGPT/
│
├── app.py
├── .env
├── requirements.txt
├── README.md
└── assets/
```

---

## ⚙️ Installation

### Create Virtual Environment

```bash
python -m venv myenv
```

### Activate Environment

Windows:

```bash
myenv\Scripts\activate
```

Linux/Mac:

```bash
source myenv/bin/activate
```

### Install Dependencies

```bash
pip install -r requirements.txt
```

---

## 🔑 Environment Variables

Create a `.env` file in the project root:

```env
MISTRAL_API_KEY=your_api_key_here
```

---

## ▶️ Running the Application

```bash
streamlit run app.py
```

The application will be available at:

```text
http://localhost:8501
```

---

## 📸 Demo

### Happy Assistant

```text
User: Tell me something about Python.

AI: 😊 Python is an amazing programming language known for its simplicity and versatility.
```

### Funny Assistant

```text
User: Tell me something about Python.

AI: 😂 Python is so easy that even your keyboard starts coding by itself.
```

---

## 🎯 Learning Outcomes

This project helped explore:

- Prompt Engineering
- System Messages
- Conversational Memory
- LangChain Chat Models
- Mistral AI Integration
- Streamlit Application Development
- Environment Variable Management

---

## 🔮 Future Enhancements

- PDF Chat with RAG
- Vector Database Integration (FAISS)
- Chat History Export
- Voice-Based Conversations
- Multi-Model Support
- Agentic Workflows

---

## 👨‍💻 Author

Hrushikesh Reddy

Built as part of my Generative AI learning journey.