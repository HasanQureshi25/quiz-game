import json
import random

# Sample questions 
questions = [
    {
        "question": "What is the capital of India?",
        "options": ["A. Mumbai", "B. Kashmir", "C. Delhi", "D. Hyderabad"],
        "answer": "C"
    },
    {
        "question": "Which is the national language of India?",
        "options": ["A. Hindi", "B. Marathi", "C. Bengali", "D. Assamese"],
        "answer": "A"
    },
    {
        "question": "Who invented Gravity?",
        "options": ["A. Newton", "B. Einstein", "C. Tesla", "D. Galileo"],
        "answer": "A"
    },
    {
        "question": "What is necessary for an interview?",
        "options": ["A.Resume", "B. Paper", "C. Degree", "D. Certificates"],
        "answer": "A"
    },
    {
        "question": "What is the currency of India?",
        "options": ["A. Dollar", "B. Dinar", "C. Dirham", "D. Rupee"],
        "answer": "D"
    },
    {
        "question": "Who is known as the father of the nation?",
        "options": ["A. Mahatma Gandhi", "B. Sachin tendulkar", "C. Sardar Patel", "D. Rajnikanth"],
        "answer": "A"
    },
    {
    "question": "What talent did Lata Mangeshkar have?",
        "options": ["A. Acting", "B. Dancing", "C. Singing", "D. Painting"],
        "answer": "C"
    },
]

def run_quiz():
    print("\n🧠 Welcome to the Quiz Game! 🧠")
    score = 0
    
    # Shuffle questions for randomness
    random.shuffle(questions)
    
    for i, q in enumerate(questions, start=1):
        print(f"\nQ{i}: {q['question']}")
        for option in q["options"]:
            print(option)
        
        answer = input("Your answer (A/B/C/D): ").strip().upper()
        
        if answer == q["answer"]:
            print("✅ Correct!")
            score += 1
        else:
            print(f"❌ Wrong! Correct answer is {q['answer']}")
    
    print("\n🎯 Quiz Over!")
    print(f"Your final score: {score}/{len(questions)}")
    
    # Save score to a file
    with open("scoreboard.json", "a") as f:
        f.write(json.dumps({"score": score}) + "\n")
    
    print("Score saved to scoreboard.json ✅")

# Run the game
if __name__ == "__main__":
    run_quiz()
