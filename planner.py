"""
Planner Engine — Core logic for AI Fitness & Diet Planner
Handles: Calorie/Macro calculations, Workout generation, Meal plan generation
Uses: google-genai SDK
"""

from __future__ import annotations

import json
import re
from typing import List, Optional

from google import genai
from google.genai import types

class FitnessPlanner:
    """
    AI-powered Fitness and Diet Planner.
    Uses Gemini to generate personalized routines and nutrition plans.
    """

    CHAT_MODEL = "gemini-2.5-flash"

    def __init__(self, api_key: str):
        self._client = genai.Client(
            api_key=api_key,
            http_options=types.HttpOptions(api_version="v1"),
        )

    def calculate_bmr_tdee(self, profile: dict) -> dict:
        """
        Calculates BMR and TDEE based on user profile.
        Mifflin-St Jeor Equation.
        """
        age = profile['age']
        weight = profile['weight']
        height = profile['height']
        gender = profile['gender'].lower()
        activity_level = profile['activity_level'].lower()

        # BMR Calculation
        if gender == 'male':
            bmr = 10 * weight + 6.25 * height - 5 * age + 5
        else:
            bmr = 10 * weight + 6.25 * height - 5 * age - 161
        
        # TDEE Multipliers
        multipliers = {
            'sedentary': 1.2,
            'lightly active': 1.375,
            'moderately active': 1.55,
            'very active': 1.725,
            'extra active': 1.9
        }
        
        tdee = bmr * multipliers.get(activity_level, 1.2)
        
        # Adjust for goals
        goal = profile['goal'].lower()
        if 'loss' in goal:
            calorie_target = tdee - 500
        elif 'gain' in goal:
            calorie_target = tdee + 500
        else:
            calorie_target = tdee
            
        return {
            "bmr": int(bmr),
            "tdee": int(tdee),
            "calorie_target": int(calorie_target)
        }

    def generate_workout_plan(self, profile: dict):
        """Generates a 7-day workout plan stream."""
        prompt = f"""You are an elite Celebrity Fitness Trainer and Kinesiologist. 
Create a highly personalized 7-day workout routine for the following user:

USER PROFILE:
- Age: {profile['age']}
- Gender: {profile['gender']}
- Weight: {profile['weight']} kg
- Height: {profile['height']} cm
- Activity Level: {profile['activity_level']}
- Fitness Goal: {profile['goal']}
- Experience Level: {profile.get('experience', 'Beginner')}
- Restrictions/Injuries: {profile.get('restrictions', 'None')}

DIRECTIONS:
1. Provide a detailed 7-day schedule (Day 1 to Day 7).
2. For each day, specify: Workout Type, Exercises, Sets, Reps, and Rest periods.
3. Include a short "Trainer Tip" for each day.
4. Keep the tone motivational and professional.
5. Use clean Markdown formatting with headers and tables.

Generate the full routine now:"""

        return self._client.models.generate_content_stream(
            model=self.CHAT_MODEL,
            contents=prompt,
        )

    def generate_meal_plan(self, profile: dict, calories: int):
        """Generates a 7-day meal plan stream."""
        prompt = f"""You are a world-class Registered Dietitian and Nutritionist.
Create a highly personalized 7-day meal plan based on these targets:

USER PROFILE:
- Daily Calorie Target: {calories} kcal
- Goal: {profile['goal']}
- Dietary Preference: {profile['diet']} (e.g., Vegan, Keto, High Protein)
- Allergies: {profile.get('allergies', 'None')}

DIRECTIONS:
1. Provide a detailed 7-day breakfast, lunch, dinner, and snack plan.
2. For each meal, include estimated Calories and Macro breakdown (Protein, Carbs, Fats).
3. Include a "Nutrition Hack" for each day.
4. Ensure the plan strictly follows the {profile['diet']} preference.
5. Provide simple preparation instructions for 2-3 key meals.
6. Use clean Markdown formatting with headers and tables.

Generate the full meal plan now:"""

        return self._client.models.generate_content_stream(
            model=self.CHAT_MODEL,
            contents=prompt,
        )

    def chat(self, user_query: str, chat_history: List[dict]):
        """AI Coach chat stream."""
        prompt = f"""You are an AI Fitness Coach. Answer the user's question about their fitness or diet plan.
Be helpful, motivational, and provide evidence-based advice.

USER QUESTION: {user_query}
"""
        return self._client.models.generate_content_stream(
            model=self.CHAT_MODEL,
            contents=prompt,
        )
