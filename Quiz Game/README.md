Object-Oriented Programming (OOP) by breaking a true/false quiz app into separate classes and modules.

How the Project Is Structured

• Question class (question_model.py): Models each question with attributes like text and answer initialized via __init__.
• Question bank (data.py): Stores a list of dictionaries containing question text and answers (often swapped later with questions fetched from Open Trivia DB).
• QuizBrain class (quiz_brain.py): Tracks question_number and score, and handles quiz logic through methods like still_has_questions(), next_question(), and check_answer().
• Main runner (main.py): Converts raw question dictionaries into a list of Question objects, creates a QuizBrain instance, and drives the game loop until all questions are answered.
