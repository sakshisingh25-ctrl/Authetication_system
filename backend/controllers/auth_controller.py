from werkzeug.security import generate_password_hash,check_password_hash
from flask_jwt_extended import create_access_token
from database.db import get_db_connection
def register_user(name,email,password):
    connection=get_db_connection()
    cursor=connection.cursor()
    try:
     hashed_password = generate_password_hash(password)
     cursor.execute(
        """SELECT*FROM users WHERE email=%s""",
        (email,)
     )
     data=cursor.fetchone()
     if data:
           return {"message":"email alreay exist"},409
     cursor.execute(
             """INSERT INTO users(name,email,password_hash) VALUES (%s,%s,%s)""",
             (name,email,hashed_password)
         )
     connection.commit()
     return {"message": "User registered successfully"},201
    except  Exception:  
        connection.rollback() 
        return {"message": "Something went wrong"}, 500
    finally:
     cursor.close()
     connection.close()
def login_user(email,password):
   connection=get_db_connection()
   cursor=connection.cursor()
   try:
    cursor.execute(
      """SELECT * FROM users WHERE email=%s""",
      (email,)
    )
    data=cursor.fetchone()
    if not data:
       return {"message":" Invalid email or password"},401
    entered_password=password
    stored_hash = data[3]
    password=check_password_hash(stored_hash,entered_password)
    if  not password :
         return {"message":"Invalid email or password"},401
    access_token=create_access_token(identity=str(data[0]))
    return {"message":"Login Successful","access_token":access_token},200
   finally:
      cursor.close()
      connection.close()
def get_user_profile(user_id):
   connection=get_db_connection()   
   cursor=connection.cursor() 
   cursor.execute(
      """SELECT id,name,email FROM users WHERE id=%s""",
      (user_id,)
   )
   data=cursor.fetchone()
   cursor.close()
   connection.close()
   return {"id":data[0],
           "name":data[1],
           "email":data[2]}
           
   