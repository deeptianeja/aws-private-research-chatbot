
import streamlit as st
from retrieve import retrieve_documents

st.set_page_config(
    page_title="Kids Research Assistant",
    page_icon="📚"
)

st.title("📚 Kids Research Assistant")

st.write(
    "Explore your research documents "
    "and discover useful information."
)

question = st.text_input(
    "What would you like to research?"
)

if st.button("Find Information"):

    if question.strip():

        with st.spinner("Searching your research documents..."):

            results = retrieve_documents(question)

        if results:
            st.subheader("Research Findings")

            for i, result in enumerate(results, start=1):

                st.markdown(f"### Result {i}")

                st.write(result["content"].get("text", ""))

                st.caption(
                    f"Relevance score: {result.get('score')}"
                )

                st.caption(
                    f"Source: {result.get('location')}"
                )
    else:
        st.warning("Please enter a research question.")
