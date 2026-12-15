from fastapi import FastAPI, HTTPException
from pydantic import BaseModel, EmailStr
import mysql.connector

app = FastAPI()

connection = mysql.connector.connect(
    host="localhost",
    user="root",
    password="Rakhi@28",
    database="clg_db"
)

class User(BaseModel):
    email: EmailStr
    password: str


# Register API
@app.post("/register")
def register(user: User):
    cursor = connection.cursor()

    query = """
    INSERT INTO users (email, password)
    VALUES (%s, %s)
    """

    cursor.execute(query, (user.email, user.password))
    connection.commit()

    cursor.close()

    return {
        "message": "Registration Successful"
    }


# Login API
@app.post("/login")
def login(user: User):
    cursor = connection.cursor(dictionary=True)

    query = """
    SELECT * FROM users
    WHERE email = %s AND password = %s
    """

    cursor.execute(query, (user.email, user.password))
    result = cursor.fetchone()

    cursor.close()

    if result:
        return {
            "message": "Login Successful",
            "user": result
        }

    raise HTTPException(
        status_code=401,
        detail="Invalid Email or Password"
    )