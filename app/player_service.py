import re

def calculate_win_rate(wins: int, losses: int) -> float:
    if wins < 0 or losses < 0:
        raise ValueError(
            "Wins and losses cannot be negative"
        )

    total_games = wins + losses

    if total_games == 0:
        return 0.0

    return round((wins / total_games) * 100, 2)


def calculate_rank(win_rate: float) -> str:
    if win_rate >= 90:
        return "Legend"
    elif win_rate >= 75:
        return "Diamond"
    elif win_rate >= 50:
        return "Gold"
    else:
        return "Silver"


def validate_player_id(player_id: str) -> bool:
    if not isinstance(player_id, str):
        return False

    return bool(
        re.fullmatch(r"player-\d{3}", player_id)
    )


def build_player_profile(player: dict) -> dict:
    required_fields = [
        "player_id",
        "player_name",
        "wins",
        "losses"
    ]

    for field in required_fields:
        if field not in player:
            raise ValueError(
                f"Missing required player field: {field}"
            )

    wins = player["wins"]
    losses = player["losses"]

    win_rate = calculate_win_rate(wins, losses)

    return {
        "player_id": player["player_id"],
        "player_name": player["player_name"],
        "wins": wins,
        "losses": losses,
        "win_rate": win_rate,
        "rank": calculate_rank(win_rate),
    }