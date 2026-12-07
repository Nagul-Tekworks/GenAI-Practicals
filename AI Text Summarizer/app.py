import streamlit as st
from google import genai
from google.genai import types
from dotenv import load_dotenv
import os

load_dotenv()

api_key = os.getenv("GEMINI_API_KEY")

if not api_key:
    st.error("Gemini API key not found.")
    st.stop()

client = genai.Client(api_key=api_key)

st.title("AI Text Summarizer")

st.write(
    "Summarize long text using Google Gemini"
)

# Input text
input_text = st.text_area(
    "Paste your text here",
    height=250,
    placeholder="Paste an article or document..."
)

# Summary type
summary_type = st.selectbox(
    "Select Summary Type",
    [
        "General Summary",
        "Key Points",
        "Executive Summary",
        "Student Notes"
    ]
)

# Summary length
summary_length = st.selectbox(
    "Select Summary Length",
    ["Short", "Medium", "Detailed"]
)

# Output format
output_format = st.selectbox(
    "Select Output Format",
    ["Paragraph", "Bullet Points", "Numbered List"]
)

# Language
language = st.selectbox(
    "Select Language",
    ["English", "Telugu", "Hindi"]
)

prompt = f"""
You are an expert text summarization assistant.

Summarize the following text based on the
user's requirements.

Summary Type: {summary_type}

Summary Length: {summary_length}

Output Format: {output_format}

Language: {language}

Original Text:
{input_text}

Instructions:
1. Identify the most important information.
2. Preserve the original meaning.
3. Do not introduce unsupported facts.
4. Avoid unnecessary repetition.
5. Follow the selected output format.
6. Generate the summary in the selected language.
"""

if st.button("Generate Summary"):

    if input_text.strip():

        with st.spinner("Generating summary..."):

            try:

                response = client.models.generate_content(
                    model="gemini-2.5-flash",
                    contents=prompt,
                    config=types.GenerateContentConfig(
                        temperature=0.3
                    )
                )

                st.subheader("Generated Summary")

                st.write(response.text)

            except Exception as e:

                st.error(f"Error generating summary: {e}")

    else:

        st.warning("Please enter some text.")