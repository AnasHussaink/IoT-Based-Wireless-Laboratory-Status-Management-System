#pragma once
#include "StatusProtocol.h"
#include <freertos/FreeRTOS.h>
#include <freertos/queue.h>
class RadioReceiver {
public:
    bool begin();
    bool poll(Status& state);
private:
    static QueueHandle_t queue_;
    static void receive(const uint8_t* mac, const uint8_t* data, int length);
};
