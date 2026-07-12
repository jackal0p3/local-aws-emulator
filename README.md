# local-aws-emulator

ローカル AWS エミュレーターの動作確認用のプロジェクトです。

## Floci

### 公式

- [HP](https://floci.io/aws/) (ドキュメントもあり)
- [GitHub](https://github.com/floci-io/floci)
- [Docker Hub](https://hub.docker.com/r/floci/floci) 
  - [Docker Images](https://floci.io/floci/configuration/docker-images/) (各イメージの用途)

### 起動方法

```bash
cd ./floci
docker compose up
```

### AWS CLI 実行例

#### 前提条件

- floci 用の AWS CLI Profile が定義されていること

##### 設定例

- ~/.aws/config

    ```ini
    [profile floci]
    region = ap-northeast-1
    ```

- ~/.aws/credentials

    ```ini
    [floci]
    aws_access_key_id = dummy
    aws_secret_access_key = dummy
    ```

#### S3 の場合:

```bash
# S3 バケット一覧表示
aws s3 ls --recursive --profile floci --endpoint-url http://localhost:4566
# S3 バケット内のオブジェクト一覧表示
aws s3 ls s3://master --recursive --profile floci --endpoint-url http://localhost:4566
aws s3 ls s3://uploads --recursive --profile floci --endpoint-url http://localhost:4566
```
