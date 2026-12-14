
import boto3
import pytest
from moto import mock_aws


TABLE_NAME = "dvac03-player-profile-test"
REGION = "us-east-1"


@pytest.fixture
def player_table():
    with mock_aws():
        dynamodb = boto3.resource(
            "dynamodb",
            region_name=REGION
        )

        table = dynamodb.create_table(
            TableName=TABLE_NAME,
            KeySchema=[
                {
                    "AttributeName": "player_id",
                    "KeyType": "HASH"
                }
            ],
            AttributeDefinitions=[
                {
                    "AttributeName": "player_id",
                    "AttributeType": "S"
                }
            ],
            BillingMode="PAY_PER_REQUEST"
        )

        yield table

@pytest.fixture
def sample_players():
    return [
        {
            "player_id": "player-001",
            "player_name": "Syam",
            "wins": 75,
            "losses": 25,
            "expected_rank": "Diamond"
        },
        {
            "player_id": "player-002",
            "player_name": "Alex",
            "wins": 90,
            "losses": 10,
            "expected_rank": "Legend"
        },
        {
            "player_id": "player-003",
            "player_name": "Steve",
            "wins": 50,
            "losses": 50,
            "expected_rank": "Gold"
        },
        {
            "player_id": "player-004",
            "player_name": "Player 004",
            "wins": 0,
            "losses": 100,
            "expected_rank": "Silver"
        }
    ]
