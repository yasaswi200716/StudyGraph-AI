from qa_engine import answer_question


def generate_roadmap(
        topics,
        known_topics=""):

    prompt = f"""
These are the topics extracted from a study material:

{topics}

The user already knows:

{known_topics}

Generate:

1. Study order
2. Prerequisites
3. Topics that can be skipped
4. Weekly roadmap

Format clearly.
"""

    response = answer_question(
        "",
        prompt
    )

    return response