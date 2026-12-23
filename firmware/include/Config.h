#pragma once
#include <stdint.h>
namespace Config {
constexpr uint8_t Channel = 1;
constexpr uint16_t PanelWidth = 64, PanelHeight = 32, PanelCount = 2;
constexpr uint16_t Width = PanelWidth * PanelCount;
// The Pin prefix matters: Arduino's binary.h defines B1 as a macro.
constexpr int PinR1=39, PinG1=13, PinB1=48, PinR2=47, PinG2=14, PinB2=21;
constexpr int PinA=40, PinB=11, PinC=41, PinD=12, PinE=-1;
constexpr int PinLAT=20, PinOE=1, PinCLK=42;
constexpr uint8_t TextSize=4, Brightness=60;
constexpr uint32_t ScrollMs=50, TimeoutMs=35000, StartupMs=20000;
}
