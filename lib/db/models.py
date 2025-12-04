from sqlalchemy import Column, Integer, String,DateTime, Float, ForeignKey
from sqlalchemy.orm import relationship
from lib.db.connection import Base
from sqlalchemy.orm import declarative_base
from datetime import datetime
Base = declarative_base()


class Plant(Base):
    __tablename__='plants'

    id = Column(Integer, primary_key = True)
    name = Column(String, nullable = False)
    category_id = Column(Integer, ForeignKey('categories.id'))
    
    #relationships
    category = relationship('Category', back_populates='plants')
    carelogs = relationship('Carelog', back_populates= 'plant')
    searches = relationship('Search', back_populates= 'plant')

class Category(Base):
    __tablename__= 'categories'

    id = Column(Integer, primary_key= True)
    name = Column(String, nullable= False)

    # relationship
    plants= relationship('Plant', back_populates='category')

class Carelog(Base):
    __tablename__='carelogs'

    id = Column(Integer,primary_key= True)
    plant_id= Column(Integer, ForeignKey('plants.id'))
    carelog_date= Column(DateTime, default=datetime.utcnow)

    #relationship
    plant= relationship('Plant', back_populates='carelogs')

class User(Base):
    __tablename__= 'users'
    id = Column(Integer, primary_key= True)
    username= Column(String, nullable=False)
    password_hash = Column(String, nullable=False)

    #relationship
    searches= relationship('Search', back_populates= 'user')

class Search(Base):
    __tablename__= 'searches'
    id=Column(Integer, primary_key=True)
    review=Column(String, nullable= False)
    date_searched= Column(DateTime, default= datetime.utcnow)

    user_id= Column(Integer, ForeignKey('users.id'))
    plant_id= Column(Integer, ForeignKey('plants.id'))

    #relationships
    user= relationship('User', back_populates='searches')
    plant= relationship('Plant', back_populates= 'searches')