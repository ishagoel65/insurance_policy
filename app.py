import streamlit as st

from src.qa_chain import ask_question

st.set_page_config(
    page_title="Insurance Policy Assistant",
    page_icon="🏥",
    layout="wide"
)

st.title("🏥 Insurance Policy Assistant")

st.markdown(
    "Ask questions about health insurance policy documents using AI."
)

question = st.text_area(
    "Ask your question",
    placeholder="Example: What is the waiting period for pre-existing diseases?"
)

if st.button("🔍 Ask Question"):

    if question.strip() == "":
        st.warning("Please enter a question.")
    else:

        with st.spinner("Searching policy documents..."):

            answer, sources = ask_question(question)

        st.subheader("Answer")

        st.write(answer)

        st.subheader("Sources")

        for source in sources:

            st.write(
                f"**{source['company']}** | "
                f"{source['policy']} | "
                f"Page {source['page']}"
            )