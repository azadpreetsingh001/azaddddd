import streamlit as st
import random
import string

# ---------- Password Generator ----------
def generate_password(length, use_upper, use_lower, use_digits, use_symbols):
    pool = ''
    if use_upper:
        pool += string.ascii_uppercase
    if use_lower:
        pool += string.ascii_lowercase
    if use_digits:
        pool += string.digits
    if use_symbols:
        pool += string.punctuation

    if not pool:
        return "⚠️ Select at least one character type!"

    return ''.join(random.choice(pool) for _ in range(length))

# ---------- Password Strength Checker ----------
def password_strength(password):
    score = 0
    if len(password) >= 8:
        score += 25
    if any(c.isupper() for c in password):
        score += 15
    if any(c.islower() for c in password):
        score += 15
    if any(c.isdigit() for c in password):
        score += 15
    if any(c in string.punctuation for c in password):
        score += 20
    if len(password) >= 12:
        score += 10
    return min(score, 100)

# ---------- Password Usage Suggestion ----------
def usage_recommendation(score):
    if score < 50:
        return "❌ Too Weak! Don't use this password anywhere."
    elif score < 75:
        return "⚠️ Okay for social media or entertainment accounts."
    elif score < 90:
        return "✅ Good for emails, shopping sites, and work accounts."
    else:
        return "🔒 Excellent! Safe for banking and sensitive data."

# ---------- Streamlit UI ----------
st.set_page_config(page_title="🔐 Password Generator", layout="centered")
st.title("🔐 Smart Password Generator & Strength Checker")

# Tabs: Generator and Checker
tab1, tab2 = st.tabs(["🧪 Generate Password", "🛡️ Check Password Strength"])

# --- Tab 1: Password Generator ---
with tab1:
    st.subheader("🎯 Customize Your Password")

    length = st.slider("Select Password Length", 4, 32, 12)

    col1, col2 = st.columns(2)
    with col1:
        use_upper = st.checkbox("🔠 Uppercase", True)
        use_lower = st.checkbox("🔡 Lowercase", True)
    with col2:
        use_digits = st.checkbox("🔢 Digits", True)
        use_symbols = st.checkbox("🔣 Symbols", True)

    if st.button("🚀 Generate Password"):
        password = generate_password(length, use_upper, use_lower, use_digits, use_symbols)

        if "⚠️" in password:
            st.warning(password)
        else:
            st.success(f"✅ Generated Password: `{password}`")
            score = password_strength(password)
            st.progress(score)
            st.info(f"Strength Score: **{score}%**")
            st.code(usage_recommendation(score))
            st.balloons()

# --- Tab 2: Password Checker ---
with tab2:
    st.subheader("🔍 Enter a Password to Check")
    user_pw = st.text_input("Enter your password", type="password")

    if user_pw:
        score = password_strength(user_pw)
        st.progress(score)
        st.info(f"Strength Score: **{score}%**")
        st.code(usage_recommendation(score))
