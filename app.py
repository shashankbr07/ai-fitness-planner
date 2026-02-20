"""
AI Fitness & Diet Planner — Streamlit App
Personalized workout and nutrition plans powered by Google Gemini.
"""

import streamlit as st
from planner import FitnessPlanner
import pandas as pd
import plotly.express as px

# ── Page Config ──
st.set_page_config(
    page_title="AI Fitness Planner",
    page_icon="🏋️",
    layout="wide",
)

# ── Styling ──
st.markdown("""
<style>
    @import url('https://fonts.googleapis.com/css2?family=Inter:wght@400;600;700&display=swap');
    
    html, body, [class*="css"] {
        font-family: 'Inter', sans-serif;
    }

    .stat-card {
        background: rgba(30, 41, 59, 0.7);
        padding: 24px;
        border-radius: 16px;
        border: 1px solid rgba(249, 115, 22, 0.2);
        text-align: center;
        margin-bottom: 20px;
    }
    
    .stat-value {
        font-size: 2.5rem;
        font-weight: 700;
        color: #f97316;
        margin: 0;
    }
    
    .stat-label {
        font-size: 0.9rem;
        color: #94a3b8;
        text-transform: uppercase;
        letter-spacing: 0.05em;
    }

    .hero-banner {
        background: linear-gradient(135deg, #f97316 0%, #ea580c 100%);
        padding: 60px 20px;
        border-radius: 24px;
        text-align: center;
        margin-bottom: 40px;
        color: white;
    }

    .stButton>button {
        border-radius: 12px;
        padding: 10px 24px;
        font-weight: 600;
    }
</style>
""", unsafe_allow_html=True)

# ── Session State ──
if 'planner' not in st.session_state:
    st.session_state.planner = None
if 'api_key_valid' not in st.session_state:
    st.session_state.api_key_valid = False
if 'workout_plan' not in st.session_state:
    st.session_state.workout_plan = None
if 'meal_plan' not in st.session_state:
    st.session_state.meal_plan = None
if 'chat_history' not in st.session_state:
    st.session_state.chat_history = []

# ── Sidebar: Profile ──
with st.sidebar:
    st.title("🏋️ Your Profile")
    
    # API Key
    api_key = st.text_input("Gemini API Key", type="password")
    if api_key:
        if st.session_state.planner is None or st.session_state.get('_key') != api_key:
            try:
                st.session_state.planner = FitnessPlanner(api_key)
                st.session_state.api_key_valid = True
                st.session_state._key = api_key
                st.success("API Connected!")
            except Exception as e:
                st.error(f"Error: {e}")
                st.session_state.api_key_valid = False
    
    st.divider()
    
    with st.expander("Body Stats", expanded=True):
        col1, col2 = st.columns(2)
        age = col1.number_input("Age", 14, 100, 25)
        gender = col2.selectbox("Gender", ["Male", "Female"])
        weight = col1.number_input("Weight (kg)", 30.0, 250.0, 70.0)
        height = col2.number_input("Height (cm)", 100.0, 250.0, 175.0)
        
    activity = st.selectbox(
        "Activity Level",
        ["Sedentary", "Lightly Active", "Moderately Active", "Very Active", "Extra Active"]
    )
    
    goal = st.selectbox(
        "Goal",
        ["Weight Loss", "Maintain Weight", "Muscle Gain", "Endurance", "Flexibility"]
    )
    
    with st.expander("Preferences & Medical"):
        experience = st.selectbox("Experience", ["Beginner", "Intermediate", "Advanced"])
        diet = st.selectbox("Diet", ["Balanced", "High Protein", "Vegetarian", "Vegan", "Keto", "Paleo"])
        restrictions = st.text_area("Restrictions/Injuries (if any)", placeholder="e.g. Back pain, Nut allergy")

    profile = {
        "age": age, "gender": gender, "weight": weight, "height": height,
        "activity_level": activity, "goal": goal, "experience": experience,
        "diet": diet, "restrictions": restrictions
    }

# ── Main UI ──
if not st.session_state.api_key_valid:
    st.markdown("""
    <div class="hero-banner">
        <h1>Welcome to AI Fitness Planner 🏋️‍♂️</h1>
        <p style="font-size: 1.2rem; opacity: 0.9;">Your personalized journey to a healthier you starts with a single click.</p>
        <div style="margin-top: 20px;">
            <p>👈 Enter your <b>Gemini API Key</b> in the sidebar to begin.</p>
        </div>
    </div>
    """, unsafe_allow_html=True)
else:
    # ── Tabs ──
    tab1, tab2, tab3, tab4 = st.tabs(["📊 Dashboard", "🦾 Workout", "🥗 Diet", "💬 Coach"])
    
    # ── Tab 1: Dashboard ──
    with tab1:
        st.header("Daily Targets")
        metrics = st.session_state.planner.calculate_bmr_tdee(profile)
        
        c1, c2, c3 = st.columns(3)
        with c1:
            st.markdown(f'<div class="stat-card"><p class="stat-value">{metrics["bmr"]}</p><p class="stat-label">BMR (kcal)</p></div>', unsafe_allow_html=True)
        with c2:
            st.markdown(f'<div class="stat-card"><p class="stat-value">{metrics["tdee"]}</p><p class="stat-label">TDEE (kcal)</p></div>', unsafe_allow_html=True)
        with c3:
            st.markdown(f'<div class="stat-card"><p class="stat-value" style="color:#10b981;">{metrics["calorie_target"]}</p><p class="stat-label">Calorie Goal</p></div>', unsafe_allow_html=True)

        st.divider()
        
        # Macro Visualization
        st.subheader("Macro Nutrient Split")
        # Sample macro split based on goal
        if "gain" in goal.lower():
            labels = ['Protein', 'Carbs', 'Fats']
            values = [30, 45, 25] # Bulking
        elif "loss" in goal.lower():
            labels = ['Protein', 'Carbs', 'Fats']
            values = [40, 30, 30] # Cutting
        else:
            labels = ['Protein', 'Carbs', 'Fats']
            values = [30, 40, 30] # Balanced

        fig = px.pie(names=labels, values=values, hole=0.7, color_discrete_sequence=['#f97316', '#3b82f6', '#10b981'])
        fig.update_layout(showlegend=True, margin=dict(t=0, b=0, l=0, r=0))
        st.plotly_chart(fig, use_container_width=True)

    # ── Tab 2: Workout ──
    with tab2:
        st.header("7-Day Workout Routine")
        if st.button("🚀 Generate New Workout Plan", type="primary"):
            with st.spinner("Our AI trainer is crafting your plan..."):
                try:
                    stream = st.session_state.planner.generate_workout_plan(profile)
                    container = st.empty()
                    full_resp = ""
                    for chunk in stream:
                        if chunk.text:
                            full_resp += chunk.text
                            container.markdown(full_resp)
                    st.session_state.workout_plan = full_resp
                except Exception as e:
                    st.error(f"Error: {e}")
        elif st.session_state.workout_plan:
            st.markdown(st.session_state.workout_plan)

    # ── Tab 3: Diet ──
    with tab3:
        st.header("7-Day Customized Meal Plan")
        if st.button("🥙 Generate New Meal Plan", type="primary"):
            with st.spinner("Our AI nutritionist is planning your meals..."):
                try:
                    stream = st.session_state.planner.generate_meal_plan(profile, metrics['calorie_target'])
                    container = st.empty()
                    full_resp = ""
                    for chunk in stream:
                        if chunk.text:
                            full_resp += chunk.text
                            container.markdown(full_resp)
                    st.session_state.meal_plan = full_resp
                except Exception as e:
                    st.error(f"Error: {e}")
        elif st.session_state.meal_plan:
            st.markdown(st.session_state.meal_plan)

    # ── Tab 4: Coach ──
    with tab4:
        st.header("AI Fitness Coach")
        for msg in st.session_state.chat_history:
            with st.chat_message(msg["role"]):
                st.markdown(msg["content"])

        if prompt := st.chat_input("Ask me anything about your fitness journey..."):
            st.session_state.chat_history.append({"role": "user", "content": prompt})
            with st.chat_message("user"):
                st.markdown(prompt)

            with st.chat_message("assistant"):
                try:
                    stream = st.session_state.planner.chat(prompt, st.session_state.chat_history)
                    full_resp = st.write_stream(chunk.text for chunk in stream if chunk.text)
                    st.session_state.chat_history.append({"role": "assistant", "content": full_resp})
                except Exception as e:
                    st.error(f"Error: {e}")
