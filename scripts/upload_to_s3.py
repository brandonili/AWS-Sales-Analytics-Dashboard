"""
Upload project output files to Amazon S3.

Before running:
1. Create an S3 bucket in your AWS account.
2. Configure AWS credentials locally using AWS CLI:
       aws configure
3. Replace BUCKET_NAME below with your bucket name.

Run:
    python scripts/upload_to_s3.py
"""

from pathlib import Path
import boto3

BASE_DIR = Path(__file__).resolve().parents[1]
OUTPUT_DIR = BASE_DIR / "output"

BUCKET_NAME = "replace-with-your-s3-bucket-name"

FILES_TO_UPLOAD = [
    OUTPUT_DIR / "cleaned_sales_quotes.csv",
    OUTPUT_DIR / "sales_kpi_summary.csv",
]

def upload_file_to_s3(file_path: Path, bucket_name: str, object_name: str):
    s3_client = boto3.client("s3")
    s3_client.upload_file(str(file_path), bucket_name, object_name)
    print(f"Uploaded {file_path.name} to s3://{bucket_name}/{object_name}")

def main():
    if BUCKET_NAME == "replace-with-your-s3-bucket-name":
        raise ValueError("Please update BUCKET_NAME with your actual S3 bucket name.")

    for file_path in FILES_TO_UPLOAD:
        if not file_path.exists():
            raise FileNotFoundError(f"Missing file: {file_path}. Run transform_sales_data.py first.")

        upload_file_to_s3(
            file_path=file_path,
            bucket_name=BUCKET_NAME,
            object_name=f"sales-analytics/{file_path.name}",
        )

if __name__ == "__main__":
    main()
