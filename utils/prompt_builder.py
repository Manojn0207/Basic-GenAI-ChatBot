def build_prompt(user_query):
    prompt = f"""
    Answer the following questions clearly"
    User Question:
    {user_query}
    """
    return prompt