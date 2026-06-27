from langchain.messages import HumanMessage, AIMessage, SystemMessage
from langchain.chat_models import init_chat_model
from dotenv import load_dotenv
import streamlit as st

load_dotenv()

st.set_page_config(
page_title="Emotion AI Assistant",
page_icon="🤖",
layout="wide"
)

# Sidebar

with st.sidebar:
   st.title("⚙️ Settings")


assistant_type = st.selectbox(
    "Assistant Personality",
    ["Happy", "Angry", "Sad", "Funny", "Motivational"]
)

if "current_personality" not in st.session_state:
    st.session_state.current_personality = assistant_type

if st.session_state.current_personality != assistant_type:

    st.session_state.current_personality = assistant_type

    st.session_state.messages = [
        SystemMessage(
            content=f"You are a {assistant_type} AI assistant."
        )
    ]


# Title

st.title("🤖 Emotion AI Assistant")
st.caption("Chat with an AI assistant having different personalities.")

# Initialize conversation

if "messages" not in st.session_state:


 st.session_state.messages = [
    SystemMessage(
        content=f"You are a {assistant_type} AI assistant."
    )
 ]

 


# Initialize model

model = init_chat_model(
"mistral-small-2603",
model_provider="mistralai"
)

# Display chat history

for message in st.session_state.messages:


 if isinstance(message, HumanMessage):
    with st.chat_message("user"):
        st.markdown(message.content)

 elif isinstance(message, AIMessage):
    with st.chat_message("assistant"):
        st.markdown(message.content)

# Chat input at bottom

prompt = st.chat_input("Type your message...")

if prompt:

    # Show user message
    with st.chat_message("user"):
        st.markdown(prompt)

    st.session_state.messages.append(
        HumanMessage(content=prompt)
    )

    with st.chat_message("assistant"):
        with st.spinner("Thinking..."):

            response = model.invoke(
                st.session_state.messages
            )

            st.markdown(response.content)

    st.session_state.messages.append(
        AIMessage(content=response.content)
    )
