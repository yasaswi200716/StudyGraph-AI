from qa_engine import answer_question


def generate_study_plan(
        topics,
        days_available,
        known_topics):

    prompt = f"""
Topics:

{topics}

User already knows:

{known_topics}

Available time:

{days_available} days

Generate:

1. Weekly study schedule
2. Daily topics
3. Topic sequence
4. Time allocation

Format clearly.
"""

    response = answer_question(
        "",
        prompt
    )

    return response