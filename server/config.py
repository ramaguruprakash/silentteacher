from dotenv import load_dotenv
import os

load_dotenv()


class Config:
    # postgres connection
    POSTGRES_HOST = os.environ.get('POSTGRES_HOST')
    POSTGRES_PORT = os.environ.get('POSTGRES_PORT')
    POSTGRES_USER = os.environ.get('POSTGRES_USER')
    POSTGRES_PASSWORD = os.environ.get('POSTGRES_PASSWORD')
    POSTGRES_DB = os.environ.get('POSTGRES_DB')

    # google client id
    GOOGLE_CLIENT_ID = os.environ.get(
        'GOOGLE_CLIENT_ID') or "replace with right value"


def get_config():
    return Config
