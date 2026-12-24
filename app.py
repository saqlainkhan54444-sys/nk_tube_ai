import streamlit as st

st.set_page_config(
page_title="NK TUBE AI",
page_icon="🎬",
layout="wide"
)

st.title("🎬 NK TUBE AI")
st.subheader("Your YouTube Automation Assistant")

st.write("Welcome! Apna video topic enter karein.")

topic = st.text_input(
"Enter Your YouTube Video Topic"
)

niche = st.selectbox(
"Select Your Channel Niche",
["Tech", "Islamic", "Education", "Finance", "Entertainment"]
)

audience = st.selectbox(
"Select Your Target Audience",
["Pakistan", "India", "USA", "Worldwide"]
)

task = st.selectbox(
"What do you want to generate?",
[
"Video Script",
"Shorts Script",
"SEO Title",
"SEO Description",
"YouTube Tags",
"Hashtags",
"Thumbnail Prompt",
"Video Ideas"
]
)

if st.button("Generate Content"):
if topic:
st.info("Your topic: " + topic)
st.write("Niche:", niche)
st.write("Audience:", audience)
st.write("Selected Tool:", task)
st.warning("AI connection will be added in the next development step.")
else:
st.error("Please enter a video topic first.")

st.caption("NK TUBE AI | YouTube Automation Project")
