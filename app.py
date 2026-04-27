import streamlit as st 

def main():
    st.title("Hello there")
    name = st.text_input("Enter your name")
    
    c1,c2 = st.columns(2,gap="small")
    
    with c1:
        if st.button("Button1",type='primary',key='nameButton',width='stretch'):
            print(name)
    with c2:
        if st.button("Button2",type="secondary",key="btn2",width='stretch'):
            print(name)
main()