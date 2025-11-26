from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker
from sqlalchemy.ext.declarative import declarative_base

Url_Database = 'mysql+pymysql://root:$nivethithad25@localhost:3306/portfolio'

engine = create_engine(Url_Database)

sessionlocal = sessionmaker(autocommit=False,autoflush=False,bind=engine)

Base = declarative_base()