import logging

from flask import g, request

from server import models
from server.controllers.resource import SilentTeacherResource

logger = logging.getLogger(__name__)


class HelloWorld(SilentTeacherResource):
    def get(self, name: str):
        """
        Returns a simple greeting.

        ---
        responses:
          200:
            description: A successful response with a greeting message.
        """
        print(request.headers.get('GOOGLE-OAUTH-TOKEN'));
        print("request.headers");
        session = self.get_db_session()
        all_users = session.query(models.User).all()
        logger.info("all_users")
        logger.info([user.__dict__ for user in all_users])
        return {'message': f'Hello {name}'}
