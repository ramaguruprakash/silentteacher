import datetime
from sqlalchemy import Column, DateTime, Integer, String, JSON
from sqlalchemy.ext import declarative


@declarative.as_declarative()
class Base:
    """Base class for models"""
    @declarative.declared_attr
    def created_at(self):
        return Column(DateTime,
                      default=datetime.datetime.utcnow, nullable=False)

    @declarative.declared_attr
    def updated_at(self):
        return Column(DateTime,
                      default=datetime.datetime.utcnow,
                      onupdate=datetime.datetime.utcnow, nullable=False)


class User(Base):
    __tablename__ = 'users'
    user_id = Column(Integer, primary_key=True, autoincrement=True)
    email = Column(String)
    user_json = Column(JSON)
