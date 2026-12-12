import streamlit as st

# Page Configuration
st.set_page_config(
    page_title="Digital Learning",
    page_icon="📚",
    layout="wide"
)

# Session State
if "entries" not in st.session_state:
    st.session_state.entries = []

# Sidebar
with st.sidebar:
    st.header("📚 Digital Learning")
    st.write("Welcome to Digital Learning App!")
    st.write("Learn Anytime, Anywhere.")

    menu = st.selectbox(
        "Choose an Option",
        ["Home", "Courses", "Study Materials", "Quiz", "About"]
    )

# Main Title
st.title("📚 Digital Learning")
st.caption("Learn, Explore and Grow with Digital Education.")

st.divider()

if menu == "Home":
    st.header("Welcome to Digital Learning!")
    st.write(
        "Digital Learning is an online educational platform "
        "that helps students learn new skills and gain knowledge."
    )

    st.subheader("Our Features")
    st.write("📖 Easy Learning Materials")
    st.write("💻 Online Courses")
    st.write("📝 Practice Quizzes")
    st.write("🎯 Improve Your Knowledge")

elif menu == "Courses":
    st.header("Available Courses")

    courses = [
        "Python Programming",
        "Web Development",
        "Computer Basics",
        "Artificial Intelligence"
    ]

    for course in courses:
        st.write("📘 " + course)

elif menu == "Study Materials":
    st.header("Study Materials")
    st.write("Select your subject to learn.")

    subject = st.selectbox(
        "Choose Subject",
        ["Python", "Computer Science", "Mathematics"]
    )

    st.success("You selected: " + subject)

elif menu == "Quiz":
    st.header("Simple Quiz")

    answer = st.radio(
        "Which language is used for Python programming?",
        ["Python", "HTML", "CSS", "SQL"]
    )

    if st.button("Submit Answer"):
        if answer == "Python":
            st.success("Correct Answer! 🎉")
        else:
            st.error("Try Again!")

elif menu == "About":
    st.header("About Us")
    st.write(
        "Digital Learning provides a simple and easy way "
        "for students to access educational resources online."
    )

st.divider()
st.write("© 2026 Digital Learning | Learn Every Day!")

