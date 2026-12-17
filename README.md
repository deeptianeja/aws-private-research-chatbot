# AWS Private Research Chatbot

## Project Objective

Build a private document research application
using Amazon Bedrock Knowledge Bases.

The application allows a child to search
approved research documents without using
a generative LLM.

## Architecture

- Amazon S3: Private PDF storage
- Amazon Bedrock Knowledge Bases: Retrieval
- Amazon Titan Text Embeddings V2: Embeddings
- Amazon S3 Vectors: Vector storage
- Python: Backend
- Streamlit: Local application

## Key Features

- Private document search
- Source-based retrieval
- Maximum 5 questions per day
- No generative LLM
- Local application

## AWS Region

us-east-1

## Project Status

Task 0: Initial repository setup
## AWS Configuration

- Region: us-east-1
- Embedding Model: Titan Text Embeddings V2
- Model ID: amazon.titan-embed-text-v2:0
- Retrieval: Bedrock Retrieve API
- Generative LLM: Not used

## Cost Management

- Monthly budget alert: $5
- Budget alerts: 50%, 80%, 100%