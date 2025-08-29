import boto3
import os

s3_client = boto3.client('s3')
sns_client = boto3.client('sns')

SNS_TOPIC_ARN = "arn:aws:sns:us-west-2:084262210045:CuentaNumeros"

def lambda_handler(event, context):
    # Obtener bucket y archivo desde el evento de S3
    bucket = event['Records'][0]['s3']['bucket']['name']
    file_key = event['Records'][0]['s3']['object']['key']

    # Descargar archivo desde S3
    download_path = f"/tmp/{os.path.basename(file_key)}"
    s3_client.download_file(bucket, file_key, download_path)

    # Contar palabras
    with open(download_path, 'r') as file:
        text = file.read()
        word_count = len(text.split())

    # Crear mensaje
    subject = "Word Count Result"
    message = f"The word count in the {file_key} file is {word_count}."

    # Publicar mensaje en SNS
    sns_client.publish(
        TopicArn=SNS_TOPIC_ARN,
        Subject=subject,
        Message=message
    )

    return {
        'statusCode': 200,
        'body': message
    }
