import os
from dotenv import load_dotenv

# Load the variables from .env into the environment
load_dotenv()

# --- DATABASE CONFIGURATION ---
SERVER_NAME = os.getenv("DB_SERVER")
DATABASE_NAME = os.getenv("DB_NAME")

# Build the connection string using the loaded variables
SQLALCHEMY_DATABASE_URL = (
    f"mssql+pyodbc://@{SERVER_NAME}/{DATABASE_NAME}"
    f"?driver=ODBC+Driver+17+for+SQL+Server"
    f"&trusted_connection=yes"
)

# --- SECURITY CONFIGURATION ---
SECRET_KEY = os.getenv("SECRET_KEY")
ALGORITHM = "HS256"
# We convert this to an integer because env variables are always strings
ACCESS_TOKEN_EXPIRE_MINUTES = int(os.getenv("ACCESS_TOKEN_EXPIRE_MINUTES", 60))










# import os

# # --- DATABASE SETTINGS ---
# SERVER_NAME = 'Laptop-464'  # Replace if your server name changes
# DATABASE_NAME = 'PlannerDB'

# # Connection String
# SQLALCHEMY_DATABASE_URL = (
#     f"mssql+pyodbc://@{SERVER_NAME}/{DATABASE_NAME}"
#     f"?driver=ODBC+Driver+17+for+SQL+Server"
#     f"&trusted_connection=yes"
# )

# # --- SECURITY SETTINGS ---
# SECRET_KEY = "my_super_secret_key"  # In production, use os.getenv()
# ALGORITHM = "HS256"
# ACCESS_TOKEN_EXPIRE_MINUTES = 60