import streamlit as st 

def base_style():
    st.markdown("""
                <style>
                    @import url('https://fonts.googleapis.com/css2?family=Bitcount+Grid+Double:wght@100..900&display=swap');
                    @import url('https://fonts.googleapis.com/css2?family=Bitcount:wght@100..900&display=swap');   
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
                        font-size: 2rem !important;
                        font-weight:  350 !important;
                        color: #000000 !important;
                    }
                    .main-title {
                        font-family: 'Bitcount Grid Double',system-ui !important;
                        font-size: 3.5rem !important;
                        font-weight:  350 !important;
                        color: #FFFFFF !important;
                    }
                    button:hover {
                        transform:scale(1.15);
                        color: black !important;
                    }
                    button p {
                        font-family: 'Bitcount Grid Double',system-ui !important;
                        font-size: 15px !important;
                        font-weight: 550 !important;
                
                    }
                </style>
                """,unsafe_allow_html=True)

def home_style():
    st.markdown("""
                <style>
                    .stApp div[data-testid="stColumn"]{
                    background-color:#F6F1E9 !important;
                    padding: 2.5rem !important;
                    border-radius:5rem !important;
                    display: flex !important;
                    flex-direction: column !important;
                    align-items: center !important;
                    text-align: center !important;
                }
                </style>
                """,unsafe_allow_html=True)
    
def user_style():
    st.markdown("""
                
                """,unsafe_allow_html=True)