import boto3
import json
import logging

# Logger setup taaki hum CloudWatch mein dekh sakein kya ho raha hai
logger = logging.getLogger()
logger.setLevel(logging.INFO)

# S3 Client (AWS ka Security Guard)
s3 = boto3.client("s3")

def lambda_handler(event, context):
    """
    Ye function tab chalega jab koi S3 bucket banayega.
    """
    try:
        # 1. Event se Bucket ka naam nikalo
        # (EventBridge jab trigger karega toh bucket name yahan hoga)
        bucket_name = event['detail']['requestParameters']['bucketName']
        logger.info(f"New Bucket Detected: {bucket_name}")

        # 2. Turant 'Block Public Access' laga do (Taala laga do)
        response = s3.put_public_access_block(
            Bucket=bucket_name,
            PublicAccessBlockConfiguration={
                'BlockPublicAcls': True,
                'IgnorePublicAcls': True,
                'BlockPublicPolicy': True,
                'RestrictPublicBuckets': True
            }
        )
        
        logger.info(f"SUCCESS: Public access blocked for {bucket_name}")
        return "Secured"

    except Exception as e:
        logger.error(f"ERROR: {str(e)}")
        return "Failed"
