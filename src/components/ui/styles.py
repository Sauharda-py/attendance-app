import streamlit as st 

def base_style():
    st.markdown("""
                <style>
                    @import url('https://fonts.googleapis.com/css2?family=Bitcount+Grid+Double:wght@100..900&display=swap');
                   #MainMenu, footer, header {
                        visibility: hidden;
                    }
                    .stApp {
                        background: #064E3B !important;
                    } 
                    .block-container {
                        padding-top:1.5rem !important;
                    }
                    h2 {
                        font-family: 'Bitcount Grid Double',system-ui !important;
                        font-size: 3.5rem !important;
                        font-weight:  350 !important;
                        color: #FFFFFF !important;
                    }
                </style>
                """,unsafe_allow_html=True)

def home_style():
    st.markdown("""
                <style>

                </style>
                """,unsafe_allow_html=True)
    
def user_style():
    st.markdown("""
                
                """,unsafe_allow_html=True)