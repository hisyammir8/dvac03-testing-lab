
import os


ENVIRONMENT = os.getenv("APP_ENV", "development")

AWS_REGION = os.getenv(
    "AWS_REGION",
    "us-east-1"
)


TABLE_NAMES = {
    "development": "dvac03-player-profile-dev",
    "testing": "dvac03-player-profile-test",
    "production": "dvac03-player-profile-prod"
}


PLAYER_TABLE = TABLE_NAMES.get(
    ENVIRONMENT,
    TABLE_NAMES["development"]
)
