from fastapi import FastAPI
from pydantic import BaseModel, EmailStr
import mysql.connector

app = FastAPI()

connection = mysql.connector.connect(
    host="localhost",
    user="root",
    password="Rakhi@28",
    database="clg_db"
)

class Register(BaseModel):
    email: EmailStr
    password: str

@app.post("/register")
def register(user: Register):
    cursor = connection.cursor()

    query = """
    INSERT INTO users (email, password)
    VALUES (%s, %s)
    """

    cursor.execute(query, (user.email, user.password))
    connection.commit()
    cursor.close()

    return {"message": "Registration Successful"}