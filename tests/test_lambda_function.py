import json
import os
import unittest
from unittest.mock import Mock

from lambda_function import handler


class TestLambdaHandler(unittest.TestCase):
    def setUp(self):
        self.prev_table_name = os.environ.get("TABLE_NAME")
        os.environ["TABLE_NAME"] = "test-table"

    def tearDown(self):
        if self.prev_table_name is None:
            os.environ.pop("TABLE_NAME", None)
        else:
            os.environ["TABLE_NAME"] = self.prev_table_name

    def test_puts_item_in_dynamodb(self):
        mock_client = Mock()

        response = handler({"id": "123", "value": "hello"}, None, dynamodb_client=mock_client)

        self.assertEqual(response["statusCode"], 200)
        self.assertEqual(json.loads(response["body"])["id"], "123")
        mock_client.put_item.assert_called_once_with(
            TableName="test-table",
            Item={"id": {"S": "123"}, "value": {"S": "hello"}},
        )

    def test_returns_400_for_invalid_event(self):
        mock_client = Mock()

        response = handler({"id": "123"}, None, dynamodb_client=mock_client)

        self.assertEqual(response["statusCode"], 400)
        self.assertIn("event must include id and value", response["body"])
        mock_client.put_item.assert_not_called()


if __name__ == "__main__":
    unittest.main()
