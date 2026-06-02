from flask import Flask

app=Flask(__name__)

@app.route("/")
def home():
    return "HELLO"

@app.route("/users",methods=["GET"])
def get_users():
    return "WELCOME TO MY WEBSITE"

@app.route("/users",methods=["POST"])
def add_user():
    user{
        "name":
    }