import streamlit as st
import datetime

# Title
st.title("🍴 FOOD DELIVERY APP",text_alignment="center")
st.divider()

# Name input
fname = st.text_input("🧑 Enter your name", placeholder="First Name")
lname = st.text_input("", placeholder="Last Name")
st.divider()

# Radio button
st.radio("Choose your gender", ("Male", "Female", "Other"))
st.divider()

# Selectbox
st.selectbox("📌 Choose your city", ("Vadodara", "Surat", "Ahmedabad", "Bharuch"))
st.divider()

# Date of birth
DOB = st.date_input("Select your DOB", datetime.date(2003, 4, 25))
st.divider()

# Multiselect
st.multiselect("🍲 Choose your favorite cuisine", ("Indian", "Chinese", "Italian", "Mexican"))
st.divider()

# Slider
st.slider("Select how many times you order food in a week", min_value=0, max_value=10, value=1)
st.divider()

# Audio Message
audio_message = st.audio_input("🎙️ Record your message")
if audio_message:
    st.write("Message recorded successfully")
    st.audio(audio_message)
st.divider()

# Food Section
st.subheader("🍔 Food Preference")

c1, c2 = st.columns(2)

with c1:
    st.markdown("### 🍕 Food Items")
    food_choice = st.multiselect("Choose food", ["Pizza", "Burger", "Pasta"])

with c2:
    st.markdown("### 🧋 Beverages")
    beverage_choice = st.multiselect("Choose beverage", ["Coke", "Juice", "Coffee", "Milkshake"])

# Text area
st.text_area("Write your comment")

# Checkbox
agree = st.checkbox("I agree")

# Button
if st.button("🛒 Place Order"):
    if not fname or not lname:
        st.warning("⚠️ Please enter your name")
    elif not agree:
        st.error("❗ Please accept terms & conditions")
    elif not food_choice:
        st.warning("🍽️ Please select at least one food item")
    else:
        st.success(f"🎊 Order placed successfully, {fname}!")
        st.toast("🚚 Your food is on the way 🍱")

st.divider()
