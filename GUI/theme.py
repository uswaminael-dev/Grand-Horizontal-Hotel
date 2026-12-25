import streamlit as st
from pathlib import Path


def apply_theme():

    # Default theme
    if "app_theme" not in st.session_state:
        st.session_state.app_theme = "Light"

    # Theme selector in sidebar
    st.sidebar.markdown("---")
    st.sidebar.markdown("### Appearance")

    selected_theme = st.sidebar.radio(
        "Choose your theme",
        ["Light", "Dark"],
        index=0 if st.session_state.app_theme == "Light" else 1,
        horizontal=True,
        key="theme_selector"
    )

    st.session_state.app_theme = selected_theme

    # Theme variables
    if selected_theme == "Dark":

        colors = {
            "background": "#142B35",
            "surface": "#203B46",
            "surface_alt": "#294955",
            "text": "#F1F6F8",
            "secondary": "#C1D2D8",
            "primary": "#75A6B2",
            "accent": "#D7AE43",
            "border": "#3D5D68",
            "sidebar": "#102630",
            "input": "#294955",
            "table": "#203B46",
            "hover": "#315968",
            "surface_alt" : "#294955"
        }

    else:

        colors = {
            "background": "#EAF3F5",
            "surface": "#FFFFFF",
            "surface_alt": "#F4F8F9",
            "text": "#263B45",
            "secondary": "#526C78",
            "primary": "#245568",
            "accent": "#D7AE43",
            "border": "#C5D9DE",
            "sidebar": "#245568",
            "input": "#FFFFFF",
            "table": "#FFFFFF",
            "hover": "#DDECEF",
            "surface_alt" : "#F4F8F9"
        }

    # Inject selected theme variables
    theme_css = f"""
    <style>
    :root {{
        --bg: {colors["background"]};
        --surface: {colors["surface"]};
        --surface-alt: {colors["surface_alt"]};
        --text: {colors["text"]};
        --secondary: {colors["secondary"]};
        --primary: {colors["primary"]};
        --accent: {colors["accent"]};
        --border: {colors["border"]};
        --sidebar: {colors["sidebar"]};
        --input: {colors["input"]};
        --table: {colors["table"]};
        --hover: {colors["hover"]};
    }}
    </style>
    """

    st.markdown(theme_css, unsafe_allow_html=True)

    # Load global stylesheet
    css_path = Path(__file__).resolve().parent / "assets" / "style.css"

    if css_path.exists():
        with open(css_path, "r", encoding="utf-8") as file:
            st.markdown(
                f"<style>{file.read()}</style>",
                unsafe_allow_html=True
            )