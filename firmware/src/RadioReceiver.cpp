#include "RadioReceiver.h"
#include "Config.h"
#include <WiFi.h>
#include <esp_now.h>
#include <esp_wifi.h>
QueueHandle_t RadioReceiver::queue_=nullptr;
bool RadioReceiver::begin() {
    queue_=xQueueCreate(1,sizeof(Status));
    if (!queue_) return false;
    if (!WiFi.mode(WIFI_STA)) return false;
    WiFi.setAutoReconnect(false);
    WiFi.disconnect(false,false);
    WiFi.setSleep(false);
    if (esp_wifi_set_channel(Config::Channel,WIFI_SECOND_CHAN_NONE)!=ESP_OK) return false;
    if (esp_now_init()!=ESP_OK) return false;
    return esp_now_register_recv_cb(receive)==ESP_OK;
}
void RadioReceiver::receive(const uint8_t*, const uint8_t* data, int length) {
    Status state;
    if (queue_ && length>=0 && decodeStatus(data,static_cast<size_t>(length),state))
        xQueueOverwrite(queue_, &state);
}
bool RadioReceiver::poll(Status& state) {
    return queue_ && xQueueReceive(queue_,&state,0)==pdTRUE;
}
