
import pytest

from app.player_service import build_player_profile


@pytest.mark.parametrize(
    "player_id, player_name, wins, losses, expected_rank",
    [
        ("player-001", "Syam", 75, 25, "Diamond"),
        ("player-002", "Alex", 90, 10, "Legend"),
        ("player-003", "Steve", 50, 50, "Gold"),
        ("player-004", "Player 004", 0, 100, "Silver"),
    ]
)
def test_build_player_profile_multiple_players(
    player_id,
    player_name,
    wins,
    losses,
    expected_rank
):
    player = {
        "player_id": player_id,
        "player_name": player_name,
        "wins": wins,
        "losses": losses
    }

    result = build_player_profile(player)

    assert result["player_id"] == player_id
    assert result["player_name"] == player_name
    assert result["rank"] == expected_rank
