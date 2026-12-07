import streamlit as st
import os
import json

from dotenv import load_dotenv
from google import genai
from google.genai import types

load_dotenv()

api_key = os.getenv("GEMINI_API_KEY")

if not api_key:
    st.error("Gemini API key not found.")
    st.stop()

client = genai.Client(api_key=api_key)

st.title("AI Question & MCQ Generator")

st.write(
    "Generate questions using Google Gemini"
)

# Input type
input_type = st.selectbox(
    "Select Input Type",
    [
        "Topic",
        "Study Material"
    ]
)

# Topic or study material
source_text = st.text_area(
    "Enter Topic or Paste Study Material",
    height=200,
    placeholder="Example: Python Functions and Data Types"
)

# Question type
question_type = st.selectbox(
    "Select Question Type",
    [
        "MCQ",
        "True/False",
        "Short Answer"
    ]
)

# Number of questions
num_questions = st.slider(
    "Number of Questions",
    min_value=1,
    max_value=20,
    value=5
)

# Difficulty
difficulty = st.selectbox(
    "Select Difficulty",
    [
        "Beginner",
        "Intermediate",
        "Advanced"
    ]
)

# Include explanations
include_explanation = st.checkbox(
    "Include Explanations",
    value=True
)

# Include answers
include_answers = st.checkbox(
    "Include Correct Answers",
    value=True
)

# MCQ options
if question_type == "MCQ":

    num_options = st.selectbox(
        "Number of Options",
        [3, 4, 5],
        index=1
    )
else:
    num_options = 0


if question_type == "MCQ":
    question_instruction = f"""
    Generate MCQs with exactly {num_options} options.
    Only one option should be correct.
    """
elif question_type == "True/False":
    question_instruction = """
    Generate True/False questions.
    The options must be True and False.
    """
else:
    question_instruction = """
    Generate short-answer questions.
    Provide an expected answer.
    """

prompt = f"""
You are an expert educational assessment creator.

Generate exactly {num_questions} questions.

Input Type: {input_type}

Source Material:
{source_text}

Question Type: {question_type}

Difficulty: {difficulty}

{question_instruction}

Include Explanations: {include_explanation}

Include Correct Answers: {include_answers}

Return the questions in the required JSON format.

Ensure that the questions are relevant to the given source.
Do not invent facts outside the source material when
study material is provided.
"""

question_schema = {
    "type": "OBJECT",
    "properties": {
        "topic": {
            "type": "STRING"
        },
        "questions": {
            "type": "ARRAY",
            "items": {
                "type": "OBJECT",
                "properties": {
                    "question": {
                        "type": "STRING"
                    },
                    "type": {
                        "type": "STRING"
                    },
                    "options": {
                        "type": "ARRAY",
                        "items": {
                            "type": "STRING"
                        }
                    },
                    "correct_answer": {
                        "type": "STRING"
                    },
                    "explanation": {
                        "type": "STRING"
                    }
                },
                "required": [
                    "question",
                    "type",
                    "options",
                    "correct_answer",
                    "explanation"
                ]
            }
        }
    },
    "required": [
        "topic",
        "questions"
    ]
}

if st.button("Generate Questions"):

    if not source_text.strip():

        st.warning("Please enter a topic or study material.")

    else:

        try:

            with st.spinner("Generating questions..."):

                response = client.models.generate_content(
                    model="gemini-2.5-flash",
                    contents=prompt,
                    config=types.GenerateContentConfig(
                        temperature=0.3,
                        response_mime_type="application/json",
                        response_schema=question_schema
                    )
                )

                data = json.loads(response.text)

                questions = data["questions"]

                if len(questions) != num_questions:
                    st.warning(
                        f"Requested {num_questions} questions, "
                        f"but received {len(questions)}."
                    )

                st.subheader("Generated Questions")

                for index, q in enumerate(questions):

                    st.markdown(
                        f"### Question {index + 1}"
                    )

                    st.write(q["question"])

                    if q["type"] == "MCQ":

                        for option in q["options"]:
                            st.write(f"- {option}")

                    elif q["type"] == "True/False":

                        st.write("- True")
                        st.write("- False")

                    if include_answers:
                        st.success(
                            f"Correct Answer: {q['correct_answer']}"
                        )

                    if include_explanation:
                        st.info(
                            f"Explanation: {q['explanation']}"
                        )

        except json.JSONDecodeError:
            st.error("The model response was not valid JSON.")

        except Exception as e:
            st.error(f"Error generating questions: {e}")