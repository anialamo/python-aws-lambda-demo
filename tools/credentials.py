import boto3
import json

AWS_REGION = "eu-west-3"
SECRET_NAME = "python-lab/mysql"

secrets_client = boto3.client(
    "secretsmanager",
    region_name="eu-west-3"
)

def get_db_credentials():
    response = secrets_client.get_secret_value(
        SecretId=SECRET_NAME
    )

    required_fields = [
        "host",
        "username",
        "password",
        "dbname",
        "port"
    ]
    
    credentials = json.loads(response["SecretString"])
    
    for field in required_fields:
        if field not in credentials:
            raise ValueError(f"Missing database credential: {field}")
        
    return credentials
    