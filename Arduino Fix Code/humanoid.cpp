#include <Servo.h>
#include "constants.h"

Servo hipL;
Servo hipR;
Servo kneeL;
Servo kneeR;
Servo ankleL;
Servo ankleR;

void updateServoPos(int target1, int target2, int target3, char leg) {
  if (leg == 'l') {
    hipL.write(hipLOffset + target1 );     
    kneeL.write(kneeLOffset + target2);
    float nilaiAngkleL = 180 + target3 -20;     //-20 agar angkle mentok ke atas
     if(nilaiAngkleL > 90){       //if disini untuk membatasi agar ankle menekuk ke bawah (jinjit)
      ankleL.write(90);
    } else{
    ankleL.write(nilaiAngkleL);
    }

  } else if (leg == 'r') {
    hipR.write(hipROffset - target1);
    kneeR.write(kneeROffset - target2);
    float nilaiAngkleR = 0 - target3 + 20;        //+20 agar angkle mentok ke atas
    if(nilaiAngkleR < 90){
      ankleR.write(90);
    } else{
    ankleR.write(nilaiAngkleR);
    }


  }
}

void inversKinematik(float x, float z, char leg) {
  float hipRad2 = atan(x / z);
  float hipDeg2 = hipRad2 * (180 / PI);

  float z2 = z / cos(hipRad2);

  float hipRad1 = acos((sq(l1) + sq(z2) - sq(l2)) / (2 * l1 * z2));
  float hipDeg1 = hipRad1 * (180 / PI);

  float kneeRad = PI - acos((sq(l1) + sq(l2) - sq(z2)) / (2 * l1 * l2));


  float hipDeg   = hipDeg1 + hipDeg2;
  float kneeDeg  = kneeRad * (180 / PI);
  float ankleDeg = 0 - hipDeg - kneeDeg;


  updateServoPos(hipDeg, kneeDeg, ankleDeg, leg);
}

void takeStep(float stepLength, int stepVelocity) {
  for (float i = stepLength; i >= -stepLength; i -= 0.5) {
    inversKinematik(i, stepHeight, 'r');
    inversKinematik(-i, stepHeight - stepClearance, 'l');
    delay(stepVelocity);
  }

  for (float i = stepLength; i >= -stepLength; i -= 0.5) {
    inversKinematik(-i, stepHeight - stepClearance, 'r');
    inversKinematik(i, stepHeight, 'l');
    delay(stepVelocity);
  }
}

void initialize() {
  hipL.write(hipLOffset);
  kneeL.write(kneeLOffset);
  ankleL.write(ankleLOffset);

  hipR.write(hipROffset);
  kneeR.write(kneeROffset);
  ankleR.write(ankleROffset);
}

void setup() {
  Serial.begin(9600);

  hipL.attach(9);
  hipR.attach(8);
  kneeL.attach(7);
  kneeR.attach(6);
  ankleL.attach(5);
  ankleR.attach(4);

  //membuat servo tegak
  hipL.write(90);
  kneeL.write(90);
  ankleL.write(90);
  hipR.write(90);
  kneeR.write(90);
  ankleR.write(90);

  delay(5000);

  initialize();
}

void loop() {
  
  takeStep(2, 150); //argumen 1: panjang langkah, argumen 2 kecepatan
  //ketika panjang langkah dinaikkan harus menyesuaikab sudut servo lagi yang berada di constant.h
}