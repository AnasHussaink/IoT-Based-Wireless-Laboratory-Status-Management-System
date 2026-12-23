#include "StatusProtocol.h"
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
