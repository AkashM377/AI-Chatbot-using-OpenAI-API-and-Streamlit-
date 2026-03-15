import streamlit as st
import ollama

CHATBOT_NAME = "ZORO"
BUILT_BY = "Built by AKASH"
TAGLINE = "YOUR AI FRIENDLY CHATBOT"


st.set_page_config(
    page_title=CHATBOT_NAME,
    page_icon="👽"
)

st.title(f"👽 {CHATBOT_NAME}")
st.write(f" **{TAGLINE}**")
st.caption(BUILT_BY)


if "messages" not in st.session_state:
    st.session_state.messages = []


def generate_llm_response(messages, model="llama3.2"):
    system_prompt = {
        "role": "system",
        "content": (
            f"You are {CHATBOT_NAME}. "
            "You are a helpful AI assistant built for technical guidance. "
            f"You were built by Akash. "
            "Be clear, concise, and professional."
        )
    }

    full_messages = [system_prompt] + messages
    response = ollama.chat(model=model, messages=full_messages)
    return response['message']['content']

for msg in st.session_state.messages:
    with st.chat_message(msg["role"]):
        st.write(msg["content"])


user_prompt = st.chat_input("Type your message...") #user input

if user_prompt:
    st.session_state.messages.append({"role": "user", "content": user_prompt})

    with st.chat_message("user"):
        st.write(user_prompt)

    with st.spinner("Thinking..."):
        try:
            reply = generate_llm_response(st.session_state.messages)

        
            st.session_state.messages.append(
                {"role": "assistant", "content": reply}
            )

            with st.chat_message("assistant"):
                st.write(reply)

        except Exception as e:
            st.error(f"Error: {str(e)}")
