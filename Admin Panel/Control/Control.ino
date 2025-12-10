
const int RELE1 = 11; // pin the LED is attached to
     // variable stores  serial data
const int led = 10;
const int led2 = 12;

void setup() {
  // initialize serial communication:
  Serial.begin(115200);
  // initialize the LED pin as an output:
  pinMode(RELE1, OUTPUT);
  pinMode(led,OUTPUT);
   pinMode(led2,OUTPUT);

}

void loop() {

  if (Serial.available() > 0) {
    
    String incomingString = Serial.readStringUntil('\n');
    incomingString.trim();
   
    String string1="on";
    String string2="off";
    String string3="ledon1";
    String string4="ledoff1";
    if (incomingString == string1) {
      digitalWrite(RELE1, HIGH);
    }
    // if it's an L (ASCII 76) turn off the LED:
    if (incomingString == string2) {
      digitalWrite(RELE1, LOW);
    }
    if (incomingString == string3) {
      digitalWrite(led, HIGH);
    }
    // if it's an L (ASCII 76) turn off the LED:
    if (incomingString == string4) {
      digitalWrite(led, LOW);
    }
  }
}
