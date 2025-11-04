# hello_ai.py
# Sayan Ouk
# CSCI 130 - Week 1 Project
# Date: 11/04/2025
import random
import datetime
def greeting_agent():
    # Get current time
    current_hour = datetime.datetime.now().hour
    # Determine time of day
    if current_hour < 12:
        time_period = "morning"
    elif current_hour < 17:
        time_period = "afternoon"
    else:
        time_period = "evening"

    # Get user's name
    name = input("What's your name? ")

    # Generate personalized greeting
    greetings = [
        f"Good {time_period}, {name}! Welcome to AI class!",
        f"Hello {name}! Hope you're having a great {time_period}!",
        f"Hi {name}! Ready to learn AI this {time_period}?"
    ]

    # Select and display random greeting
    print(random.choice(greetings))

    # Simple conversation
    mood = input("\nHow are you feeling about learning AI? ")
    lower_mood = mood.lower()

    # Simple response based on keywords (reflex agent behavior)
    if "excited" in lower_mood or "good" in lower_mood:
        print("That's wonderful! Your enthusiasm will help you learn!")
    elif "nervous" in lower_mood or "worried" in lower_mood:
        print("Don't worry! We'll take it step by step.")
    elif "confused" in lower_mood or "lost" in lower_mood:
        print("It's okay to feel that way. Ask questions whenever you need help!")
    elif "bored" in lower_mood or "uninterested" in lower_mood:
        print("Let's try to find something exciting about AI together!")
    else:
        print("Thanks for sharing! Let's make this a great learning experience!")

    # Display an AI fact
    facts = [
        "AI systems learn from data.",
        "Machine learning is a subset of AI.",
        "Neural networks are inspired by the brain."
        "AI can be used in various fields like healthcare, finance, and entertainment.",
        "Natural Language Processing (NLP) allows AI to understand human language."
    ]
    print("\nAI fact:", random.choice(facts))


if __name__ == "__main__":
    greeting_agent()
# ...existing code...