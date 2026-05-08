# 🤖 AI Voice Chatbot Assistant

An intelligent AI-powered Voice Chatbot Assistant built using Python and Flask that enables users to interact through both text and voice input. The chatbot processes user queries, generates AI-based responses, and supports speech interaction for a more interactive user experience.

---

# 🚀 Features

- 🎤 Voice Input Support
- 💬 Real-Time Chat Interface
- 🧠 AI Response Generation
- 🔐 User Authentication System
- 🗄️ Database Integration
- 🌐 Flask Web Application
- 📁 Modular Python Architecture
- 🎨 Responsive Frontend Design
- ⚡ Fast and Lightweight Application

---

# 🛠️ Technologies Used

| Category | Technologies |
|----------|--------------|
| Programming Language | Python |
| Backend Framework | Flask |
| Frontend | HTML, CSS, JavaScript |
| Database | SQLite |
| Voice Processing | SpeechRecognition / PyAudio |
| Authentication | Flask Authentication |
| Version Control | Git & GitHub |

---

# 📂 Project Structure

```bash
AI-Voice-Chatbot/
│
├── static/
├── templates/
├── __pycache__/
│
├── app.py
├── auth.py
├── chatbot.py
├── database.py
├── response_generator.py
├── voice_input.py
├── chatbot.db
├── requirements.txt
│
└── README.md
```

---

# 📌 Project Overview

The AI Voice Chatbot Assistant is designed to provide users with an interactive conversational experience using both text and voice commands. The application combines speech recognition, chatbot logic, and web technologies to create a smart virtual assistant capable of understanding and responding to user queries.

The system uses Flask for backend development, SQLite for database management, and Python-based modules for processing voice input and generating intelligent responses.

---

# ⚙️ Core Functionalities

## 🎤 Voice Recognition
- Accepts voice commands from users
- Converts speech into text
- Enables hands-free interaction

## 💬 AI Chat System
- Processes user queries
- Generates intelligent responses
- Supports real-time communication

## 🔐 Authentication System
- User login and authentication
- Secure access management
- Session handling

## 🗄️ Database Management
- Stores chatbot interactions
- Manages user information
- Handles application data efficiently

## 🌐 Web Interface
- User-friendly chatbot interface
- Responsive frontend design
- Interactive user experience

---

# 🧠 Working Flow

```text
User Input (Voice/Text)
            ↓
Speech Recognition Module
            ↓
Query Processing
            ↓
Response Generator
            ↓
Database Storage
            ↓
AI Response Display
```

---

# 🏗️ System Architecture

```text
                ┌────────────────────┐
                │   User Interface   │
                │ (Voice / Text)     │
                └─────────┬──────────┘
                          │
                          ▼
                ┌────────────────────┐
                │ Flask Application  │
                └─────────┬──────────┘
                          │
        ┌─────────────────┼─────────────────┐
        ▼                 ▼                 ▼
┌──────────────┐  ┌──────────────┐  ┌──────────────┐
│ Voice Module │  │ Chat Engine  │  │ Authentication│
└──────┬───────┘  └──────┬───────┘  └──────┬───────┘
       ▼                 ▼                 ▼
┌──────────────────────────────────────────┐
│           SQLite Database                │
└──────────────────────────────────────────┘
```

---

# ⚙️ Installation & Setup

## Clone the Repository

```bash
git clone https://github.com/YOUR_USERNAME/YOUR_REPOSITORY_NAME.git
```

---

## Navigate to Project Directory

```bash
cd YOUR_REPOSITORY_NAME
```

---

## Install Dependencies

```bash
pip install -r requirements.txt
```

---

## Run the Application

```bash
python app.py
```

---

# 🌐 Access the Application

Open your browser and visit:

```bash
http://127.0.0.1:5000
```

---
