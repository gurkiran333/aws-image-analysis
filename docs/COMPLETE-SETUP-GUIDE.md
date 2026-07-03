# Complete Step-by-Step Setup Guide

## Prerequisites
- Active AWS Account
- AWS CLI (optional but recommended)
- Basic knowledge of AWS Console

## Step 1: Create S3 Bucket
1. Open S3 Console → Create bucket
2. Name: `your-image-analysis-bucket` (must be globally unique)
3. Choose region
4. Create bucket

## Step 2: Create SNS Topic
1. Open SNS Console → Topics → Create topic
2. Name: `ImageAnalysisNotifications`
3. Create topic
4. Subscribe your email → Confirm subscription

## Step 3: Create IAM Role
1. IAM → Roles → Create role
2. Select "Lambda" as trusted entity
3. Attach `AWSLambdaBasicExecutionRole`
4. Add inline policy using `policies/lambda-role-policy.json`

## Step 4: Create Lambda Function
1. Lambda Console → Create function
2. Name: `ImageAnalysisFunction`
3. Runtime: Python 3.12
4. Use existing IAM role from Step 3
5. Paste code from `lambda/lambda_function.py`
6. Set Timeout = 30 seconds

## Step 5: Configure S3 Trigger
1. Go back to S3 bucket
2. Properties → Event notifications → Create
3. Event type: All object create events
4. Destination: Select your Lambda function

## Step 6: Test
1. Upload an image to S3 bucket
2. Check your email for SNS notification
3. Check CloudWatch Logs for detailed output

## Troubleshooting
- Permission denied → Check IAM role
- No trigger → Verify S3 event configuration
- SNS not received → Check subscription status