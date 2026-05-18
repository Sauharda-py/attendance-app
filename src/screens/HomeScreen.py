import streamlit as st 
from src.components.header import header_home
from src.components.ui.styles import base_style,home_style
from src.components.footer import footer_home
def homeScreen():
    home_style()
    base_style()
   
    header_home()
    c1,c2 = st.columns(2,gap="large")
    teacher_image="src/images/teacher.png"
    student_image="src/images/student.png"

    with c1:
        st.header("Student Login")
        st.image(f"{student_image}",width=120)
        if st.button("Student\nPortal",type="secondary"):
            st.session_state['login_type']='student'
            st.rerun()
    with c2:
        st.header("Teacher Login")
        st.image(f"{teacher_image}", width=120)
        if st.button("Teacher\nPortal"):
            st.session_state['login_type']="teacher"
            st.rerun()
    #footer_home()
