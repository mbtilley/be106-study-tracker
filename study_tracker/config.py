import os


class BaseConfig:
    SQLALCHEMY_TRACK_MODIFICATIONS = False

    @staticmethod
    def secret_key():
        secret = os.getenv("SECRET_KEY")
        if not secret:
            raise RuntimeError("SECRET_KEY must be set")
        return secret


class DevelopmentConfig(BaseConfig):
    DEBUG = True

    @staticmethod
    def database_uri():
        return os.getenv("DATABASE_URL", "sqlite:///dev.db")


class TestingConfig(BaseConfig):
    TESTING = True

    @staticmethod
    def database_uri():
        return os.getenv("TEST_DATABASE_URL", "sqlite:///test.db")


class ProductionConfig(BaseConfig):
    DEBUG = False

    @staticmethod
    def database_uri():
        return os.environ["PRODUCTION_DATABASE_URL"]


CONFIGS = {
    "development": DevelopmentConfig,
    "testing": TestingConfig,
    "production": ProductionConfig,
}
