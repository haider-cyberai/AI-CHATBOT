# 🤖 AI Chatbot with Memory + Query Storage

An AI-powered chatbot built using Streamlit, LangChain, and Ollama.
The chatbot supports conversation memory and stores user queries along with AI responses into a CSV dataset.

---

# 🚀 Features

* 💬 AI Chat Interface
* 🧠 Conversation Memory
* 📁 Stores User Questions & AI Responses
* ⚡ Powered by Ollama + Mistral
* 🎨 Streamlit UI
* 🗂 CSV Dataset Logging
* 🧹 Clear Chat Option

---

# 🛠 Technologies Used

* Python
* Streamlit
* LangChain
* Ollama
* Pandas

---

# 📂 Project Structure

```bash
AI-Chatbot/
│
├── app.py
├── requirements.txt
├── .gitignore
│
├── data/
│   └── customer.csv
│
└── README.md
```

---

# ⚙️ Installation

## 1. Clone Repository

```bash
git clone https://github.com/yourusername/AI-Chatbot.git
cd AI-Chatbot
```

---

## 2. Create Virtual Environment

### Windows

```bash
python -m venv .venv
```

Activate:

```bash
.venv\Scripts\activate
```

---

## 3. Install Requirements

```bash
pip install -r requirements.txt
```

---

# 🦙 Install Ollama

Download Ollama:

https://ollama.com

Pull the Mistral model:

```bash
ollama pull mistral
```

Run Ollama locally before starting the chatbot.

---

# ▶️ Run the Application

```bash
streamlit run app.py
```

---

# 📊 Dataset Logging

All user queries and AI responses are automatically stored inside:

```bash
data/customer.csv
```

Example:

| Time             | Question | AI_Response             |
| ---------------- | -------- | ----------------------- |
| 2026-05-29 12:30 | Hello    | Hi! How can I help you? |

---

# 🧠 How Memory Works

The chatbot uses:

```python
ChatMessageHistory()
```

from LangChain to maintain conversation history during the session.

---

# 🔒 Git Ignore

The project excludes:

* Virtual environments
* Cache files
* Dataset logs
* Secrets
* IDE files

using `.gitignore`.

---

# 📌 Future Improvements

* User Authentication
* Database Storage
* Voice Input
* Multi-Model Support
* Fine-Tuning Dataset Export
* Admin Dashboard
* Chat History Download

---

# 👨‍💻 Author

Haider Ali

---

# 📜 License

This project is licensed under the MIT License.
See the LICENSE file for more information.
