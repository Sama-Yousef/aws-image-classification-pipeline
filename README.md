# 🌩️ Serverless Image Classification Pipeline on AWS

This project demonstrates a **fully serverless machine learning pipeline** built on **AWS** for automated image classification.  
It leverages **SageMaker**, **Lambda**, and **Step Functions** to process, classify, and filter predictions without managing any servers.

---

## 🚀 Overview

The goal of this project is to design an **end-to-end image classification workflow** that runs entirely on AWS cloud infrastructure.  
The pipeline automatically:
1. Accepts an uploaded image (Base64 encoded).
2. Uses a deployed **SageMaker image classification model** for inference.
3. Filters predictions below a confidence threshold.
4. Returns the result in a structured JSON format.

All components are **event-driven**, **scalable**, and **cost-efficient**, following modern MLOps and serverless architecture principles.

---

## 🧠 Architecture

**Key AWS Components Used:**
- **AWS Lambda:**  
  - Handles image decoding, SageMaker inference, and filtering logic.  
  - Written in Python and uses `boto3` for endpoint communication.
- **AWS SageMaker:**  
  - Hosts the trained image classification model.  
  - Returns inference probabilities for input images.
- **AWS Step Functions:**  
  - Orchestrates the workflow between Lambda functions.  
  - Manages success and failure states for each step.
- **AWS CloudWatch:**  
  - Used for logging, debugging, and performance monitoring.

### 🔁 Workflow Diagram


---

## 🧩 Project Files

| File | Description |
|------|--------------|
| `lambda_function_classify.py` | Lambda function that calls the SageMaker endpoint and returns predictions. |
| `lambda_function_filter.py` | Lambda function that filters predictions below the threshold. |
| `state_machine_definition.json` | AWS Step Functions workflow definition (JSON). |
| `model_endpoint/` | Configuration details for the deployed SageMaker model. |
| `sample_input.json` | Example input event for testing the pipeline locally. |

---

## ⚙️ Setup Instructions

### 1️⃣ Prerequisites
- An active **AWS account**
- IAM role with permissions for:
  - SageMaker
  - Lambda
  - Step Functions
  - CloudWatch
- Python 3.8+ and `boto3` installed locally

### 2️⃣ Deploy SageMaker Model
1. Train or use a pre-trained image classification model.  
2. Deploy it as a **SageMaker endpoint** (e.g., `image-classifier-endpoint`).

### 3️⃣ Create Lambda Functions
- Deploy the two Lambda scripts (`classifyImage` and `filterLowConfidence`).
- Ensure the **SageMaker endpoint name** is correctly set in each script.

### 4️⃣ Build Step Function Workflow
- Use the provided `state_machine_definition.json`.
- Connect each Lambda function in sequence.

### 5️⃣ Test the Pipeline
You can test by invoking the Step Function with a sample event:
```json
{
  "image_data": "<base64-encoded-image>"
}

```
---
##🧾 Example Output
```json
{
  "inferences": [0.92, 0.05, 0.03],
  "predicted_label": "daisy",
  "status": "Success"
}
```

If the confidence threshold isn’t met:

```json
{
  "error": "Confidence below threshold"
}
```

---

## 📊 Key Features

✅ **Fully Serverless Design**  
🔗 **Modular and Scalable Architecture**  
☁️ **AWS-native MLOps Workflow**  
🧠 **Real-time Model Inference**  
🔒 **Role-based Security via IAM**  
🪶 **Lightweight & Cost-efficient**

---

## 🧰 Tech Stack

| **Category** | **Technologies** |
|---------------|------------------|
| ☁️ Cloud | AWS Lambda, SageMaker, Step Functions, CloudWatch |
| 🐍 Language | Python |
| 📦 Libraries | boto3, json, base64 |
| 🔐 Infrastructure | IAM Roles, JSON State Machine Definitions |

---


## 💡 Future Improvements

- Add a front-end for direct image uploads.  
- Integrate AWS S3 for persistent image storage.  
- Extend model support for multi-class predictions.  
- Add a monitoring dashboard using AWS QuickSight.

---

