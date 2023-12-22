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
        return {'message': f'Hello, World! {name}'}
