import streamlit as st

st.set_page_config(page_title="Knob App", layout="centered")

# ---------------------- UPDATED STYLING ----------------------
st.markdown("""
<style>

html, body, [class*="css"]  {
    font-family: 'Segoe UI', sans-serif;
    background-color: #eef1f5;
}

.title {
    font-size: 60px;
    font-weight: 900;
    text-align: center;
    margin-bottom: 5px;
    color: #111;
    text-transform: uppercase;
    letter-spacing: 3px;
}

/* Remove subtitle since you want clean UI */
.subtitle { display: none; }

/* REMOVE WHITE SHADOWED BOX COMPLETELY */
.big-number-box {
    background: none;
    padding: 0;
    border-radius: 0;
    text-align: center;
    box-shadow: none;
    width: 100%;
    margin: 0;
    border: none;
}

/* Centered BLACK reset button */
.reset-button button {
    background-color: #000 !important;
    color: white !important;
    border-radius: 14px !important;
    padding: 16px 32px !important;
    font-size: 22px !important;
    font-weight: 800 !important;
    border: none !important;
    box-shadow: 0px 4px 12px rgba(0,0,0,0.4);
}

/* Bigger, bold input field */
.stNumberInput > div > input {
    font-size: 45px !important;
    font-weight: 900 !important;
    text-align: center !important;
    height: 80px !important;
    border-radius: 18px !important;
    color: #000 !important;
    border: 3px solid #222 !important;
}

.value-display {
    font-size: 45px;
    font-weight: 900;
    color: #000;
    margin-top: 25px;
    text-align: center;
}

</style>
""", unsafe_allow_html=True)


# ---------------------- TITLES ----------------------
st.markdown('<div class="title">⚡ KNOB APP</div>', unsafe_allow_html=True)


# ---------------------- SESSION STATE ----------------------
if "knob_value" not in st.session_state:
    st.session_state.knob_value = 0


# ---------------------- CENTERED BLACK RESET BUTTON ----------------------
c1, c2, c3 = st.columns([1,1,1])
with c2:
    st.markdown('<div class="reset-button">', unsafe_allow_html=True)
    if st.button("RESET TO ZERO"):
        st.session_state.knob_value = 0
    st.markdown('</div>', unsafe_allow_html=True)


# ---------------------- KNOB ONLY (NO WHITE BOX) ----------------------
st.markdown('<div class="big-number-box">', unsafe_allow_html=True)

st.number_input(
    " ",
    min_value=0,
    max_value=4,
    step=1,
    key="knob_value",
)

st.markdown('</div>', unsafe_allow_html=True)


# ---------------------- DISPLAY VALUE ----------------------
st.markdown(f'<div class="value-display">{st.session_state.knob_value}</div>', unsafe_allow_html=True)
