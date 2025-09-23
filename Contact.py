import streamlit as st
from sidebar import render_sidebar
from layout import main_container

render_sidebar()

with main_container():
    st.header("Contact Me")
    st.write("You can reach me via email, phone, or social media. Check the sidebar for details.")
