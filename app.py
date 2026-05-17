import streamlit as st

from services.model_router import get_response

st.set_page_config(
    page_title="Streaming GenAI Chatbot",
    page_icon="🤖"
)

st.title("🤖 Streaming GenAI Chatbot")

# Sidebar
selected_model = st.sidebar.selectbox(
    "Choose Model",
    [
        "Local phi3",
        "OpenAI GPT"
    ]
)

# Session state
if "messages" not in st.session_state:
    st.session_state.messages = []

# Display history
for message in st.session_state.messages:

    with st.chat_message(message["role"]):
        st.markdown(message["content"])

# User input
user_input = st.chat_input("Ask anything")

if user_input:

    # Store user message
    st.session_state.messages.append(
        {
            "role": "user",
            "content": user_input
        }
    )

    # Display user message
    with st.chat_message("user"):
        st.markdown(user_input)

    # Assistant response area
    with st.chat_message("assistant"):

        response_placeholder = st.empty()

        full_response = ""

        # Stream response
        for chunk in get_response(selected_model, user_input):

            full_response += chunk

            response_placeholder.markdown(full_response)

    # Store assistant response
    st.session_state.messages.append(
        {
            "role": "assistant",
            "content": full_response
        }
    )
    print(st.session_state.messages)