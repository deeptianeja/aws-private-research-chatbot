# AWS RAG Document Assistant

A hands-on Generative AI project demonstrating document retrieval using Retrieval-Augmented Generation (RAG), Amazon Bedrock Knowledge Bases, Amazon S3, and Python.

## Project Description

This project demonstrates how to build a document retrieval application using AWS managed services.

Users can ask questions about documents stored in Amazon S3. The application uses Amazon Bedrock Knowledge Bases to perform semantic retrieval and return relevant document passages.

The initial implementation uses an Urban Heat Islands research document as its knowledge source.

## Architecture

```text
             User
               |
               v
        Python Application
               |
               v
         User Question
               |
               v
    Amazon Bedrock Knowledge Base
               |
               v
       Semantic Retrieval
               |
               v
        Vector Search
               |
               v
      Relevant Document Chunks
               |
               v
       Results to the User
```

## AWS Services and Technologies

| Technology | Purpose |
|---|---|
| Amazon S3 | Stores source documents |
| Amazon Bedrock Knowledge Bases | Document ingestion and retrieval |
| Amazon Bedrock Agent Runtime | Retrieves relevant document passages |
| Python | Application development |
| Boto3 | AWS SDK for Python |

**Vector storage:** Amazon Bedrock managed vector storage.

## How It Works

1. Upload a text document to an Amazon S3 bucket.
2. Configure the S3 bucket as a data source in Amazon Bedrock Knowledge Bases.
3. Synchronize the data source to ingest the document.
4. Bedrock processes the document, splits it into chunks, and generates embeddings.
5. The embeddings are stored in the managed vector storage.
6. The Python application accepts questions from the user.
7. Boto3 calls the Bedrock Knowledge Base Retrieve API.
8. The Knowledge Base performs semantic search and returns relevant document chunks.
9. The application displays the retrieved results.
10. Users can continue asking questions through an interactive Python loop.

## Example Questions

Using the Urban Heat Islands research document:

- What is an urban heat island?
- What causes urban heat islands?
- How do buildings and roads contribute to urban heat islands?

## Project Structure

```text
aws-rag-document-assistant/
│
├── main.py
├── README.md
├── requirements.txt
└── .gitignore
```

## Prerequisites

- Python 3.x
- AWS account
- AWS CLI
- Boto3
- Amazon Bedrock model access and Knowledge Base configuration
- Appropriate IAM permissions

## Run Locally

### 1. Clone the repository

```bash
git clone https://github.com/deeptianeja/aws-rag-document-assistant.git

cd aws-rag-document-assistant
```

### 2. Create a virtual environment

```bash
python -m venv .venv
```

Activate on Windows:

```bash
.venv\Scripts\activate
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

### 4. Configure AWS credentials

```bash
aws configure
```

Verify your AWS identity:

```bash
aws sts get-caller-identity
```

### 5. Configure your Knowledge Base

Update the Knowledge Base ID and AWS Region in the application with your own AWS configuration.

### 6. Run the application

```bash
python main.py
```

Enter questions when prompted. Type `exit` to close the application.

## Key Learning Outcomes

- Understanding RAG architecture.
- Document ingestion and synchronization.
- Document chunking and embedding generation.
- Semantic search and vector retrieval.
- Amazon Bedrock Knowledge Bases.
- AWS IAM permissions.
- Python integration with AWS using Boto3.
- Interactive command-line applications.

## Future Enhancements

- Integrate an LLM to generate answers from retrieved document passages.
- Include source citations in generated answers.
- Support multiple documents.
- Add a Streamlit user interface.
- Implement conversation history.
- Explore metadata filtering and retrieval configurations.

## Project Status

**Version 1 – Document Retrieval**

The current version retrieves relevant document passages using Amazon Bedrock Knowledge Bases. LLM-based answer generation is planned as a future enhancement.

## Author

Deepti Aneja

GitHub: https://github.com/deeptianeja