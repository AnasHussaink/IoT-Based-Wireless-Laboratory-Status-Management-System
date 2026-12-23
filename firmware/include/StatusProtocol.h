#pragma once
#include <stdint.h>
#include <stddef.h>
enum class Status : int32_t { NoSignal=-1, Closed=1, Open=2, Brb=3 };
struct Presentation { const char* text; uint8_t r,g,b; };
bool decodeStatus(const uint8_t* data, size_t length, Status& result);
Presentation presentation(Status state);
const char* statusName(Status state);
