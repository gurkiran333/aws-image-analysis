# AWS Serverless Image Analysis Pipeline

## Overview
This repository demonstrates a complete serverless workflow on AWS:

- User uploads an image to **Amazon S3**
- S3 triggers **AWS Lambda**
- Lambda uses **Amazon Rekognition** to analyze the image
- Results are logged to **Amazon CloudWatch**
- User receives notification through **Amazon SNS**

## Architecture Diagram

```mermaid
graph TD
    subgraph "Client Side"
        A[User / Client]
    end
    subgraph "AWS Cloud"
        B[(S3 Bucket)]
        C[Lambda Function]
        D[Rekognition Service]
        E[CloudWatch Logs]
        F[SNS Topic]
    end

    A -->|1. Upload Image| B
    B -->|2. Trigger| C
    C -->|3. Analyze| D
    C -->|4. Log| E
    C -->|5. Notify| F
    F -->|6. Email/SMS| A