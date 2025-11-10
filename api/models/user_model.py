# coding:utf-8
__author__ = 'ila'

from datetime import datetime
from api.models.models import Base_model
from api.exts import db


# Personal Information
class users(Base_model):
    __doc__ = 'admin表'
    __tablename__ = 'users'

    id = db.Column(db.BigInteger, primary_key=True)
    username = db.Column(db.String(100), nullable=False, info='User Name')
    password = db.Column(db.String(100), nullable=False, info='Password')
    role = db.Column(db.String(100), server_default=db.FetchedValue(), info='role')
    addtime = db.Column(db.DateTime, nullable=False, default=datetime.now,server_default=db.FetchedValue(), info='newly increased时间')
    image = db.Column(db.VARCHAR(255), nullable=False, info='Profile Photo')
