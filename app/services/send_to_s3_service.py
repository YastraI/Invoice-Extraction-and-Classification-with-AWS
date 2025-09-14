import boto3
import os
from dotenv import load_dotenv
from botocore.exceptions import NoCredentialsError, PartialCredentialsError

# Carrega o .env corretamente
load_dotenv()

# Lê as variáveis do ambiente
BUCKET_NAME = os.getenv("")
AWS_ACCESS_KEY_ID = os.getenv("")
AWS_SECRET_ACCESS_KEY = os.getenv("")
AWS_SESSION_TOKEN = os.getenv("")
REGION_NAME = os.getenv("")

# Inicializa o cliente S3 com as credenciais
s3_client = boto3.client(
    "s3",
    region_name=REGION_NAME,
    aws_access_key_id=AWS_ACCESS_KEY_ID,
    aws_secret_access_key=AWS_SECRET_ACCESS_KEY,
    aws_session_token=AWS_SESSION_TOKEN
)

def save_to_s3(file_data: dict, pasta_destino: str):
    try:
        filename = file_data["filename"]
        content = file_data["content"]
        key = f"{pasta_destino}/{filename}"

        s3_client.put_object(Bucket=BUCKET_NAME, Key=key, Body=content)

        s3_url = f"https://{BUCKET_NAME}.s3.{REGION_NAME}.amazonaws.com/{key}"
        return s3_url

    except (NoCredentialsError, PartialCredentialsError):
        raise Exception("Credenciais inválidas para o S3.")
    except Exception as e:
        raise Exception(f"Erro ao salvar no S3: {str(e)}")
