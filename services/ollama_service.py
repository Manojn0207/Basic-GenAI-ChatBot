import ollama

def stream_ollama_response(user_query):
    print("In Ollama")
    stream = ollama.chat(
        model='phi3',
        messages=[
            {
                'role': 'user',
                'content': user_query
            }
        ],
        stream=True
    )

    for chunk in stream:
        # print(chunk['message']['content'])
        yield chunk['message']['content']