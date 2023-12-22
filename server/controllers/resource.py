from flask import g
from flask_restful import Resource


class SilentTeacherResource(Resource):
    def get_db_session(self):
        return g.db_session
