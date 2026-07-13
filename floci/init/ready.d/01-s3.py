#!/usr/bin/env python3
import boto3

# S3 バケット作成
s3 = boto3.client("s3", region_name='ap-northeast-1')
s3.create_bucket(Bucket="master")
s3.create_bucket(Bucket="uploads")

# S3 オブジェクト登録
s3.upload_file("./data/master/product.json", "master", "product.json")
s3.upload_file("./data/master/shop.json", "master", "shop.json")
s3.upload_file("./data/uploads/sample1.jpg", "uploads", "2026/07/07/sample1.jpg")
s3.upload_file("./data/uploads/sample2.jpg", "uploads", "2026/07/07/sample2.jpg")
