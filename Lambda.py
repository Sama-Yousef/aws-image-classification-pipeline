import json
import boto3
import base64

s3 = boto3.client('s3')

def lambda_handler(event, context):
    """A function to serialize target data from S3"""
    
    # Get the s3 address from the Step Function event input
    key = event['s3_key']
    bucket = event['s3_bucket']
    
    # Download the data from s3 to /tmp/image.png
    s3.download_file(bucket, key, "/tmp/image.png")
    
    # Read the image file and encode it in base64
    with open("/tmp/image.png", "rb") as f:
        image_data = base64.b64encode(f.read()).decode('utf-8')

    # Pass the data back to the Step Function
    print("Event:", event.keys())
    return {
        'statusCode': 200,
        'body': {
            "image_data": image_data,
            "s3_bucket": bucket,
            "s3_key": key,
            "inferences": []
        }
    }





import json
import boto3
import base64

ENDPOINT = "image-classifier-endpoint"  
runtime = boto3.client("sagemaker-runtime")

def lambda_handler(event, context):
    body = event.get("body", event) 

    if isinstance(body, str):
        try:
            body = json.loads(body)
        except json.JSONDecodeError:
            raise Exception("Invalid JSON in body")

    if not body or "image_data" not in body:
        raise Exception("Missing 'image_data' in event body")

    # Decode base64 image
    image = base64.b64decode(body["image_data"])

    # Invoke SageMaker endpoint
    response = runtime.invoke_endpoint(
        EndpointName=ENDPOINT,
        ContentType="image/png",
        Body=image
    )

    # Get model response
    result = response["Body"].read().decode("utf-8")

    # Parse inference result
    try:
        inferences = json.loads(result) 
    except Exception:
        inferences = [float(result)]

    return {
        "inferences": inferences,
        "image_data": body["image_data"]
    }





import json

THRESHOLD = 0.93  # Adjust as needed

def lambda_handler(event, context):
    # Ensure inferences key exists
    if "inferences" not in event:
        raise Exception("No inferences found in event")

    inferences = event["inferences"]

    # Check if any value meets the threshold
    meets_threshold = any(float(x) >= THRESHOLD for x in inferences)

    if not meets_threshold:
        raise Exception("Confidence below threshold")

    # Return the event for the next step
    return event
