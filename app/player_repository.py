
import boto3


def get_player(
    player_id: str,
    table_name: str = "dvac03-player-profile-test"
) -> dict | None:
    dynamodb = boto3.resource(
        "dynamodb",
        region_name="us-east-1"
    )

    table = dynamodb.Table(table_name)

    response = table.get_item(
        Key={"player_id": player_id}
    )

    return response.get("Item")
