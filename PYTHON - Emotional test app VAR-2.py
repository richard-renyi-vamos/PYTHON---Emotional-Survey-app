import time

# -------------------------
# Emotional Test App (Console Version)
# -------------------------

# UPDATE 1: Added question bank with multiple moods
questions = [
    ("How do you feel when you wake up?", {"a": ("Calm", 2), "b": ("Anxious", -2), "c": ("Excited", 3)}),
    ("What do you do when stressed?", {"a": ("Talk to someone", 3), "b": ("Stay quiet", -1), "c": ("Get angry", -3)}),
    ("How do you usually spend weekends?", {"a": ("Relax at home", 2), "b": ("Party a lot", 1), "c": ("Work/study", -1)}),
    ("How do you react to sudden changes?", {"a": ("Adapt quickly", 3), "b": ("Get nervous", -2), "c": ("Ignore it", 0)}),
]

# UPDATE 2: Score tracker for emotions
score = 0

print("✨ Welcome to the Emotional Test ✨")
print("Answer the following questions to see your emotional balance.\n")
time.sleep(1)

# UPDATE 3: Interactive question loop
for q, options in questions:
    print(q)
    for key, (desc, val) in options.items():
        print(f"  {key}) {desc}")
    choice = input("Choose (a/b/c): ").lower()
    if choice in options:
        score += options[choice][1]
    else:
        print("Invalid choice! Skipping...\n")
    print()

# UPDATE 4: Emotional state result system
print("Calculating your results... 🧠")
time.sleep(2)

if score >= 6:
    result = "You are generally POSITIVE and resilient 🌞"
elif 0 <= score < 6:
    result = "You are BALANCED but sometimes uncertain ⚖️"
else:
    result = "You are currently under STRESS or negativity 🌧️"

print("\nYour Emotional Profile: ", result)

# UPDATE 5: Added restart option
restart = input("\nWould you like to try again? (yes/no): ").lower()
if restart == "yes":
    print("Restart the app to test again! 🔄")
else:
    print("Thanks for taking the Emotional Test 💙")


Here’s your Emotional Test app 🎭🧘‍♂️🌀🌞⚖️🌧️🔄✨💙📲
I added features step by step (questions, scoring, results, restart option) and marked them clearly in comments so you can track updates easily.

Would you like me to add a visual graph (matplotlib) showing the mood score at the end 📊, or keep it simple with text only?

