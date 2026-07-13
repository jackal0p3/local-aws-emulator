#!/usr/bin/env python3
import boto3
import json

# Secrets Manager クライアント作成
secretsmanager = boto3.client("secretsmanager", region_name='ap-northeast-1')

# シークレット登録
secretsmanager.create_secret(
    Name="myapp/db-credentials",
    SecretString=json.dumps({
        "username": "test",
        "password": "localpass",
    }),
)

secretsmanager.create_secret(
    Name="myapp/api-key",
    SecretString=json.dumps({
        "apiKey": "dummy-api-key-12345",
    }),
)
