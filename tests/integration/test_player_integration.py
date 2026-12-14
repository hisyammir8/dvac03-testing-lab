
import boto3
import pytest
from moto import mock_aws

from app.player_application import get_player_profile


def test_player_profile_integration_success(player_table):
    # Arrange
    player_table.put_item(
        Item={
            "player_id": "player-001",
            "player_name": "Syam",
            "wins": 75,
            "losses": 25
        }
    )

    # Act
    result = get_player_profile("player-001")

    # Assert
    assert result == {
        "player_id": "player-001",
        "player_name": "Syam",
        "wins": 75,
        "losses": 25,
        "win_rate": 75.0,
        "rank": "Diamond"
    }


def test_player_profile_integration_not_found(player_table):
    # Arrange: tabel tersedia tetapi tidak berisi player

    # Act
    result = get_player_profile("player-999")

    # Assert
    assert result is None
