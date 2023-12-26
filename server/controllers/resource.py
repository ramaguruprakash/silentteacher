from dataclasses import dataclass
import logging
from typing import TypeVar

from flask import g, request
from flask_restful import Resource
from google.oauth2 import id_token
from google.auth.transport import requests


from server import models
from server.config import get_config

logger = logging.getLogger(__name__)
config = get_config()

T = TypeVar('T')

@dataclass
class AuthInfo:
    user: models.User


def before_request_decorator(func):

    self = func.__self__

    def wrapper(*args, **kwargs):
        # get flask header GOOGLE_OAUTH_TOKEN
        token = request.headers.get('GOOGLE_OAUTH_TOKEN')

        if not token:
            return {'message': 'Missing Google OAuth token'}, 401

        try:
            # Validate the ID token
            id_info = id_token.verify_oauth2_token(
                token, requests.Request(), config.GOOGLE_CLIENT_ID)

            # Process user information
            email = id_info['email']

            # Get user from database
            db_session = self.get_db_session()
            user = db_session.query(models.User).filter_by(email=email).first()

            if not user:
                # Create new user
                user = models.User(email=email)
                db_session.add(user)
                db_session.commit()

            # Set auth info
            self._auth_info = AuthInfo(user=user)
        except ValueError as e:
            # Token verification failed
            logger.error(f"Token verification failed: {e}")
            return {'message': 'Invalid Google OAuth token'}, 401
            pass

        return func(*args, **kwargs)
    return wrapper


class SilentTeacherResource(Resource):

    # method_decorators = [before_request_decorator]

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self._auth_info = None

    def get_db_session(self):
        return g.db_session

    def get_auth_info(self) -> AuthInfo:
        assert self._auth_info, 'Auth info is not set'
        return self._auth_info

    def get_json_response(self, data: T):
        data_dict = data.__dict__
        return data_dict
