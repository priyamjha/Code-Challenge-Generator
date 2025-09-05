````markdown
# 🚀 Code Challenge Generator

An interactive coding challenge generator built with **FastAPI**, **React**, and **Clerk authentication**.  
Users can generate AI-powered multiple-choice coding challenges, track their history, and manage daily quotas.

---

## ✨ Features
- 🔑 **Authentication** with Clerk (Sign In / Sign Up)  
- 🤖 **AI-powered challenge generation** using OpenRouter (DeepSeek model)  
- 📊 **Quota system**:  
  - First-time users get **50 challenges per 24 hours**  
  - After the first reset, users get **10 challenges every 24 hours**  
- 📜 **Challenge history** panel with explanations  
- 🎯 **Difficulty levels**: Easy | Medium | Hard  
- 🌍 **Full-stack app** with FastAPI backend + React frontend  

---

## 🛠 Tech Stack
**Backend**  
- FastAPI  
- SQLAlchemy (SQLite database)  
- Clerk for authentication  
- OpenRouter AI (DeepSeek model)  

**Frontend**  
- React + Vite  
- Clerk React SDK  
- React Router  

---

## ⚙️ Setup Instructions

### 1. Clone the Repository
```bash
git clone https://github.com/priyamjha/Code-Challenge-Generator.git
cd Code-Challenge-Generator
````

### 2. Backend Setup (FastAPI)

```bash
cd backend
python -m venv env
source env/bin/activate  # On Windows: env\Scripts\activate
pip install -r requirements.txt
```

Create a **`.env`** file:

```ini
OPENROUTER_API_KEY=your_openrouter_key
CLERK_SECRET_KEY=your_clerk_secret_key
JWT_KEY=your_jwt_key
```

Run the server:

```bash
python server.py
```

---

### 3. Frontend Setup (React + Vite)

```bash
cd frontend
npm install
```

Create a **`.env`** file:

```ini
VITE_CLERK_PUBLISHABLE_KEY=your_clerk_publishable_key
```

Run the frontend:

```bash
npm run dev
```

---

## 📌 API Endpoints

| Method | Endpoint                  | Description                     |
| ------ | ------------------------- | ------------------------------- |
| `POST` | `/api/generate-challenge` | Generate a new coding challenge |
| `GET`  | `/api/my-history`         | Fetch user’s past challenges    |
| `GET`  | `/api/quota`              | Get user’s current quota        |

---

## 🖥️ Usage Flow

1. Sign up / log in with Clerk
2. Select difficulty level
3. Generate coding challenge
4. Attempt the MCQ
5. View explanation + saved history
6. Track quota usage

---

## 🧪 Example Response

```json
{
  "id": 1,
  "difficulty": "easy",
  "title": "What is the correct way to add an item to a Python list?",
  "options": [
    "my_list.append(5)",
    "my_list.add(5)",
    "my_list.push(5)",
    "my_list.insert(5)"
  ],
  "correct_answer_id": 0,
  "explanation": "In Python, append() is the correct method to add an element to the end of a list.",
  "timestamp": "2025-09-05T12:34:56"
}
```

---

## ✅ Future Improvements

* Add leaderboard for most challenges solved
* Support more difficulty levels & topics
* Enable exporting history as PDF

---

## 📜 License

This project is licensed under the MIT License.

```
