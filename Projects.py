import streamlit as st
from sidebar import render_sidebar
from layout import main_container

render_sidebar()

with main_container():
    st.header("Projects")
    st.write("Here are some of my projects and portfolio pieces.")
