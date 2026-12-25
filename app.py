
import streamlit as st
from google import genai

# PAGE SETTINGS
st.set_page_config(
    page_title="NK TUBE AI",
    page_icon="🎬",
    layout="wide"
)

# GEMINI SETTINGS
MODEL_NAME = "gemini-3.8-flash"

# HEADER
st.title("🎬 NK TUBE AI")
st.subheader("Your Personal YouTube Automation Assistant")
st.write("Create professional YouTube content with AI.")

st.divider()

# USER INPUTS
topic = st.text_input(
    "Enter Your YouTube Video Topic",
    placeholder="Example: 10 Hidden WhatsApp Settings"
)

col1, col2 = st.columns(2)

with col1:
    niche = st.selectbox(
        "Select Your Channel Niche",
        [
            "Tech",
            "Islamic",
            "Education",
            "Finance",
            "Entertainment",
            "Health",
            "Other"
        ]
    )

with col2:
    audience = st.selectbox(
        "Select Your Target Audience",
        [
            "Pakistan",
            "India",
            "USA",
            "Worldwide"
        ]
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

language = st.selectbox(
    "Select Content Language",
    [
        "English",
        "Urdu",
        "Roman Urdu",
        "Hindi"
    ]
)

if task == "Video Script":
    length = st.selectbox(
        "Video Duration",
        ["5 Minutes", "10 Minutes", "15 Minutes", "20 Minutes"]
    )
else:
    length = "Short format"

st.divider()

# PROMPT GENERATOR
def create_prompt():
    instructions = {
        "Video Script": "Write a complete professional YouTube long video script. Include a powerful hook, introduction, detailed main content, audience retention techniques and conclusion. Target duration: " + length,

        "Shorts Script": "Write an engaging YouTube Shorts script with a powerful first 3-second hook, fast pacing, interesting facts and a strong ending.",

        "SEO Title": "Generate 10 attractive, professional and SEO-friendly YouTube video titles.",

        "SEO Description": "Write a professional YouTube description with an engaging introduction, relevant keywords, video summary and call to action.",

        "YouTube Tags": "Generate relevant YouTube SEO tags and search keywords, separated by commas.",

        "Hashtags": "Generate relevant and searchable YouTube hashtags.",

        "Thumbnail Prompt": "Write a detailed, professional AI image-generation prompt for a high-click-through-rate YouTube thumbnail. Include composition, colors, lighting and text placement.",

        "Video Ideas": "Generate 15 interesting YouTube video ideas with clickable titles and short explanations."
    }

    return f"""
You are NK TUBE AI, a professional YouTube automation assistant.

VIDEO TOPIC: {topic}
CHANNEL NICHE: {niche}
TARGET AUDIENCE: {audience}
CONTENT LANGUAGE: {language}
TASK: {task}

INSTRUCTIONS:
{instructions[task]}

Create original, useful, engaging and professional content.
Understand the target audience.
Use appropriate SEO techniques.
Avoid fake facts and misleading claims.
Format the result with clear headings.
"""

# GENERATE CONTENT
if st.button("🚀 Generate Content", type="primary"):
    if not topic.strip():
        st.error("Please enter a video topic first.")

    else:
        try:
            api_key = st.secrets["GEMINI_API_KEY"]

            client = genai.Client(api_key=api_key)

            with st.spinner("NK TUBE AI is generating your content..."):

                response = client.models.generate_content(
                    model=MODEL_NAME,
                    contents=create_prompt()
                )

                result = response.text

            if result:
                st.session_state["generated_content"] = result
                st.success("Content generated successfully!")

            else:
                st.error("AI returned an empty response. Please try again.")

        except KeyError:
            st.error(
                "Gemini API key is not configured. "
                "Please add GEMINI_API_KEY in Streamlit Secrets."
            )

        except Exception as e:
            st.error("AI generation failed. Please try again.")
            st.caption(str(e))

# DISPLAY RESULT
if st.session_state.get("generated_content"):
    st.divider()
    st.subheader("✨ Your Generated Content")

    st.markdown(st.session_state["generated_content"])

    st.download_button(
        label="📥 Download Your Content",
        data=st.session_state["generated_content"],
        file_name="nk_tube_ai_content.txt",
        mime="text/plain"
    )

# FOOTER
st.divider()
st.caption("NK TUBE AI | Powered by Google Gemini")
