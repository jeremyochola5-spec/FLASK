# # import flask 
from flask import *

# initialize the app
app=Flask(__name__)

# define tour route/end point 
@app.route("/api/home")
# define your function
def home():
    return "Welcome Home"

@app.route("/api/products")
def products():
    return"Welcome to our products"

# services
@app.route("/api/services")
def services():
    return"Welcome to our services"

# contact
@app.route("/api/contacts")
def contacts():
    return"These are our contacts"

@app.route("/api/calc" , methods=["POST"])
def calc():
    num1 = request.form["num1"]
    num2 = request.form["num2"]
    answer = int(num1)+ int(num2)
    return jsonify({"sum" : answer})




# run the app 
app.run(debug=True)