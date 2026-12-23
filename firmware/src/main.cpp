#include <Arduino.h>
#include "Config.h"
#include "StatusTracker.h"
#include "RadioReceiver.h"
#include "MatrixDisplay.h"
RadioReceiver radio;
StatusTracker tracker;
MatrixDisplay matrix;
bool radioOK=false, matrixOK=false;
void setup() {
    Serial.begin(115200);
#if defined(ELAB_RECEIVER_TEST)
    radioOK=radio.begin();
    Serial.printf("eLab ESP32-S3 Receiver | Channel: %u | %s\n",Config::Channel,radioOK?"Waiting for packets...":"Radio init failed");
#else
    // Native USB D+ is GPIO20, which is also the HUB75 LAT output.
    // Upload with the controller isolated; do not rely on USB serial after this delay.
    Serial.println("Matrix starts in 20 seconds. Disconnect native USB before normal powered operation.");
    delay(Config::StartupMs);
#ifndef ELAB_MATRIX_TEST
    radioOK=radio.begin();
#endif
    matrixOK=matrix.begin();
    if (matrixOK) {
#ifdef ELAB_MATRIX_TEST
        matrix.testPattern();
#else
        matrix.show(Status::NoSignal,millis());
#endif
    }
#endif
}
void loop() {
#ifdef ELAB_MATRIX_TEST
    delay(100);
#else
    const uint32_t now=millis();
    Status incoming;
    if (radioOK && radio.poll(incoming)) {
        const bool changed=tracker.accept(incoming,now);
#ifdef ELAB_RECEIVER_TEST
        Serial.printf("Received status: %d\neLab is %s\n",static_cast<int>(incoming),statusName(incoming));
        (void)changed;
#else
        if (changed && matrixOK) matrix.show(incoming,now);
#endif
    }
    if (tracker.expire(now)) {
#ifdef ELAB_RECEIVER_TEST
        Serial.println("NO SIGNAL");
#else
        if (matrixOK) matrix.show(Status::NoSignal,now);
#endif
    }
#ifndef ELAB_RECEIVER_TEST
    if (matrixOK) matrix.tick(now);
#endif
    delay(5);
#endif
}
