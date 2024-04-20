import datetime
import uuid
from sqlalchemy.dialects.postgresql import UUID
from sqlalchemy import Column, DateTime, ForeignKey, Integer, String, JSON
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


class GrammaticalErrors(Base):
    __tablename__ = 'grammatical_errors'
    error_id = Column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4)
    user_id = Column(Integer, ForeignKey('users.user_id'), nullable=False, index=True)
    error_type = Column(String)
    error_json = Column(JSON)
