# 🤖 WhatsApp AI ChatBot

A Python-based AI chatbot for **WhatsApp Web** that automatically detects new incoming messages, generates intelligent responses using **Google Gemini AI**, and sends replies through desktop automation.

> **Note:** This project is built for learning purposes and demonstrates Python automation, modular architecture, screen automation, and AI integration.

---

## ✨ Features

- 🔍 Automatic chat detection
- 💬 Detects only new incoming messages
- 🚫 Ignores your own messages
- 🤖 Generates human-like replies using Google Gemini AI
- 📋 Clipboard-based chat extraction
- 📝 Chat parsing using Regular Expressions
- ⚙️ Easy configuration through `config.py`
- 🧩 Modular project architecture
- 📍 Coordinate helper utility for easy setup

---

## 📂 Project Structure

```text
WhatsApp-ChatBot/
│
├── chatbot/
│   ├── ai/
│   ├── memory/
│   ├── whatsapp/
│   │   ├── coordinate_picker.py
│   │   ├── ...
│   │
│   ├── config.py
│   └── main.py
│
├── .env
├── requirements.txt
├── README.md
└── .gitignore
```

---

## 🛠️ Technologies Used

- Python 3.11+
- PyAutoGUI
- Pyperclip
- Google Gemini API
- python-dotenv
- Regular Expressions (Regex)

---

## 🚀 Installation

### 1. Clone the repository

```bash
git clone https://github.com/your-username/WhatsApp-ChatBot.git
```

### 2. Move into the project

```bash
cd WhatsApp-ChatBot
```

### 3. Create a virtual environment

```bash
python -m venv .venv
```

### 4. Activate the virtual environment

**Windows**

```bash
.venv\Scripts\activate
```

**Linux / macOS**

```bash
source .venv/bin/activate
```

### 5. Install dependencies

```bash
pip install -r requirements.txt
```

---

## 🔑 Environment Variables

Create a `.env` file in the project root.

Example:

```env
GEMINI_API_KEY=YOUR_API_KEY
```

---

## ▶️ Run the Project

```bash
python -m chatbot.main
```

---

## ⚙️ Configuration

Screen coordinates are stored in:

```text
chatbot/config.py
```

If the coordinates don't match your screen resolution or display scaling, use:

```text
chatbot/whatsapp/coordinate_picker.py
```

to obtain new mouse positions and update the configuration.

---

## ⚠️ Current Limitations

- Works only with **WhatsApp Web**
- Depends on screen coordinates (resolution dependent)
- Supports one active chat at a time
- Uses clipboard-based chat extraction
- Requires WhatsApp Web to remain open

---

## 🚧 Future Improvements

- [ ] Multi-chat support
- [ ] GUI application
- [ ] Voice assistant integration
- [ ] Long-term conversation memory
- [ ] ChatGPT integration
- [ ] Local LLM support
- [ ] Selenium / Playwright implementation
- [ ] Message database
- [ ] Logging system
- [ ] Better prompt management

---

## 📚 Learning Objectives

This project was developed to gain hands-on experience with:

- Object-Oriented Programming (OOP)
- Modular Python architecture
- Desktop automation
- Google Gemini API integration
- Regular Expressions
- State management
- Environment variable management
- Clean project organization

---

## 📄 License

This project is licensed under the **MIT License**.

---

## ⭐ If you like this project...

Consider giving it a ⭐ on GitHub!

It helps others discover the project and motivates future improvements.