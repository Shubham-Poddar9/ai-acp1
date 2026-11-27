
import streamlit as st
from openai import OpenAI

API_KEY = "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"

client = OpenAI(
    api_key=API_KEY,
    base_url="https://api.groq.com/openai/v1"
)

Model = "openai/gpt-oss-20b"

def gen(prompt):
    try:
        response = client.chat.completions.create(
            model=Model,
            messages=[
                {
                    "role": "system",
                    "content": "You are a friendly AI Teaching Assistant. Explain concepts in simple language with clear examples."
                },
                {
                    "role": "user",
                    "content": prompt
                }
            ],
            temperature=0.5,
            max_tokens=512
        )
        return response.choices[0].message.content

    except Exception as e:
        return f"Error: {e}"


st.set_page_config(
    page_title="AI Teaching Assistant",
    page_icon="🎓",
    layout="centered"
)

st.title("🎓 AI Teaching Assistant")
st.write("Ask questions and learn different subjects with AI!")

if "history" not in st.session_state:
    st.session_state.history = []

subject = st.selectbox(
    "Choose a subject",
    ["General", "Mathematics", "Science", "Computer Science", "English", "History"]
)

question = st.text_area("Enter your question")

if st.button("Generate Answer"):
    if question.strip():
        prompt = f"Subject: {subject}\nQuestion: {question}"

        with st.spinner("Generating your answer..."):
            answer = gen(prompt)

        st.session_state.history.insert(
            0,
            {"question": question, "answer": answer}
        )

        st.success("Answer generated successfully!")

    else:
        st.warning("Please enter a question.")

if st.session_state.history:
    st.markdown("### AI Answer")

    st.write(st.session_state.history[0]["answer"])

    st.divider()

    st.markdown("### Conversation History")

    for i, chat in enumerate(st.session_state.history, 1):
        with st.expander(f"Question {i}: {chat['question']}"):
            st.write(chat["answer"])

    if st.button("Clear Conversation"):
        st.session_state.history = []
        st.rerun()
