#include "MatrixDisplay.h"
#include "Config.h"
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
