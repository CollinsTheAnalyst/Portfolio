# layout.py
import streamlit as st

def main_container(sidebar_width=450, gap=30):
    """
    Returns a main container styled as a card that sits next to the sidebar.
    
    Parameters:
    - sidebar_width: width of the sidebar in px
    - gap: space between sidebar and main container in px
    """
    st.markdown(
        f"""
        <style>
        .main-container {{
            background-color: #ffffff;
            padding: 30px;
            border-radius: 20px;
            box-shadow: 3px 3px 15px rgba(0,0,0,0.2);
            margin-left: {sidebar_width + gap}px;  /* avoid overlapping sidebar */
            margin-top: 20px;
            margin-bottom: 20px;
            max-width: 1000px;
        }}
        </style>
        """,
        unsafe_allow_html=True
    )
    return st.container()
