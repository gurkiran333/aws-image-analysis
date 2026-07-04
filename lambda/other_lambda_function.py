import boto3
from urllib.parse import unquote_plus
import json

# Initialize AWS clients
s3_client = boto3.client('s3', region_name='ap-south-1')
rekognition_client = boto3.client('rekognition', region_name='ap-south-1')
sns_client = boto3.client('sns', region_name='ap-south-1')

# Replace with your SNS Topic ARN
SNS_TOPIC_ARN = "arn:aws:sns:ap-south-1:651200558809:mysns"

def lambda_handler(event, context):
    try:
        print("Received Event:")
        print(json.dumps(event))

        # Get bucket name and object key
        bucket = event['Records'][0]['s3']['bucket']['name']
        key = unquote_plus(event['Records'][0]['s3']['object']['key'])

        print(f"Bucket: {bucket}")
        print(f"Object Key: {key}")

        # Read image from S3
        response = s3_client.get_object(
            Bucket=bucket,
            Key=key
        )

        image_bytes = response['Body'].read()

        # Detect labels using Rekognition
        rekognition_response = rekognition_client.detect_labels(
            Image={
                'Bytes': image_bytes
            },
            MaxLabels=10,
            MinConfidence=80
        )

        # Extract detected labels
        labels = [label['Name'] for label in rekognition_response['Labels']]

        print("Detected Labels:")
        for label in labels:
            print(label)

        # Create SNS message
        message = f"""
Image Recognition Completed Successfully

Bucket Name : {bucket}
Image Name  : {key}

Detected Labels:
{chr(10).join(labels)}
"""

        # Publish message to SNS
        sns_client.publish(
            TopicArn=SNS_TOPIC_ARN,
            Subject="AWS Rekognition Detection Result",
            Message=message
        )

        print("SNS Notification Sent Successfully.")

        return {
            'statusCode': 200,
            'body': {
                'message': 'Object detection completed successfully.',
                'bucket': bucket,
                'image': key,
                'labels': labels
            }
        }

    except Exception as e:
        print("Error:", str(e))

        return {
            'statusCode': 500,
            'body': {
                'message': 'Object detection failed.',
                'error': str(e)
            }
        }