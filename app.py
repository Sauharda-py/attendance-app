import streamlit as st 
from src.screens.HomeScreen import homeScreen
from src.screens.StudentScreen import studentScreen
from src.screens.TeacherScreen import teacherScreen
def main():
    if 'login_type' not in st.session_state:
        st.session_state['login_type']=None
    match st.session_state['login_type']:
        case 'teacher':
            teacherScreen()
        case 'student':
            studentScreen()
        case None:
            homeScreen()
main()