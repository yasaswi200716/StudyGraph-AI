from qa_engine import answer_question


def extract_topics(text):

    prompt = f"""
Extract all major topics and subtopics from the following study material.

Return them hierarchically.

Example:

Machine Learning

- Supervised Learning
    - Linear Regression
    - Logistic Regression

- Unsupervised Learning
    - K Means

Study Material:

{text[:12000]}
"""

    response = answer_question(
        "",
        prompt
    )

    return response