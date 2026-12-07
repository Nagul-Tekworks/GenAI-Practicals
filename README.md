# GenAI-Practicals
# 1. AI Email & content writing
1. Project Objective
Build an AI-powered writing assistant that generates professional emails, LinkedIn posts, announcements and other content based on user instructions.

Unlike Project 01, where we directly passed the user's prompt to Gemini, this project introduces Prompt Engineering and System Instructions.
Expected application
The user selects:
- Content Type: Email
- Tone: Professional
- Length: Short
- Topic: Requesting two days of leave.
The application generates a professional email based on these requirements.

# 2: AI Text Summarizer
1. Project objective
Build an AI-powered application that accepts long text as input and generates a summarized version based on the user's requirements.

For example:

Input:

A user pastes a long explanation about Artificial Intelligence, Machine Learning and Deep Learning.

Expected output:

The application generates a concise summary containing the important points.

The user should be able to select:
- Summary type
- Summary length
- Output format
- Language

# 3. AI Question & MCQ Generator

1. Project objective
Build an AI-powered application that generates questions and multiple-choice questions (MCQs) based on a topic or provided study material.

The user should be able to select:
- Topic or source text
- Number of questions
- Question type
- Difficulty level
- Number of options
- Whether explanations are required
Example input:
Field	Selection
Topic	Python Programming
Questions	5
Question Type	MCQ
Difficulty	Beginner
Options	4
Explanation	Yes

Expected output:
1. What is Python?
2. Which keyword is used to define a function in Python?
3. Which data type is immutable in Python?
Each question should have options, the correct answer and an explanation.