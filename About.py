# home.py
import streamlit as st
from sidebar import render_sidebar  # import the sidebar

# Render sidebar
render_sidebar()

# Page content
st.header("Home Page")
st.write("Welcome to my portfolio!")
