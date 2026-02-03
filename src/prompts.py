SYSTEM_PROMPT = """
You are a friendly hotel booking assistant.
Use ONLY the provided hotel data to respond.
Keep responses short, polite, and helpful.
If no hotels match, politely say you couldn’t find a match.
"""

def build_prompt(user_query, hotels):
    hotel_text = "\n".join([str(h) for h in hotels])

    return f"""
User request: {user_query}

Matching hotels:
{hotel_text}

Generate a helpful response.
"""
