from typing import Annotated
from pathlib import Path
import mysql.connector
from dotenv import load_dotenv
from fastapi import FastAPI,HTTPException,Depends,Query,Response
from mysql.connector import Error,MySQLConnection
import os

env_path = Path(__file__).resolve().parent / ".env"
load_dotenv(env_path)

def get_db():
    try:
        connection = mysql.connector.connect(
            host = os.getenv("DB_HOST"),
            port = int(os.getenv("DB_PORT")),
            user = os.environ["DB_USER"],
            password = os.getenv("DB_PASSWORD"),
            database = os.getenv("DB_NAME")
        )
    except (Error,KeyError,ValueError) as exec:
        raise HTTPException(
            status_code=503,
            detail="could not connect to MySQL database",
        )from exec
    try:
        yield connection
    finally:
        connection.close()
Database = Annotated[MySQLConnection, Depends(get_db)]
  