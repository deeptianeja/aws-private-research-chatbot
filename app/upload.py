
import os
import boto3
import uuid
from pathlib import Path

REGION = os.getenv("AWS_REGION", "us-east-1")
BUCKET_NAME = os.environ["S3_BUCKET_NAME"]

s3_client = boto3.client(
    "s3",
    region_name=REGION
)


def upload_document(uploaded_file):

    if not uploaded_file:
        raise ValueError("Please select a document.")

    # Validate file extension
    filename = Path(uploaded_file.name).name

    if Path(filename).suffix.lower() != ".pdf":
        raise ValueError("Only PDF files are allowed.")

    # Validate PDF file signature
    file_content = uploaded_file.getvalue()

    if not file_content.startswith(b"%PDF-"):
        raise ValueError("Invalid PDF file.")

    # Generate unique S3 object key
    unique_filename = f"{uuid.uuid4().hex}_{filename}"
    s3_key = f"testuploads/{unique_filename}"

    # Upload to S3
    s3_client.put_object(
        Bucket=BUCKET_NAME,
        Key=s3_key,
        Body=file_content,
        ContentType="application/pdf"
    )

    return {
        "bucket": BUCKET_NAME,
        "key": s3_key,
        "s3_uri": f"s3://{BUCKET_NAME}/{s3_key}"
    }
