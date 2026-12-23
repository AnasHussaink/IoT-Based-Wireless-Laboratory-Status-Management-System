// Single-file RECONSTRUCTION of v1.0; not the historical source or a separately tested firmware.
#include <Arduino.h>

// ---- include/Config.h ----
#include <stdint.h>
namespace Config {
constexpr uint8_t Channel = 1;
constexpr uint16_t PanelWidth = 64, PanelHeight = 32, PanelCount = 2;
constexpr uint16_t Width = PanelWidth * PanelCount;
constexpr int PinR1=39, PinG1=13, PinB1=48, PinR2=47, PinG2=14, PinB2=21;
constexpr int PinA=40, PinB=11, PinC=41, PinD=12, PinE=-1;
constexpr int PinLAT=20, PinOE=1, PinCLK=42;
constexpr uint8_t TextSize=4, Brightness=60;
constexpr uint32_t ScrollMs=50, TimeoutMs=35000, StartupMs=20000;
}

// ---- include/StatusProtocol.h ----
#include <stdint.h>
#include <stddef.h>
enum class Status : int32_t { NoSignal=-1, Closed=1, Open=2, Brb=3 };
struct Presentation { const char* text; uint8_t r,g,b; };
bool decodeStatus(const uint8_t* data, size_t length, Status& result);
Presentation presentation(Status state);
const char* statusName(Status state);

// ---- include/StatusTracker.h ----
class StatusTracker {
public:
    bool accept(Status value, uint32_t now);
    bool expire(uint32_t now);
    Status current() const { return state_; }
private:
    Status state_=Status::NoSignal;
    uint32_t last_=0;
};

// ---- include/RadioReceiver.h ----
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

// ---- include/MatrixDisplay.h ----
#include <ESP32-HUB75-MatrixPanel-I2S-DMA.h>
class MatrixDisplay {
public:
    bool begin();
    void show(Status state,uint32_t now);
    void tick(uint32_t now);
    void testPattern();
private:
    MatrixPanel_I2S_DMA* panel_=nullptr;
    const char* text_="";
    uint16_t color_=0;
    uint16_t offset_=0, period_=1;
    uint32_t lastFrame_=0;
    void draw();
};

// ---- src/StatusProtocol.cpp ----
#include <string.h>
bool decodeStatus(const uint8_t* data, size_t length, Status& result) {
    // Only the stable packet prefix is read; the sender's Arduino String is not portable.
    static constexpr char marker[] = "THIS IS A CHAR";
    if (!data || length < 36 || memcmp(data, marker, sizeof(marker)-1)!=0) return false;
    const uint32_t value = uint32_t(data[32]) | (uint32_t(data[33])<<8) |
                           (uint32_t(data[34])<<16) | (uint32_t(data[35])<<24);
    if (value<1 || value>3) return false;
    result=static_cast<Status>(value);
    return true;
}
Presentation presentation(Status state) {
    switch(state) {
    case Status::Closed: return {"ELAB IS CLOSED  ",255,0,0};
    case Status::Open: return {"ELAB IS OPEN  ",0,255,0};
    case Status::Brb: return {"ELAB IS BRB  ",255,255,0};
    default: return {"NO SIGNAL  ",150,150,150};
    }
}
const char* statusName(Status state) {
    switch(state) {
    case Status::Closed: return "CLOSED";
    case Status::Open: return "OPEN";
    case Status::Brb: return "BRB";
    default: return "NO SIGNAL";
    }
}

// ---- src/StatusTracker.cpp ----
bool StatusTracker::accept(Status value, uint32_t now) {
    if (value!=Status::Closed && value!=Status::Open && value!=Status::Brb) return false;
    last_=now;
    const bool changed=value!=state_;
    state_=value;
    return changed;
}
bool StatusTracker::expire(uint32_t now) {
    if (state_==Status::NoSignal || uint32_t(now-last_)<Config::TimeoutMs) return false;
    state_=Status::NoSignal;
    return true;
}

// ---- src/RadioReceiver.cpp ----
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

// ---- src/MatrixDisplay.cpp ----
#include <cstring>
#include <new>
bool MatrixDisplay::begin() {
    HUB75_I2S_CFG::i2s_pins pins = {
        Config::PinR1,Config::PinG1,Config::PinB1,Config::PinR2,Config::PinG2,Config::PinB2,
        Config::PinA,Config::PinB,Config::PinC,Config::PinD,Config::PinE,Config::PinLAT,Config::PinOE,Config::PinCLK
    };
    HUB75_I2S_CFG cfg(Config::PanelWidth,Config::PanelHeight,Config::PanelCount,pins);
    panel_=new(std::nothrow) MatrixPanel_I2S_DMA(cfg);
    if (!panel_ || !panel_->begin()) return false;
    panel_->setBrightness8(Config::Brightness);
    panel_->clearScreen();
    panel_->setTextWrap(false);
    return true;
}
void MatrixDisplay::show(Status state,uint32_t now) {
    const auto p=presentation(state);
    text_=p.text;
    color_=panel_->color565(p.r,p.g,p.b);
    period_=static_cast<uint16_t>(strlen(text_)*6*Config::TextSize);
    offset_=0;
    lastFrame_=now;
    draw();
}
void MatrixDisplay::draw() {
    panel_->clearScreen();
    panel_->setTextWrap(false);
    panel_->setTextSize(Config::TextSize);
    panel_->setTextColor(color_,0);
    for (int x=-static_cast<int>(offset_); x<Config::Width; x+=period_) {
        panel_->setCursor(x,0);
        panel_->print(text_);
    }
}
void MatrixDisplay::tick(uint32_t now) {
    if (uint32_t(now-lastFrame_)<Config::ScrollMs) return;
    lastFrame_=now;
    offset_=(offset_+1)%period_;
    draw();
}
void MatrixDisplay::testPattern() {
    panel_->clearScreen();
    panel_->setTextSize(2);
    panel_->setTextColor(panel_->color565(0,255,0));
    panel_->setCursor(10,8);
    panel_->print("HUB75 OK");
}

// ---- src/main.cpp ----
#include <Arduino.h>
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
