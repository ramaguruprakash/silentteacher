import logging

from flask import Flask, g
from flask_restful import Api
from flask_sqlalchemy import SQLAlchemy
from server.config import get_config
from server.controllers.hello_world_controller import HelloWorld
from server.controllers.user_controller import User
from server.controllers.grammatical_errors_controller import GrammaticalErrors


config = get_config()


def initDb(app: Flask):
    assert config.POSTGRES_USER, 'POSTGRES_USER is not set'
    assert config.POSTGRES_PASSWORD, 'POSTGRES_PASSWORD is not set'
    assert config.POSTGRES_HOST, 'POSTGRES_HOST is not set'
    assert config.POSTGRES_PORT, 'POSTGRES_PORT is not set'
    assert config.POSTGRES_DB, 'POSTGRES_DB is not set'

    # Database
    user: str = config.POSTGRES_USER
    password: str = config.POSTGRES_PASSWORD
    host: str = config.POSTGRES_HOST
    db: str = config.POSTGRES_DB
    app.config['SQLALCHEMY_DATABASE_URI'] = (
        f'postgresql://{user}:{password}@{host}/{db}')
    app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False

    return SQLAlchemy(app)


def init_logging():
    logging.basicConfig(
      level=logging.DEBUG,
      format='%(filename)s/%(funcName)s - %(levelname)s - %(message)s'
    )


app = Flask(__name__)
api = Api(app)
db = initDb(app)
init_logging()


# Before request, setup the database session
@app.before_request
def before_request():
    g.db_session = db.session


# After request, commit changes and close the session
@app.teardown_request
def teardown_request(exception=None):
    if hasattr(g, 'db_session'):
        if exception is None:
            g.db_session.commit()
        else:
            g.db_session.rollback()
        g.db_session.close()


api.add_resource(HelloWorld, '/hello/<string:name>')
api.add_resource(User, '/user')
api.add_resource(GrammaticalErrors, '/grammatical_errors')
