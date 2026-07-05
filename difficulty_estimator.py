from qa_engine import answer_question


def estimate_difficulty(topics):

    prompt = f"""
For each topic below, estimate:

1. Difficulty level (Easy, Medium, Hard)
2. Estimated study time in hours

Format:

Topic | Difficulty | Time

Topics:

{topics}
"""

    response = answer_question(
        "",
        prompt
    )

    return response