import boto3
import os
from dotenv import load_dotenv

load_dotenv()

aws_region = os.getenv("AWS_REGION")
bucket_name = os.getenv("S3_BUCKET")

print(f"AWS Region: {aws_region}")
print(f"Bucket Name: {bucket_name}")

s3 = boto3.client(
    's3',
    aws_access_key_id=os.getenv("AWS_ACCESS_KEY_ID"),
    aws_secret_access_key=os.getenv("AWS_SECRET_ACCESS_KEY"),
    region_name=aws_region
)

try:
    # First check if bucket already exists and you own it
    s3.head_bucket(Bucket=bucket_name)
    print(f"✅ Bucket '{bucket_name}' already exists and is accessible.")
except:
    try:
        print("Creating new bucket...")

        if aws_region == "us-east-1":
            s3.create_bucket(Bucket=bucket_name)
        else:
            s3.create_bucket(
                Bucket=bucket_name,
                CreateBucketConfiguration={
                    'LocationConstraint': aws_region
                }
            )

        print(f"✅ Successfully created bucket: {bucket_name}")

    except Exception as e:
        print("❌ Failed to create bucket.")
        print("Reason:", e)
        print("\nMost likely cause: bucket name is already taken globally.")
        print("Try changing S3_BUCKET in .env to a more unique name.")
