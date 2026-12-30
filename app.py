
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

# SESSION STATE
if "generated_content" not in st.session_state:
    st.session_state["generated_content"] = ""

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

# CHANNEL NICHE
niche_options = [
    "Tech",
    "Islamic",
    "Education",
    "Finance",
    "Entertainment",
    "Health",
    "Gaming",
    "YouTube Automation",
    "AI Tools",
    "Digital Marketing",
    "Freelancing",
    "Islamic History",
    "Mobile Technology",
    "Custom / Enter My Own Niche"
]

niche_choice = st.selectbox(
    "Select Your Channel Niche",
    niche_options
)

if niche_choice == "Custom / Enter My Own Niche":
    niche = st.text_input(
        "Enter Your Custom Channel Niche",
        placeholder="Example: Islamic History"
    )
else:
    niche = niche_choice

# MULTIPLE COUNTRY SELECTION
countries = [
    "Pakistan",
    "India",
    "United States",
    "United Kingdom",
    "Canada",
    "Australia",
    "United Arab Emirates",
    "Saudi Arabia",
    "Bangladesh",
    "Germany",
    "France",
    "Turkey",
    "Worldwide"
]

audience = st.multiselect(
    "Select Your Target Countries (Multiple Selection)",
    countries,
    default=["Pakistan", "India"]
)

st.divider()

# MULTIPLE FEATURE SELECTION
available_tasks = [
    "Video Script",
    "Shorts Script",
    "SEO Title",
    "SEO Description",
    "YouTube Tags",
    "Hashtags",
    "Thumbnail Prompt",
    "Video Ideas",
    "Topic Research"
]

selected_tasks = st.multiselect(
    "What do you want to generate? (Select Multiple Features)",
    available_tasks,
    default=["Video Script"]
)

# CONTENT LANGUAGE
language = st.selectbox(
    "Select Content Language",
    [
        "English",
        "Urdu",
        "Roman Urdu",
        "Hindi"
    ]
)

# VIDEO DURATION
if "Video Script" in selected_tasks:
    length = st.selectbox(
        "Long Video Duration",
        [
            "5 Minutes",
            "10 Minutes",
            "15 Minutes",
            "20 Minutes"
        ]
    )
else:
    length = "Not required"

st.divider()

# PROMPT GENERATOR
def create_prompt():

    instructions = {
        "Video Script": (
            f"Write a complete professional YouTube long video script "
            f"for approximately {length}. Include a powerful hook, "
            "introduction, detailed main content, audience retention "
            "techniques, transitions and conclusion."
        ),

        "Shorts Script": (
            "Write an engaging YouTube Shorts script with a powerful "
            "first 3-second hook, fast pacing, interesting facts "
            "and a strong ending."
        ),

        "SEO Title": (
            "Generate 10 attractive, professional and SEO-friendly "
            "YouTube video titles."
        ),

        "SEO Description": (
            "Write a professional YouTube description with an engaging "
            "introduction, relevant keywords, video summary and call to action."
        ),

        "YouTube Tags": (
            "Generate relevant YouTube SEO tags and search keywords, "
            "separated by commas."
        ),

        "Hashtags": (
            "Generate relevant, searchable and topic-specific YouTube hashtags."
        ),

        "Thumbnail Prompt": (
            "Write a detailed professional AI image-generation prompt "
            "for a high-click-through-rate YouTube thumbnail. Include "
            "composition, colors, lighting, subject and text placement."
        ),

        "Video Ideas": (
            "Generate 15 interesting YouTube video ideas with clickable "
            "titles and short explanations."
        ),

        "Topic Research": (
            "Research and explain the topic using your available knowledge. "
            "Include important subtopics, audience interests, useful keywords "
            "and content angles. Clearly identify anything that needs "
            "independent fact verification."
        )
    }

    selected_instructions = ""

    for task in selected_tasks:
        selected_instructions += (
            f"\n\n### {task}\n"
            f"{instructions[task]}"
        )

    return f"""
You are NK TUBE AI, a professional YouTube automation assistant.

VIDEO TOPIC: {topic}

CHANNEL NICHE: {niche}

TARGET COUNTRIES: {", ".join(audience)}

CONTENT LANGUAGE: {language}

SELECTED FEATURES:
{", ".join(selected_tasks)}

TASK INSTRUCTIONS:
{selected_instructions}

IMPORTANT RULES:

1. Generate ALL selected features in one response.
2. Do not skip any selected feature.
3. Give every feature its own clear heading.
4. Keep the content professional, original and engaging.
5. Understand the target audience and selected countries.
6. Use appropriate YouTube SEO techniques.
7. Use the selected content language.
8. Avoid fake facts and misleading claims.
9. Make the content useful for YouTube creators.
10. Format everything with clear headings and paragraphs.
"""

# GENERATE CONTENT
if st.button("🚀 Generate Content", type="primary"):

    if not topic.strip():
        st.error("Please enter a video topic first.")

    elif not niche.strip():
        st.error("Please enter your custom channel niche.")

    elif not audience:
        st.error("Please select at least one target country.")

    elif not selected_tasks:
        st.error("Please select at least one content feature.")

    else:
        try:
            api_key = st.secrets["GEMINI_API_KEY"]

            client = genai.Client(api_key=api_key)

            with st.spinner(
                "NK TUBE AI is generating all your selected content..."
            ):

                response = client.models.generate_content(
                    model=MODEL_NAME,
                    contents=create_prompt()
                )

                result = response.text

            if result and result.strip():

                st.session_state["generated_content"] = result

                st.success(
                    "All selected content generated successfully!"
                )

            else:
                st.error(
                    "AI returned an empty response. Please try again."
                )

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

    st.markdown(
        st.session_state["generated_content"]
    )

    st.download_button(
        label="📥 Download Your Complete Content",
        data=st.session_state["generated_content"],
        file_name="nk_tube_ai_complete_content.txt",
        mime="text/plain"
    )

    if st.button("🗑️ Clear Generated Content"):
        st.session_state["generated_content"] = ""
        st.rerun()

# FOOTER
st.divider()

st.caption(
    "NK TUBE AI | Powered by Google Gemini"
)

