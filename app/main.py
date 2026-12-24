
import streamlit as st

from retrieve import retrieve_documents
from upload import upload_document
from ingestion import start_ingestion


# --------------------------------
# Page Configuration
# --------------------------------

st.set_page_config(
    page_title="Kids Research Assistant",
    page_icon="📚",
    layout="centered"
)


# --------------------------------
# Application Header
# --------------------------------

st.title("📚 Kids Research Assistant")

st.write(
    "Explore your research documents "
    "and discover useful information."
)


# --------------------------------
# Document Upload
# --------------------------------

st.subheader("Upload Research Documents")

uploaded_file = st.file_uploader(
    "Choose a PDF document",
    type=["pdf"]
)

if st.button(
    "Upload to S3",
    disabled=uploaded_file is None
):

    try:

        # Step 1: Upload document to S3
        with st.spinner("Uploading document to S3..."):

            upload_result = upload_document(uploaded_file)

        st.success("Document uploaded successfully!")

        st.write("S3 location:")
        st.code(upload_result["s3_uri"])


        # Step 2: Start Bedrock ingestion
        with st.spinner("Starting document ingestion..."):

            job_id = start_ingestion()

        st.success("Document ingestion started successfully!")

        st.write("Ingestion Job ID:")
        st.code(job_id)

        st.info(
            "Wait for ingestion to complete before searching "
            "for information in this document."
        )

    except Exception as e:

        st.error(f"Upload or ingestion failed: {e}")


st.divider()


# --------------------------------
# Document Retrieval
# --------------------------------

st.subheader("Research Your Documents")

question = st.text_input(
    "What would you like to research?"
)

if st.button("Find Information"):

    if not question.strip():

        st.warning("Please enter a research question.")

    else:

        try:

            with st.spinner("Searching your research documents..."):

                results = retrieve_documents(question)

            if results:

                st.subheader("Research Findings")

                for i, result in enumerate(results, start=1):

                    st.markdown(f"### Result {i}")

                    st.write(
                        result.get("content", {}).get("text", "")
                    )

                    st.caption(
                        f"Relevance score: "
                        f"{result.get('score', 'N/A')}"
                    )

                    st.caption(
                        f"Source: "
                        f"{result.get('location', 'Unknown')}"
                    )

            else:

                st.info("No relevant documents found.")

        except Exception as e:

            st.error(f"Unable to retrieve documents: {e}")
