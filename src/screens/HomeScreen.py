import streamlit as st 
from src.components.header import header_home
from src.components.ui.styles import base_style,home_style
def homeScreen():
    home_style()
    base_style()
   
    header_home()
    c1,c2 = st.columns(2)
    with c1:
        if st.button("Student Login"):
            st.session_state['login_type']='student'
            st.rerun()
    with c2:
        if st.button("Teacher Login"):
            st.session_state['login_type']="teacher"
            st.rerun()
