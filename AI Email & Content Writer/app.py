import streamlit as st
from google import genai
from dotenv import load_dotenv
import os

#Get environmental variables
load_dotenv()

#Get API key from .env file
api_key=os.getenv("Gemini_Api_key")

#Initialize client
client=genai.Client(api_key=api_key)

st.title("AI Email & Content Writer")
st.write("Generate professional content using Google Gemini")

# Content type
content_type = st.selectbox(
    "Select Content Type",
    [
        "Professional Email",
        "LinkedIn Post",
        "Announcement",
        "Article"
    ]
)

# Tone selection
tone = st.selectbox(
    "Select Tone",
    [
        "Professional",
        "Friendly",
        "Formal",
        "Conversational",
        "Persuasive"
    ]
)

# Length selection
length = st.selectbox(
    "Select Content Length",
    [
        "Short",
        "Medium",
        "Detailed"
    ]
)

# User topic
topic = st.text_area(
    "Enter your topic or instructions",
    placeholder="Example: Requesting two days of leave"
)

if st.button("Generate"):
    prompt = f"""
        You are an expert content writing assistant.
        Generate the following content based on user requirements.
        Content Type: {content_type}
        Tone: {tone}
        Length: {length}
        Topic: {topic}
        Follow these instructions:
        1. Maintain proper grammar.
        2. Use clear and meaningful sentences.
        3. Follow the selected tone.
        4. Avoid unnecessary explanations.
        5. Generate only the requested content.
        """
    response=client.models.generate_content(model="gemini-2.5-flash",contents=prompt)

    st.write(response.text)