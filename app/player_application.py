
from app.player_repository import get_player
from app.player_service import build_player_profile


def get_player_profile(player_id: str) -> dict | None:
    # Ambil data dari repository
    player = get_player(player_id)

    # Jika player tidak ditemukan
    if player is None:
        return None

    # Proses data menggunakan business logic
    return build_player_profile(player)
