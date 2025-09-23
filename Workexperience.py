import streamlit as st
from sidebar import render_sidebar
from layout import main_container

render_sidebar()

with main_container():
    st.header("Work Experience")
    st.write("Details of my professional experience, roles, and achievements.")
