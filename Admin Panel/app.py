from flask import Flask,render_template,request,url_for,make_response,redirect
import json
import time
import webbrowser
import uuid
import serial
from datetime import datetime
from datetime import date
import random
ser = None
try:
    ser = serial.Serial('COM4', 115200)
except Exception as e:
    print('Warning: Could not open COM4:', e)



        
app = Flask(__name__) 
mylist3=[]
Temperature = []
Humidity=[]
   
 

def my_job(mylist3):
   
        arduino = serial.Serial('COM3', 9600) 
     
        arduino_data = arduino.readline()
 
        decoded_values = str(arduino_data[0:len(arduino_data)].decode("utf-8"))
        Temperature,Humidity = decoded_values.split('x')
        Temperature=int(Temperature)
        Humidity=int(Humidity)
        mylist3.append([Temperature,Humidity])
        
       
 
        return mylist3
@app.route('/',methods=["POST","GET"])
def homepage():
        


    return render_template("home.html")
@app.route('/staticgraphs', methods=["GET", "POST"])
def stbaticgraphs():
   axis=[]
   yaxis=[]
   with open('Data_Humi.txt', 'r', encoding="utf-8") as f:
      
        for line in f:
            Type = line.split(",")
            x = Type[0]
            y= Type[1]
            yaxis.append(y)
          
            axis.append(x)
            axisnew=', '.join(map(str, axis))
        return render_template("staticgraphs.html",axisnew=axisnew ,yaxis=yaxis)


@app.route('/data', methods=["GET", "POST"])
def data():
      
        
        values = str(my_job(mylist3))[2:-2]
        values1,values2= values.split(',')
        time.sleep(1)
        mylist3.clear()
        values1=int(values1)
        values2=int(values2)
        randomtime=int(time.time())
        data = [randomtime*200, values1, values2] #randomtime*1000( fast combo)
        response = make_response(json.dumps(data))
        response.content_type = 'application/json'
        daystatus = datetime.now().strftime("%d/%m/%Y %H:%M:%S")
        Date=date.today().strftime("%B %d %Y")
        Date= str(Date)
        Time=datetime.now().strftime("%H:%M:%S")
        
        return response





@app.route('/dashboard',methods=["POST","GET"])
def DashboardLive():
    try:

        daystatus = datetime.now().strftime("%d/%m/%Y %H:%M:%S")
        Date=date.today().strftime("%B %d %Y")
        Time=datetime.now().strftime("%H:%M:%S")
     
    
    except serial.serialutil.SerialException:
        return render_template("mydashboard.html",daystatus=daystatus)

    return render_template("mydashboard.html",Label1=Humidity,Label2=Temperature,daystatus=daystatus)



@app.route("/ControlPanel", methods=["POST", "GET"])
def ControlPanel():

    if request.method == 'POST' and ser is not None:
        if request.form.get('action1') == 'VALUE1':
           
            ser.write(b'off') 
        elif  request.form.get('action2') == 'VALUE2':
           
            ser.write(b'on') 
        if request.form.get('action3') == 'VALUE3':
           
            ser.write(b'ledon1') 
        elif  request.form.get('action4') == 'VALUE4':
           
            ser.write(b'ledoff1')
       
       



   
 
    return render_template("ControlPanel.html" )
if __name__ == '__main__':
    app.run(host="0.0.0.0", port=5000, debug=True)
   
 
  

