import json
import boto3
from urllib.parse import unquote_plus

# Initialize AWS clients
s3 = boto3.client('s3')
rekognition = boto3.client('rekognition')
sns = boto3.client('sns')

def lambda_handler(event, context):
    """
    Main Lambda handler for image analysis.
    Triggered when a new image is uploaded to S3.
    """
    # Get image details from S3 event
    bucket = event['Records'][0]['s3']['bucket']['name']
    key = unquote_plus(event['Records'][0]['s3']['object']['key'])
    
    print(f"Processing uploaded image: {bucket}/{key}")
    
    # Analyze image using Rekognition
    response = rekognition.detect_labels(
        Image={'S3Object': {'Bucket': bucket, 'Name': key}},
        MaxLabels=10,
        MinConfidence=70
    )
    
    # Extract labels
    labels = [label['Name'] for label in response['Labels']]
    
    # Prepare result
    result = {
        'image': key,
        'detected_labels': labels,
        'status': 'success',
        'message': 'Image analysis completed successfully by AWS Rekognition'
    }
    
    # Log to CloudWatch
    print("=== Analysis Result ===")
    print(json.dumps(result, indent=2))
    
    # Send notification via SNS
    sns.publish(
        TopicArn='arn:aws:sns:YOUR-REGION:YOUR-ACCOUNT-ID:ImageAnalysisNotifications',  # UPDATE THIS
        Message=json.dumps(result, indent=2),
        Subject='✅ Image Analysis Complete - AWS Rekognition'
    )
    
    return {
        'statusCode': 200,
        'body': json.dumps(result)
    }