#include "StatusTracker.h"
#include "Config.h"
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
