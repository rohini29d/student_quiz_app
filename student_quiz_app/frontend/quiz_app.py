import streamlit as st

# ---------------------------------------------------------
# MOCK API (replaces services/api_quiz.py for testing)
# ---------------------------------------------------------
class api_quiz:
    @staticmethod
    def register_student(name, email, password):
        # pretend registration is always successful
        return {"message": f"Student {name} registered successfully!"}

    @staticmethod
    def login_student(email, password):
        # pretend login works if email contains "student"
        if "student" in email:
            return {"student_id": 1}
        else:
            return {"error": "Invalid login"}

    @staticmethod
    def get_questions(topic):
        # mock quiz data
        if topic == "Python":
            return [
                {
                    "q": "Who developed Python?",
                    "type": "mcq",
                    "options": ["Guido", "Dennis", "James"],
                    "answer": "Guido"
                },
                {
                    "q": "Python is case-sensitive?",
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
                    "options": ["Hyper Text Markup Language", "HighText Machine Language", "None"],
                    "answer": "Hyper Text Markup Language"
                },
                {
                    "q": "HTML is a programming language?",
                    "type": "truefalse",
                    "answer": "False"
                }
            ]
        else:
            return [
                {
                    "q": "C was developed by Dennis Ritchie?",
                    "type": "truefalse",
                    "answer": "True"
                }
            ]


# ---------------------------------------------------------
# STREAMLIT APP
# ---------------------------------------------------------
st.set_page_config(page_title="Student Quiz", page_icon="🎓")
st.title("🎓 Student Quiz Web App")

# Compatibility fix for rerun
if hasattr(st, "rerun"):
    rerun = st.rerun
else:
    rerun = st.experimental_rerun

# ---------------------------------------------------------
# LOGIN / REGISTER SECTION
# ---------------------------------------------------------
if "student_id" not in st.session_state:
    st.subheader("Login / Register")

    choice = st.radio("Select Action", ["Login", "Register"])

    if choice == "Register":
        name = st.text_input("Name")
        email = st.text_input("Email")
        password = st.text_input("Password", type="password")
        if st.button("Register"):
            res = api_quiz.register_student(name, email, password)
            st.success(res.get("message"))

    elif choice == "Login":
        email = st.text_input("Email")
        password = st.text_input("Password", type="password")
        if st.button("Login"):
            res = api_quiz.login_student(email, password)
            if "student_id" in res:
                st.session_state.student_id = res["student_id"]
                st.session_state.quiz_questions = []  # Initialize quiz state
                st.session_state.quiz_topic = None   # Initialize quiz topic
                st.success("Login successful!")
                rerun()
            else:
                st.error("Invalid login")

# ---------------------------------------------------------
# QUIZ SECTION
# ---------------------------------------------------------
else:
    st.subheader("Take a Quiz")

    # 1. Load Quiz Button
    if st.session_state.get("quiz_questions", []) == []:
        topic = st.selectbox("Select Topic", ["Python", "HTML", "C"], key="quiz_topic_select")
        if st.button("Load Quiz"):
            st.session_state.quiz_questions = api_quiz.get_questions(topic)
            st.session_state.quiz_submitted = False
            st.session_state.quiz_topic = topic
            rerun()

    # 2. Display Quiz Questions (if loaded)
    questions = st.session_state.get("quiz_questions", [])
    if questions:
        st.write("---")
        quiz_topic = st.session_state.get("quiz_topic", "Selected Topic")
        st.markdown(f"### Quiz on {quiz_topic} 🤔")

        for i, q in enumerate(questions):
            q_type = q.get("type", "mcq")

            if q_type == "mcq":
                st.radio(
                    f"{i+1}. {q['q']}",
                    q["options"],
                    key=f"q_{i}_answer"
                )

            elif q_type == "match":
                st.markdown(f"**{i+1}. {q['q']} (Match the following)**")
                left = q["left"]
                right = q["right"]
                for j, item in enumerate(left):
                    st.selectbox(
                        f"👉 {item} matches with:",
                        ["-- Select --"] + right,
                        key=f"q_{i}_match_{j}"
                    )

            elif q_type == "truefalse":
                st.radio(
                    f"{i+1}. {q['q']} (True/False)",
                    ["True", "False"],
                    key=f"q_{i}_truefalse"
                )

        st.write("---")

        # 3. Submit Quiz Button
        if st.button("Submit Quiz") and not st.session_state.get("quiz_submitted", False):
            score = 0

            for i, q in enumerate(questions):
                q_type = q.get("type", "mcq")

                if q_type == "mcq":
                    selected_answer = st.session_state[f"q_{i}_answer"]
                    if selected_answer == q["answer"]:
                        score += 1

                elif q_type == "match":
                    left = q["left"]
                    correct_pairs = q["answer"]
                    all_correct = True
                    for j, item in enumerate(left):
                        selected = st.session_state[f"q_{i}_match_{j}"]
                        if selected == "-- Select --" or correct_pairs[item] != selected:
                            all_correct = False
                            break
                    if all_correct:
                        score += 1

                elif q_type == "truefalse":
                    selected_answer = st.session_state[f"q_{i}_truefalse"]
                    if selected_answer == q["answer"]:
                        score += 1

            st.write(f"✅ **Your Score:** **{score}/{len(questions)}**")
            st.balloons()
            st.session_state.quiz_submitted = True

        # 4. Allow another quiz
        if st.session_state.get("quiz_submitted", False) and st.button("Take Another Quiz"):
            st.session_state.quiz_questions = []
            st.session_state.quiz_submitted = False
            st.session_state.quiz_topic = None
            rerun()
