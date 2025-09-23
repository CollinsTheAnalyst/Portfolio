import streamlit as st
from PIL import Image

def render_sidebar():
    st.markdown(
        """
        <style>
        /* Sidebar floating and spaced */
        [data-testid="stSidebar"] {
            background-color: #1b4332;
            padding: 30px;
            width: 450px !important;
            margin: 25px;                 /* Float away from edges */
            border-radius: 25px;           /* Rounded corners */
            box-shadow: 5px 5px 20px rgba(0,0,0,0.4);
            height: auto !important;       /* Let it size based on content */
            max-height: 80vh;              /* Not go all the way down */
        }

        /* Sidebar text styling */
        [data-testid="stSidebar"] h1, h2, h3 {
            color: #a5d6a7;
            margin-bottom: 20px;
        }
        [data-testid="stSidebar"] p, li, div {
            color: #ffffff;
        }

        /* Boxes inside sidebar */
        .sidebar-box {
            border: 1px solid #a5d6a7;
            padding: 5px;
            margin-bottom: 40px;           /* bigger gap between boxes */
            border-radius: 10px;
            background-color: rgba(255, 255, 255, 0.05);
        }

        /* Links styling */
        .sidebar-links a {
            color: #ffffff;
            text-decoration: none;
            margin-right: 12px;
            font-weight: bold;
        }
        </style>
        """,
        unsafe_allow_html=True
    )

    with st.sidebar:
        # Profile image and name
        profile_image = Image.open("kim.png")
        st.image(profile_image, width=300)
        st.markdown(
            '<p style="text-align: center; font-size: 30px; font-weight: bold; color: #a5d6a7; margin-top: 10px;">Collins Mwiti</p>',
            unsafe_allow_html=True
        )

        st.markdown(
        '<div class="sidebar-box">Agronomist | Spatial Data Analyst | Data Scientist</div>',
        unsafe_allow_html=True)

        # Info boxes
        st.markdown(
    '<div class="sidebar-box">'
    '<i class="fas fa-envelope" style="margin-right:8px;"></i>'
    'collinsmwitikimathi@gmail.com'
    '</div>',
    unsafe_allow_html=True
)

            # Phone with icon
        st.markdown(
            '<div class="sidebar-box">'
            '<i class="fas fa-phone" style="margin-right:8px;"></i>'
            '0714326105'
            '</div>',
            unsafe_allow_html=True
        )

        st.markdown(
            """
            <style>
            .social-icon {
                display: inline-block;
                background-color: rgba(255,255,255,0.1);
                border-radius: 50%;
                width: 50px;
                height: 50px;
                line-height: 50px;
                text-align: center;
                margin: 7px;
                transition: all 0.3s ease;
            }
            .social-icon i {
                color: white;
                font-size: 28px;
                vertical-align: middle;
            }
            .social-icon:hover {
                background-color: #a5d6a7;
                transform: scale(1.2);
            }
            </style>

            <div style="text-align:center; padding-top:10px;">
                <a href="https://github.com/CollinsTheAnalyst" target="_blank" class="social-icon"><i class="fab fa-github"></i></a>
                <a href="https://www.linkedin.com/in/giswqs" target="_blank" class="social-icon"><i class="fab fa-linkedin"></i></a>
                <a href="https://twitter.com/YourXHandle" target="_blank" class="social-icon"><i class="fab fa-twitter"></i></a>
                <a href="https://medium.com/@YourMediumHandle" target="_blank" class="social-icon"><i class="fab fa-medium"></i></a>
            </div>

            <!-- Font Awesome -->
            <link rel="stylesheet" href="https://cdnjs.cloudflare.com/ajax/libs/font-awesome/6.4.0/css/all.min.css">
            """,
            unsafe_allow_html=True
        )
