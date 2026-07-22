# local-aws-emulator

ローカル AWS エミュレーターの動作確認用のプロジェクトです。

## Floci

【注意点】本内容は バージョン: 1.5.31 時点のものです。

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
    endpoint_url = http://localhost:4566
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
aws s3 ls --recursive --profile floci
# S3 バケット内のオブジェクト一覧表示
aws s3 ls s3://master --recursive --profile floci
aws s3 ls s3://uploads --recursive --profile floci
```

#### Secrets Manager の場合:

```bash
# シークレット一覧表示
aws secretsmanager list-secrets --profile floci
# シークレット値取得
aws secretsmanager get-secret-value --secret-id myapp/db-credentials --profile floci
```

#### Lambda の場合:

```bash
# Lambda 関数一覧表示
aws lambda list-functions --profile floci
# Lambda 関数の実行
aws lambda invoke --function-name hello-lambda response.json --profile floci
```

## Floci UI

### 公式

- [GitHub](https://github.com/floci-io/floci-ui)

### 起動仕様

Floci UI は、`floci` コンテナから `floci/floci-ui`(latest) コンテナをサイドカーとしてオンデマンドで起動されます。

### 起動方法

#### 前提条件

- 「`.env` の設定手順」が設定済みであること
- `floci` のコンテナが起動していること

#### 起動手順

1. ブラウザで http://localhost:4566 にアクセスする
1. 「Open Floci UI →」のボタンをクリックする
![floci-local-page.png](docs/images/floci-local-page.png)
1. Floci UI(Web コンソール)が表示される
![alt text](docs/images/floci-ui-page.png)

### `.env` の設定手順

- プロジェクトルートに `.env` ファイルを作成し、`docker` グループの GID を設定します。

- 設定の理由は、下記の「Docker ソケットへのアクセス権限について」を参照。

#### Colima の場合:

```bash
cd ./floci
echo "DOCKER_SOCK_GID=$(colima ssh -- getent group docker | cut -d: -f3)" > .env
```

#### Docker Desktop / Rancher Desktop の場合:

##### Mac の場合:

```bash
cd ./floci
echo "DOCKER_SOCK_GID=$(docker run --rm -v /var/run/docker.sock:/var/run/docker.sock alpine stat -c '%g' /var/run/docker.sock)" > .env
```

##### Windows の場合:

```bash
# GitBash から実行します
# パス変換を `MSYS_NO_PATHCONV=1` によって無効にします
cd ./floci
echo "DOCKER_SOCK_GID=$(MSYS_NO_PATHCONV=1 docker run --rm -v /var/run/docker.sock:/var/run/docker.sock alpine stat -c '%g' /var/run/docker.sock)" > .env
```

> Windows の場合は PowerShell のバージョンによっては、UTF-16LE の文字コードで書き出されてしまうことがあるため、GitBash からの実行を推奨します。

### Docker ソケットへのアクセス権限について

上記の起動仕様の通り、`floci` コンテナは Docker 操作を行うために `/var/run/docker.sock` へのアクセス権限が必要です。

このソケットは通常 `root:docker` が所有しており、`docker` グループに属するユーザー(またはプロセス)のみアクセスできます。

`docker` グループのGID(グループID)は環境によって異なるため、`compose.yaml` にはハードコードせず、`.env` ファイルで各自の環境の値を指定できるようにしています。

```yaml
group_add:
  - "${DOCKER_SOCK_GID:-65534}"
```

`.env` に `DOCKER_SOCK_GID` を設定していない場合、デフォルトで `65534`(`nogroup`、権限を持たない安全なグループ)が使われます。この場合 `docker compose up` 自体はエラーなく起動しますが、floci から Docker ソケットへのアクセスはできません。

Floci UI を使用する場合は、以下の手順で自分の環境の GID を `.env` に設定してください。
