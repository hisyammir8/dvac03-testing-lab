import pytest
from unittest.mock import patch

from app.player_application import get_player_profile


@patch("app.player_application.get_player")
def test_get_player_profile_repository_error(mock_get_player):
    mock_get_player.side_effect = RuntimeError(
        "DynamoDB connection failed"
    )

    with pytest.raises(
        RuntimeError,
        match="DynamoDB connection failed"
    ):
        get_player_profile("player-001")


@patch("app.player_application.get_player")
def test_get_player_profile_invalid_player_data(mock_get_player):
    mock_get_player.return_value = {
        "player_id": "player-001",
        "player_name": "Syam",
        "wins": -10,
        "losses": 100
    }

    with pytest.raises(ValueError):
        get_player_profile("player-001")