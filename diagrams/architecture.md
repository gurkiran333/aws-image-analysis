# Architecture Diagrams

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

## High-Level Workflow
User → S3 Upload → Lambda Trigger → Rekognition Analysis → CloudWatch + SNS → User Notification