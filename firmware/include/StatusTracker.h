#pragma once
#include "StatusProtocol.h"
class StatusTracker {
public:
    bool accept(Status value, uint32_t now);
    bool expire(uint32_t now);
    Status current() const { return state_; }
private:
    Status state_=Status::NoSignal;
    uint32_t last_=0;
};
