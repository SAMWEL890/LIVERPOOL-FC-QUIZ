# Liverpool FC Quiz
questions = [
    {
        "prompt": "What is Liverpool FC's home stadium called?",
        "options": ["A) Anfield", "B) Goodison Park", "C) Old Trafford", "D) Etihad Stadium"],
        "answer": "A"
    },
    {
        "prompt": "What year was Liverpool FC founded?",
        "options": ["A) 1878", "B) 1892", "C) 1901", "D) 1885"],
        "answer": "B"
    },
    {
        "prompt": "What are Liverpool's primary team colors?",
        "options": ["A) Blue and White", "B) Red and Blue", "C) All Red", "D) Red and Yellow"],
        "answer": "C"
    },
    {
        "prompt": "What is Liverpool's nickname?",
        "options": ["A) The Blues", "B) The Reds", "C) The Whites", "D) The Lions"],
        "answer": "B"
    },
    {
        "prompt": "Who is Liverpool's current manager?",
        "options": ["A) Pep Guardiola", "B) Jurgen Klopp", "C) Mikel Arteta", "D) Erik ten Hag"],
        "answer": "B"
    },
    {
        "prompt": "How many UEFA Champions League titles has Liverpool won?",
        "options": ["A) 5", "B) 6", "C) 4", "D) 3"],
        "answer": "B"
    }
]

def run_quiz(questions):
    score = 0
    
    print("Liverpool FC Quiz")
    print("================")
    
    for i, q in enumerate(questions):
        print(f"\nQuestion {i+1}:")
        print(q["prompt"])
        
        for option in q["options"]:
            print(option)
        
        answer = input("\nYour answer (A, B, C, or D): ").upper().strip()
        
        if answer == q["answer"]:
            print("Correct!")
            score += 1
        else:
            print(f"Wrong! The correct answer is {q['answer']}")
    
    print(f"\nFinal Score: {score}/{len(questions)}")
    print("Thanks for playing!")

# Run the quiz
run_quiz(questions)