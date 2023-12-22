from server import models
from server.controllers.resource import SilentTeacherResource


class HelloWorld(SilentTeacherResource):
    def get(self, name: str):
        """
        Returns a simple greeting.

        ---
        responses:
          200:
            description: A successful response with a greeting message.
        """
        session = self.get_db_session()
        all_users = session.query(models.User).all()
        print("all_users")
        print([user.__dict__ for user in all_users])
        return {'message': f'Hello, World! {name}'}
