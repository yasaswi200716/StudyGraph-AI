from qa_engine import answer_question


def extract_prerequisites(topics):

    prompt = f"""
For the following topics, determine prerequisite relationships.

Example:

Statistics -> Probability
Probability -> Linear Regression
Linear Regression -> Logistic Regression

Topics:

{topics}

Return one relationship per line in the format:

TopicA -> TopicB
"""

    response = answer_question(
        "",
        prompt
    )

    return response