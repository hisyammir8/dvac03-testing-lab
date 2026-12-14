
import os
import importlib


def test_testing_environment(monkeypatch):
    monkeypatch.setenv("APP_ENV", "testing")
    monkeypatch.setenv("AWS_REGION", "us-east-1")

    import app.config
    importlib.reload(app.config)

    assert app.config.ENVIRONMENT == "testing"
    assert app.config.AWS_REGION == "us-east-1"
    assert app.config.PLAYER_TABLE == "dvac03-player-profile-test"


def test_production_environment(monkeypatch):
    monkeypatch.setenv("APP_ENV", "production")

    import app.config
    importlib.reload(app.config)

    assert app.config.ENVIRONMENT == "production"
    assert app.config.PLAYER_TABLE == "dvac03-player-profile-prod"
