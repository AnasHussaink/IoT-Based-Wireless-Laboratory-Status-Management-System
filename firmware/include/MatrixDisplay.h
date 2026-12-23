#pragma once
#include "StatusProtocol.h"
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
