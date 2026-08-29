import json
import os


def handler(event, context, dynamodb_client=None):
    table_name = os.getenv("TABLE_NAME", "lambda-test-table")

    try:
        item_id = event["id"]
        value = event["value"]
    except (KeyError, TypeError):
        return {
            "statusCode": 400,
            "body": json.dumps({"message": "event must include id and value"}),
        }

    if dynamodb_client is None:
        try:
            import boto3
        except ImportError:
            return {
                "statusCode": 500,
                "body": json.dumps({"message": "boto3 is required when no client is provided"}),
            }
        dynamodb_client = boto3.client("dynamodb")

    dynamodb_client.put_item(
        TableName=table_name,
        Item={"id": {"S": str(item_id)}, "value": {"S": str(value)}},
    )

    return {
        "statusCode": 200,
        "body": json.dumps({"message": "item saved", "id": str(item_id)}),
    }
