import pytest

from app.player_service import (
    calculate_win_rate,
    calculate_rank,
    validate_player_id,
    build_player_profile,
)


@pytest.mark.parametrize(
    "wins, losses, expected",
    [
        (75, 25, 75.0),
        (90, 10, 90.0),
        (50, 50, 50.0),
        (0, 100, 0.0),
        (0, 0, 0.0),
    ],
)
def test_calculate_win_rate(wins, losses, expected):
    assert calculate_win_rate(wins, losses) == expected


@pytest.mark.parametrize(
    "win_rate, expected",
    [
        (95, "Legend"),
        (90, "Legend"),
        (75, "Diamond"),
        (60, "Gold"),
        (50, "Gold"),
        (49, "Silver"),
        (0, "Silver"),
    ],
)
def test_calculate_rank(win_rate, expected):
    assert calculate_rank(win_rate) == expected


@pytest.mark.parametrize(
    "player_id, expected",
    [
        ("player-001", True),
        ("player-002", True),
        ("", False),
        ("invalid-001", False),
    ],
)
def test_validate_player_id(player_id, expected):
    assert validate_player_id(player_id) == expected


def test_build_player_profile():
    player = {
        "player_id": "player-001",
        "player_name": "Syam",
        "wins": 75,
        "losses": 25,
    }

    result = build_player_profile(player)

    assert result == {
        "player_id": "player-001",
        "player_name": "Syam",
        "wins": 75,
        "losses": 25,
        "win_rate": 75.0,
        "rank": "Diamond",
    }

@pytest.mark.parametrize(
    "wins, losses",
    [
        (-1, 100),
        (100, -1),
        (-10, -10),
    ]
)
def test_calculate_win_rate_negative_values(
    wins,
    losses
):
    with pytest.raises(ValueError):
        calculate_win_rate(wins, losses)

@pytest.mark.parametrize(
    "player_id",
    [
        "player-",
        "player-abc",
        "player-001-invalid",
        "Player-001",
        " player-001",
        "player-001 ",
    ]
)
def test_validate_player_id_invalid_formats(player_id):
    assert validate_player_id(player_id) is False

def test_build_player_profile_missing_losses():
    player = {
        "player_id": "player-001",
        "player_name": "Syam",
        "wins": 75
    }

    with pytest.raises(
        ValueError,
        match="Missing required player field: losses"
    ):
        build_player_profile(player)


def test_build_player_profile_missing_wins():
    player = {
        "player_id": "player-001",
        "player_name": "Syam",
        "losses": 25
    }

    with pytest.raises(
        ValueError,
        match="Missing required player field: wins"
    ):
        build_player_profile(player)

def test_build_player_profile_missing_player_name():
    player = {
        "player_id": "player-001",
        "wins": 75,
        "losses": 25
    }

    with pytest.raises(
        ValueError,
        match="Missing required player field: player_name"
    ):
        build_player_profile(player)

@pytest.mark.parametrize(
    "player_id",
    [
        None,
        123,
        123.45,
        [],
        {},
        True,
    ]
)
def test_validate_player_id_non_string(player_id):
    assert validate_player_id(player_id) is False