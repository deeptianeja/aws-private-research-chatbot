
import os
import boto3

KB_ID = os.environ["KNOWLEDGE_BASE_ID"]
region = os.getenv("AWS_REGION", "us-east-1")

client = boto3.client(
    "bedrock-agent-runtime",
    region_name="us-east-1"
)

def retrieve_documents(question):

    response = client.retrieve(
        knowledgeBaseId=KB_ID,
        retrievalQuery={"text": question},
        retrievalConfiguration={
            "managedSearchConfiguration": {
                "numberOfResults": 3
            }
        }
    )

    results = response["retrievalResults"]
    

    if not results:
        print("No relevant documents found.")
        return

    for i, result in enumerate(results, start=1):
        print(f"\n--- Result {i} ---")
        print(result["content"].get("text"))
        print("Score:", result.get("score"))
        print("Source:", result.get("location"))
    
    return results

    

if __name__ == "__main__":

    print("=== Kids Research Assistant ===")

    while True:
        question = input("\nEnter your research question (or type exit): ")

        if question.lower() == "exit":
            break

        retrieve_documents(question)
