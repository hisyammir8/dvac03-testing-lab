
import boto3
from moto import mock_aws

from app.player_repository import get_player


TABLE_NAME = "dvac03-player-profile-test"
REGION = "us-east-1"


@mock_aws
def test_get_player_with_moto():
    # Arrange: buat DynamoDB simulasi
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

    # Masukkan data player ke tabel simulasi
    table.put_item(
        Item={
            "player_id": "player-001",
            "player_name": "Syam",
            "wins": 75,
            "losses": 25
        }
    )

    # Act: gunakan fungsi repository yang sudah dibuat
    result = get_player("player-001")

    # Assert: periksa hasil
    assert result is not None
    assert result["player_id"] == "player-001"
    assert result["player_name"] == "Syam"
    assert result["wins"] == 75
    assert result["losses"] == 25


@mock_aws
def test_get_player_not_found_with_moto():
    # Arrange: buat tabel simulasi tanpa memasukkan item
    dynamodb = boto3.resource(
        "dynamodb",
        region_name=REGION
    )

    dynamodb.create_table(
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

    # Act
    result = get_player("player-999")

    # Assert
    assert result is None
