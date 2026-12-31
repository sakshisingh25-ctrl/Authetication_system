from flask import Blueprint,jsonify,request
from controllers.auth_controller import register_user,login_user,get_user_profile
from flask_jwt_extended import jwt_required,get_jwt_identity
auth=Blueprint("auth",__name__,url_prefix="/api")
@auth.route("/register",methods=["POST"])
def register():
    data=request.get_json()
    if not data:
        return jsonify({"message": "Request body is required"}),400
    name=(data.get("name")or"").strip()
    if not name :
        return jsonify({"message":"name is required"}),400
    email=(data.get("email")or "").strip()
    if not email:
        return jsonify({"message":"email is required"}),400
    password=(data.get("password")or "")
    if not password.strip():
        return jsonify({"message":"password is required"}),400
    if len(password) < 8:
        return jsonify({"message":"passowrd's length should be 8 or more then this "}),400
    result,status_code=register_user(name,email,password)
    return jsonify(result),status_code
@auth.route("/login", methods=["POST"])
def login():
    data=request.get_json(silent=True)
    if not data:
            return jsonify({"message": "Request body is required"}),400
    email=(data.get("email")or"").strip()
    if not email:
            return jsonify({"message":"email is required"}),400
    password=(data.get("password")or "")
    if not password.strip():
            return jsonify({"message":"password is required"}),400
    result,status_code= login_user(email,password)
    return jsonify(result),status_code
@auth.route("/profile",methods=["GET"])
@jwt_required()
def get_profile():
     current_user_id=get_jwt_identity()
     user=get_user_profile(current_user_id)
     return jsonify(user),200
