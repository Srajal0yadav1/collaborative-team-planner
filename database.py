from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, declarative_base
from config import SQLALCHEMY_DATABASE_URL

# fast_executemany=True speeds up bulk inserts
engine = create_engine(SQLALCHEMY_DATABASE_URL, fast_executemany=True)

SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)

Base = declarative_base()

# Dependency to get a DB session
def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()









# from sqlalchemy import create_engine
# from sqlalchemy.orm import sessionmaker, declarative_base

# # --- CONFIGURATION ---
# # Replace with your actual Server Name found via SELECT @@SERVERNAME in SSMS
# SERVER_NAME = 'Laptop-464' 
# DATABASE_NAME = 'PlannerDB'

# # Connection String for Windows Authentication
# SQLALCHEMY_DATABASE_URL = (
#     f"mssql+pyodbc://@{SERVER_NAME}/{DATABASE_NAME}"
#     f"?driver=ODBC+Driver+17+for+SQL+Server"
#     f"&trusted_connection=yes"
# )

# engine = create_engine(SQLALCHEMY_DATABASE_URL, fast_executemany=True)
# SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)
# Base = declarative_base()

# def get_db():
#     db = SessionLocal()
#     try:
#         yield db
#     finally:
#         db.close()
