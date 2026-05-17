from services.openai_service import stream_openai_response
from services.ollama_service import stream_ollama_response

def get_response(model_name, user_query):

    if model_name == "OpenAI GPT":

        return stream_openai_response(user_query)

    elif model_name == "Local phi3":

        return stream_ollama_response(user_query)

    else:

        raise ValueError("Unsupported model selected")