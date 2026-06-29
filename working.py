import streamlit as st
import time

# Set up page title and icon
st.set_page_config(page_title="Special Message", page_icon="❤️", layout="centered")

# Custom CSS to make it look clean and centered
st.markdown("""
    <style>
    .big-font { font-size:24px !important; font-weight: bold; }
    .love-font { font-size:20px !important; color: #ff4b4b; font-weight: bold; }
    </style>
""", unsafe_allow_html=True)

# Initialize session state to track the steps
if 'step' not in st.session_state:
    st.session_state.step = 1

# --- STEP 1: WELCOME ---
if st.session_state.step >= 1:
    st.title("Assalam o Alaikum 👋")
    st.subheader("This app is made by Muhammad Ahmad")
    
    if st.session_state.step == 1:
        st.write("---")
        q1 = st.radio(
            "To start things off, please tell me if you are the Father or the Mother of the child:",
            ["Select an option", "Father", "Mother"],
            key="parent_input"
        )
        
        if q1 != "Select an option":
            st.session_state.parent = q1
            if st.button("Next ➡️", key="btn1"):
                st.session_state.step = 2
                st.rerun()

# --- STEP 2: THE SATISFACTION CHECK ---
if st.session_state.step >= 2:
    st.write("---")
    st.success(f"### Welcome {st.session_state.parent}! 🎉")
    
    if st.session_state.step == 2:
        q2 = st.radio(
            "Are you happy with your son?",
            ["Select an option", "Yes", "No"],
            key="happy_input"
        )
        
        if q2 == "Yes":
            if st.button("Next ➡️", key="btn2"):
                st.session_state.step = 3
                st.rerun()
        elif q2 == "No":
            st.warning("Let's try that again... 😉 (Hint: There's only one right answer!)")

# --- STEP 3: THE CLIMAX & ULTIMATE GOAL 💰 ---
if st.session_state.step >= 3:
    st.write("---")
    st.markdown('<p class="big-font">That is great to hear! He might not say it, but he loves you more than anything! ❤️</p>', unsafe_allow_html=True)
    
    if st.session_state.step == 3:
        st.markdown("### Now for the most important question... 🤔")
        q3 = st.text_input("When is the pocket money going to increase?")
        
        if q3:
            if st.button("Submit Final Answer 🚀", key="btn3"):
                st.session_state.step = 4
                st.rerun()

# --- STEP 4: THE GRAND FINALE ---
if st.session_state.step >= 4:
    st.write("---")
    with st.spinner("Processing final request..."):
        time.sleep(1.5) # Simulates a dramatic loading pause
    
    st.balloons() # Throws celebratory balloons on screen!
    st.error("💡 Try to increase the pocket money as soon as possible.")
    st.markdown('<p class="love-font">✨ I love you Guys, I will always be your son and I will always love you. ✨</p>', unsafe_allow_html=True)
    
    if st.button("Restart App 🔄"):
        # Reset everything
        for key in list(st.session_state.keys()):
            del st.session_state[key]
        st.rerun()