int lightPin = A0;
int tempPin = A1;

void setup() {
  Serial.begin(9600);
}

void loop() {
  int lightValue = analogRead(lightPin);
  
  int tempReading = analogRead(tempPin);
  float voltage = tempReading * (5.0 / 1023.0);
  float temperatureC = (voltage - 0.5) * 100;
  
  Serial.print(temperatureC);
  Serial.print(",");
  Serial.println(lightValue);
  
  delay(2000);
}
