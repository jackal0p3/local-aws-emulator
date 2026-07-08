# local-aws-emulator

ローカル AWS エミュレーターの動作確認用のプロジェクト

## floci

- 使い方は公式ページの [Docs](ttps://floci.io/floci/) か [GitHub](https://github.com/floci-io/floci) の README が参考になる。

- [Docker Hub](https://hub.docker.com/r/floci/floci) から使用可能な Docker Image を選ぶ際、各 Image の用途については [Docker Images](https://floci.io/floci/configuration/docker-images/) が参考になる。

### 起動方法

```sh
cd ./floci
docker compose up
```

### AWS CLI でのアクセス例

#### 前提

floci 用の AWS CLI Profile が定義されていること。

- ~/.aws/config

    ```
    [profile floci]
    region = ap-northeast-1
    ```

- ~/.aws/credentials

    ```
    [floci]
    aws_access_key_id = dummy
    aws_secret_access_key = dummy
    ```

### CLI 実行例

```sh
# S3 バケット一覧表示
aws s3 ls --recursive --profile floci --endpoint-url http://localhost:4566
# S3 バケット内のオブジェクト一覧表示
aws s3 ls s3://master --recursive --profile floci --endpoint-url http://localhost:4566
aws s3 ls s3://uploads --recursive --profile floci --endpoint-url http://localhost:4566
```
