import json

def lambda_handler(event, context):
    """
    AWS Lambda のエントリーポイント。

    Parameters
    ----------
    event : dict
        Lambda に渡されるイベントデータ。
    context : LambdaContext
        実行環境の情報（リクエスト ID や残り実行時間など）。

    Returns
    -------
    dict
        API Gateway 形式のレスポンス。
    """

    # Lambda の実行結果として返却するレスポンス（サンプル用）
    return {
        "statusCode": 200,
        "body": json.dumps({
            "message": "Hello lambda function from Floci!"
        })
    }
