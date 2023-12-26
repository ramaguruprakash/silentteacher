from dataclasses import dataclass
import logging
from typing import TypeVar
import requests

from flask import g, request
from flask_restful import Resource


from server import models
from server.config import get_config

logger = logging.getLogger(__name__)
config = get_config()

T = TypeVar('T')


@dataclass
class AuthInfo:
    user: models.User


def verify_google_token(access_token, client_id):
    validation_url = 'https://www.googleapis.com/oauth2/v1/tokeninfo'
    params = {'access_token': access_token}
    response = requests.get(validation_url, params=params)

    if response.status_code == 200:
        token_info = response.json()
        print(token_info)
        # Verify if the token was issued for our client ID
        if token_info.get('audience') == client_id:
            return token_info
        else:
            return None
    else:
        return None


def before_request_decorator(func):

    self = func.__self__

    def wrapper(*args, **kwargs):
        # get flask header GOOGLE_OAUTH_TOKEN
        # token = request.headers.get('GOOGLE-OAUTH-TOKEN')

        # if not token:
        #     return {'message': 'Missing Google OAuth token'}, 401

        try:
            # Validate the ID token
            # token_info = verify_google_token(
            #     token, config.GOOGLE_CLIENT_ID)

            # if not token_info:
            #     return {'message': 'User not identified'}, 401
            # # Process user information
            # email = token_info['email']

            email = "test"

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

    method_decorators = [before_request_decorator]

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
        return data_dict, 200
