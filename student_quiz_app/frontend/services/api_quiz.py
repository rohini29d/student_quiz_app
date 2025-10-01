# services/api_quiz.py

class api_quiz:
    # -----------------------------
    # Register new student (mock)
    # -----------------------------
    @staticmethod
    def register_student(name, email, password):
        # For demo, we just return success
        return {"message": f"Student {name} registered successfully!"}

    # -----------------------------
    # Login student (mock)
    # -----------------------------
    @staticmethod
    def login_student(email, password):
        # For demo, any email containing "student" is valid
        if "student" in email.lower():
            return {"student_id": 1}
        else:
            return {"error": "Invalid login"}

    # -----------------------------
    # Get questions for a topic
    # -----------------------------
    @staticmethod
    def get_questions(topic):
        if topic == "Python":
            return [
                {
                    "q": "Who developed Python?",
                    "type": "mcq",
                    "options": ["Guido van Rossum", "Dennis Ritchie", "James Gosling"],
                    "answer": "Guido van Rossum"
                },
                {
                    "q": "Python is case-sensitive when dealing with identifiers?",
                    "type": "truefalse",
                    "answer": "True"
                },
                {
                    "q": "Match languages with their creators",
                    "type": "match",
                    "left": ["Python", "C", "Java"],
                    "right": ["Guido", "Dennis", "Gosling"],
                    "answer": {"Python": "Guido", "C": "Dennis", "Java": "Gosling"}
                }
            ]

        elif topic == "HTML":
            return [
                {
                    "q": "HTML stands for?",
                    "type": "mcq",
                    "options": [
                        "Hyper Text Markup Language",
                        "HighText Machine Language",
                        "Home Tool Markup Language"
                    ],
                    "answer": "Hyper Text Markup Language"
                },
                {
                    "q": "HTML is a programming language?",
                    "type": "truefalse",
                    "answer": "False"
                }
            ]

        elif topic == "C":
            return [
                {
                    "q": "C language was developed by Dennis Ritchie?",
                    "type": "truefalse",
                    "answer": "True"
                },
                {
                    "q": "Which of the following is NOT a C keyword?",
                    "type": "mcq",
                    "options": ["int", "float", "string", "return"],
                    "answer": "string"
                }
            ]

        else:
            return []

