#!/usr/bin/env python3
import boto3
from zipfile import ZipFile

# Lamdba クライアント作成
lambda_client = boto3.client("lambda", region_name='ap-northeast-1')

zip_path = "/tmp/function.zip"

# ZIP 化
with ZipFile(zip_path, "w") as z:
    z.write("./lambda/sample_function.py", arcname="sample_function.py")

with open(zip_path, "rb") as f:
    lambda_client.create_function(
        FunctionName="hello-lambda",
        Runtime="python3.9",    # Floci コンテナでは Python 3.9.25 を使用
        Role="arn:aws:iam::000000000000:role/lambda-role",    # ダミー
        Handler="sample_function.lambda_handler",
        Code={
            "ZipFile": f.read()
        },
    )
