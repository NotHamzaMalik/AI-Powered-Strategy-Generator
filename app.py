import streamlit as st
import helper

st.set_page_config(page_title="AI Strategy Generator", page_icon="💡")
st.title("💡 AI-Powered Strategy Generator")
st.markdown("Generate innovative business ideas, strategy plans, and actionable steps instantly.")
st.markdown("Type your business domain or topic below and get AI-powered suggestions.")

user_input = st.text_input("Enter your business domain or topic:")

if user_input:
    with st.spinner("AI is generating strategies..."):
        try:
            response = helper.generate_strategy(user_input)
            st.subheader("AI Response")
            st.write(response)
        except Exception as e:
            st.error(f"Error: {str(e)}")

st.markdown("---")
st.markdown("Developed by Hamza Malik")