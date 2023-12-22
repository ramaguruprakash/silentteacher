from flask import Flask
from flask_restful import Api, Resource


app = Flask(__name__)
api = Api(app)


class HelloWorld(Resource):
    def get(self, name: str):
        """
        Returns a simple greeting.

        ---
        responses:
          200:
            description: A successful response with a greeting message.
        """
        return {'message': f'Hello, World! {name}'}


api.add_resource(HelloWorld, '/<string:name>')


if __name__ == '__main__':
    app.run()
