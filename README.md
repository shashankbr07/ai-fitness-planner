# 🏋️ AI Fitness & Diet Planner

> **Portfolio Project** | Gen AI · HealthTech · Google Gemini · Streamlit

A highly personalized **AI-powered Fitness and Diet Planner** that generates tailored workout routines and nutrition plans based on your body stats, goals, and lifestyle — powered by **Google Gemini**.

---

## ✨ Features

| Feature | Description |
|---|---|
| 📈 Smart Dashboard | Calculates BMR, TDEE, and optimal calorie targets |
| 📊 Macro Tracking | Interactive dietary breakdown (Protein/Carbs/Fats) using Plotly |
| 🦾 Personalized Workouts | 7-day routines with exercises, sets, reps, and trainer tips |
| 🥗 Tailored Nutrition | 7-day meal plans matching your dietary preferences (Vegan, Keto, etc.) |
| 💬 AI Health Coach | Real-time chat for follow-up questions and motivational support |
| 🎨 Premium UI | Dark-themed, mobile-responsive glassmorphism design |

---

## 🏗️ Architecture

```
User Input (Age, Weight, Goal, Diet)
        │
        ▼
  BMR & TDEE Calculation (Mifflin-St Jeor)
        │
        ▼
  Gemini AI: Plan Generation
  (Personalized Workout + Nutrition Strategy)
        │
        ▼
  Streamlit UI (Plotly Charts + Plan Display)
        │
        ▼
  AI Health Coach (Streaming Chat Support)
```

---

## 🚀 Quick Start (Local)

### 1. Clone this project
```bash
git clone https://github.com/shashankbr07/ai-fitness-planner.git
cd ai-fitness-planner
```

### 2. Create a virtual environment
```bash
python3 -m venv venv
source venv/bin/activate
```

### 3. Install dependencies
```bash
pip install -r requirements.txt
```

### 4. Run the app
```bash
streamlit run app.py
```

---

## ☁️ Deploy on Streamlit Cloud

1. Create a GitHub repo and push the code.
2. Connect to [share.streamlit.io](https://share.streamlit.io).
3. In **Secrets**, add:
   ```toml
   GOOGLE_API_KEY = "your_key_here"
   ```

---

## 🧠 Tech Stack

| Layer | Technology |
|---|---|
| **LLM** | Google Gemini 2.5 Flash |
| **Logic** | Python 3.12 |
| **Visualization** | Plotly |
| **UI** | Streamlit |

---

## 📄 License

MIT License
