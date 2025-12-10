String command;


#define lamp 9
#define led 10


void setup() {
  Serial.begin(9600);
  pinMode(led,OUTPUT);
  pinMode(lamp, OUTPUT);
  digitalWrite(lamp,HIGH);
 

  
}
void loop() {
  if (Serial.available()) {
    command = Serial.readStringUntil('\n');
    command.trim();
    if (command.equals("on")) {
      digitalWrite(lamp, LOW);
    
    }

    else if (command.equals("off")) {
      digitalWrite(lamp, HIGH);

    }
    if (command.equals("onled")) {
     digitalWrite(led, HIGH);
    
    }

    else if (command.equals("offled")) {
      digitalWrite(led, LOW);

    }
    
  
  }
}






@app.route('/data', methods=["GET", "POST"])
def data():
      
        arduino = serial.Serial('COM3', 9600) 
        arduino_data = arduino.readline()
        decoded_values = str(arduino_data[0:len(arduino_data)].decode("utf-8"))
        Temperature,Humidity = decoded_values.split('x')
        Temperature=int(Temperature)
        Humidity=int(Humidity)
        randomtime=int(time.time())
        data = [randomtime*40, Temperature, Humidity] #randomtime*1000( fast combo)
        response = make_response(json.dumps(data))
        response.content_type = 'application/json'
        daystatus = datetime.now().strftime("%d/%m/%Y %H:%M:%S")
        Date=date.today().strftime("%B %d %Y")
        Date= str(Date)
        Time=datetime.now().strftime("%H:%M:%S")
       
        mylist3.append([Temperature,Humidity])
        return response,mylist3