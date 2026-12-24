
import os
import boto3
from botocore.exceptions import ClientError

REGION = os.getenv("AWS_REGION", "us-east-1")

KNOWLEDGE_BASE_ID = os.environ["KNOWLEDGE_BASE_ID"]
DATA_SOURCE_ID = os.environ["DATA_SOURCE_ID"]

bedrock_agent = boto3.client(
    "bedrock-agent",
    region_name=REGION
)

def get_ingestion_status(job_id):

    response = bedrock_agent.get_ingestion_job(
        knowledgeBaseId=KNOWLEDGE_BASE_ID,
        dataSourceId=DATA_SOURCE_ID,
        ingestionJobId=job_id
    )

    return response["ingestionJob"]["status"]

def start_ingestion():

    try:
        response = bedrock_agent.start_ingestion_job(
            knowledgeBaseId=KNOWLEDGE_BASE_ID,
            dataSourceId=DATA_SOURCE_ID
        )

        ingestion_job = response["ingestionJob"]

        print("Ingestion started successfully!")
        print("Job ID:", ingestion_job["ingestionJobId"])
        print("Status:", ingestion_job["status"])

        return ingestion_job["ingestionJobId"]

    except ClientError as e:
        print("Ingestion failed:", e)
        raise
