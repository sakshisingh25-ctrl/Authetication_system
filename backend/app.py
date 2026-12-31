from flask import Flask,jsonify
from flask_cors import CORS
from routes.auth_routes import auth
from flask_jwt_extended import JWTManager
from dotenv import load_dotenv
import os 
app=Flask(__name__)
CORS(app)
app.register_blueprint(auth)
app.config["JWT_SECRET_KEY"] = os.getenv("JWT_SECRET_KEY")
print("JWT secret loaded:", bool(os.getenv("JWT_SECRET_KEY")))
jwt = JWTManager(app)
if __name__=="__main__":
    app.run (debug=True)