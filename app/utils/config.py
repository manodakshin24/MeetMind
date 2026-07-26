import os
from dotenv import load_dotenv

class Settings:
    def __init__(self):
        load_dotenv()
        self.aws_region = os.getenv("AWS_REGION", "us-east-1")
        self.s3_bucket = os.getenv("S3_BUCKET")
        self.dynamodb_table = os.getenv("DYNAMODB_TABLE")

def load_settings():
    return Settings()
