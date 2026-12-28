

import streamlit as st

st.set_page_config(
    page_title="Grand Horizon | DB Project",
    page_icon="🏨",
    layout="wide",
    initial_sidebar_state="collapsed"
)

from auth import require_login
require_login()

# Hide default Streamlit navigation on the landing page
st.markdown("""
<style>
[data-testid="stSidebar"] {
    display: none;
}

[data-testid="stHeader"] {
    background: transparent !important;
}

#MainMenu, footer {
    visibility: hidden;
}

.stApp {
    background: #102D38;
}

.block-container {
    padding-top: 1rem;
    padding-bottom: 1rem;
    max-width: 1250px;
}

/* Background animation */
.landing {
    position: relative;
    overflow: hidden;
    min-height: 650px;
    padding: 55px 35px;
    border-radius: 24px;
    background:
        radial-gradient(ellipse at 15% 20%, #397184 0%, transparent 40%),
        radial-gradient(ellipse at 85% 80%, #795C3B 0%, transparent 35%),
        linear-gradient(135deg, #102D38, #183F4C 55%, #102630);
    color: white;
    text-align: center;
    animation: fadeIn 1.5s ease;
}

.landing::before,
.landing::after {
    content: "";
    position: absolute;
    border: 1px solid rgba(215,174,67,0.25);
    border-radius: 50%;
    width: 420px;
    height: 420px;
    animation: float 9s ease-in-out infinite;
}

.landing::before {
    top: -230px;
    left: -150px;
}

.landing::after {
    bottom: -270px;
    right: -130px;
    animation-delay: 2s;
}

.content {
    position: relative;
    z-index: 2;
}

.eyebrow {
    color: #E4C879;
    font-size: 12px;
    letter-spacing: 4px;
    font-weight: 700;
    animation: reveal 1.5s ease;
}

.hotel-icon {
    font-size: 55px;
    margin: 24px 0 10px;
    animation: float 4s ease-in-out infinite;
}

.brand {
    font-family: Georgia, serif;
    font-size: clamp(38px, 7vw, 72px);
    font-weight: 600;
    letter-spacing: 5px;
    color: #FFFFFF;
    margin: 10px 0;
    animation: reveal 1.8s ease;
}

.gold-line {
    width: 120px;
    height: 2px;
    margin: 22px auto;
    background: #D7AE43;
    animation: expand 2s ease;
}

.subtitle {
    color: #E8D6A5;
    font-size: 17px;
    letter-spacing: 4px;
    font-weight: 600;
}

.description {
    color: #D5E3E7;
    font-size: 14px;
    margin-top: 15px;
}

.info-panel {
    margin: 40px auto 10px;
    max-width: 900px;
    background: rgba(255,255,255,0.07);
    border: 1px solid rgba(255,255,255,0.16);
    border-radius: 18px;
    padding: 25px;
    backdrop-filter: blur(8px);
    animation: reveal 2.2s ease;
}

.info-heading {
    color: #D7AE43;
    font-size: 11px;
    font-weight: 700;
    letter-spacing: 2px;
    margin-bottom: 12px;
}

.info-name {
    color: #FFFFFF;
    font-size: 15px;
    font-weight: 600;
}

.info-detail {
    color: #D2E0E5;
    font-size: 12px;
    margin-top: 5px;
}

.footer-note {
    color: #B9CDD3;
    font-size: 11px;
    letter-spacing: 1px;
    margin-top: 25px;
}

@keyframes fadeIn {
    from {opacity: 0;}
    to {opacity: 1;}
}

@keyframes reveal {
    from {opacity: 0; transform: translateY(20px);}
    to {opacity: 1; transform: translateY(0);}
}

@keyframes expand {
    from {width: 0;}
    to {width: 120px;}
}

@keyframes float {
    0%, 100% {transform: translateY(0);}
    50% {transform: translateY(15px);}
}

/* Explore button */
.stButton > button {
    background: #D7AE43 !important;
    color: #183F4C !important;
    border: none !important;
    border-radius: 30px !important;
    padding: 12px 35px !important;
    font-weight: 800 !important;
    letter-spacing: 1px;
    transition: all 0.3s ease;
}

.stButton > button:hover {
    background: #F0D17A !important;
    transform: translateY(-3px);
    box-shadow: 0 8px 25px rgba(215,174,67,0.25);
}
</style>
""", unsafe_allow_html=True)


# LANDING PAGE
st.html("""
<div class="landing">
  <div class="content">

    <div class="eyebrow">
      COMSATS UNIVERSITY ISLAMABAD
    </div>

    <div class="hotel-icon">🏨</div>

    <div class="brand">
      GRAND HORIZON
    </div>

    <div class="gold-line"></div>

    <div class="subtitle">
      HOTEL MANAGEMENT SYSTEM
    </div>

    <div class="description">
      A Database System Project
    </div>

    <div class="info-panel">

      <div class="info-heading">PROJECT DEVELOPED BY</div>

      <div style="display:flex; justify-content:center;
                  gap:70px; flex-wrap:wrap;">

        <div>
          <div class="info-name">Uswa Minael</div>
          <div class="info-detail">FA25-BDS-050</div>
        </div>

        <div>
          <div class="info-name">Maheen Akbar</div>
          <div class="info-detail">FA25-BDS-025</div>
        </div>

      </div>

      <div class="gold-line"></div>

      <div class="info-heading">PROJECT INSTRUCTORS</div>

      <div style="display:flex; justify-content:center;
                  gap:70px; flex-wrap:wrap;">

        <div>
          <div class="info-name">Dr. Nusrat Shaheen</div>
          <div class="info-detail">Theory Instructor</div>
        </div>

        <div>
          <div class="info-name">Ms. Nazish Bashir</div>
          <div class="info-detail">Lab Instructor</div>
        </div>

      </div>

    </div>

    <div class="footer-note">
      DEPARTMENT OF COMPUTER SCIENCE
      &nbsp; | &nbsp;
      DATABASE SYSTEMS
    </div>

  </div>
</div>
""")


# PROJECT ENTRY BUTTON
st.write("")

left, center, right = st.columns([1, 1, 1])

with center:
    if st.button("EXPLORE PROJECT  →", use_container_width=True):
        st.switch_page("pages/1_Dashboard.py")

st.markdown("""
<p style="text-align:center; color:#B9CDD3;
font-size:11px; margin-top:18px;">
A complete database-driven hotel management solution
</p>
""", unsafe_allow_html=True)