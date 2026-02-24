# import flask 
from flask import*
import pymysql 
import os

# initialize the app 
app=Flask(__name__)

app.config["UPLOAD_FOLDER"] = "static/images"

# define your route/endpoint
@app.route("/api/add_materials",methods=["POST"])
# define your function
def addmaterials():
    # get products input 
    material_name=request.form["material_name"]
    material_category=request.form["material_category"]
    material_weight=request.form["material_weight"]
    material_unit=request.form["material_unit"]
    material_price=request.form["material_price"]
    material_stock=request.form["material_stock"]
    material_photo=request.files["material_photo"]

    # get file name 
    filename=material_photo.filename
    photopath=os.path.join(app.config["UPLOAD_FOLDER"],filename)
    # save the photo
    material_photo.save(photopath)
    # connect to dadabase
    connection=pymysql.connect(host="localhost",user="root",password="", database="kifarusokogarden")
    # define your cursor 
    cursor=connection.cursor()
    # define sql insert query
    sql="insert into construction_materials(material_name,material_category,material_weight,material_unit,material_price,material_stock,material_photo)values(%s,%s,%s,%s,%s,%s,%s)"
    # define your data 
    data=(material_name,material_category,material_weight,material_unit,material_price,material_stock,filename)
    # execute/run query
    cursor.execute(sql,data)
    # commit/save changes
    connection.commit()
    # return/give response to user 
    return jsonify({"message":"material was added successfully"})
 



# run the app 
app.run(debug=True)

