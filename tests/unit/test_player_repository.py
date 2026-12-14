
from unittest.mock import patch, MagicMock
from botocore.exceptions import ClientError

from app.player_repository import get_player


@patch("app.player_repository.boto3.resource")
def test_get_player_success(mock_resource):
    # Arrange: siapkan mock DynamoDB
    mock_dynamodb = MagicMock()
    mock_table = MagicMock()

    mock_resource.return_value = mock_dynamodb
    mock_dynamodb.Table.return_value = mock_table

    expected_player = {
        "player_id": "player-001",
        "player_name": "Syam",
        "wins": 75,
        "losses": 25
    }

    mock_table.get_item.return_value = {
        "Item": expected_player
    }

    # Act: jalankan fungsi yang diuji
    result = get_player("player-001")

    # Assert: periksa hasil dan interaksi
    assert result == expected_player

    mock_resource.assert_called_once_with(
        "dynamodb",
        region_name="us-east-1"
    )

    mock_dynamodb.Table.assert_called_once_with(
        "dvac03-player-profile-test"
    )

    mock_table.get_item.assert_called_once_with(
        Key={"player_id": "player-001"}
    )


@patch("app.player_repository.boto3.resource")
def test_get_player_not_found(mock_resource):
    mock_dynamodb = MagicMock()
    mock_table = MagicMock()

    mock_resource.return_value = mock_dynamodb
    mock_dynamodb.Table.return_value = mock_table

    mock_table.get_item.return_value = {}

    result = get_player("player-999")

    assert result is None

    mock_table.get_item.assert_called_once_with(
        Key={"player_id": "player-999"}
    )


@patch("app.player_repository.boto3.resource")
def test_get_player_dynamodb_error(mock_resource):
    mock_dynamodb = MagicMock()
    mock_table = MagicMock()

    mock_resource.return_value = mock_dynamodb
    mock_dynamodb.Table.return_value = mock_table

    mock_table.get_item.side_effect = ClientError(
        {
            "Error": {
                "Code": "InternalServerError",
                "Message": "Simulated DynamoDB error"
            }
        },
        "GetItem"
    )

    try:
        get_player("player-001")
        assert False, "Expected ClientError was not raised"
    except ClientError as error:
        assert error.response["Error"]["Code"] == "InternalServerError"