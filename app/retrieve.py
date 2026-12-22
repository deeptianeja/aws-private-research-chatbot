
import os
import boto3

KB_ID = os.environ["KNOWLEDGE_BASE_ID"]
REGION = os.getenv("AWS_REGION", "us-east-1")

client = boto3.client(
    "bedrock-agent-runtime",
    region_name=REGION
)


def retrieve_documents(question):

    response = client.retrieve(
        knowledgeBaseId=KB_ID,
        retrievalQuery={
            "text": question
        },
        retrievalConfiguration={
            "managedSearchConfiguration": {
                "numberOfResults": 3
            }
        }
    )

    results = response.get("retrievalResults", [])

    return results
