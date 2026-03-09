import streamlit as st

st.title("🎵 AI Music Studio")
st.write("Apne lyrics likhiye aur music generate kijiye!")

lyrics = st.text_area("Enter your lyrics here...", height=150)
style = st.text_input("Music Style (e.g. Pop, Rock, Jazz)")

if st.button("Generate Music"):
    if lyrics and style:
        st.info("Music generate ho raha hai... (Hugging Face se connect ho raha hai)")
    else:
        st.warning("Please enter both lyrics and style.")
