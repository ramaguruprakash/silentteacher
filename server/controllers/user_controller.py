import logging

from server import models, spec
from server.controllers.resource import SilentTeacherResource

logger = logging.getLogger(__name__)


class User(SilentTeacherResource):
    def get(self):
        """
        Returns the user object of the user with the give email.

        ---
        responses:
          200:
            description: A successful response with the user object.
        """
        # TODO: return auth_info.user instead of user from database
        session = self.get_db_session()
        auth_info = self.get_auth_info()
        user = session.query(models.User).filter_by(
            email=auth_info.user.email).first()

        if not user:
            return {'message': 'User not found'}, 404

        res = spec.UserRoute.UserResponse(
            user_id=user.user_id,
            email=user.email,
            user_json=user.user_json,
        )

        return self.get_json_response(res), 200
