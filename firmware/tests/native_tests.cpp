#include "StatusProtocol.h"
#include "StatusTracker.h"
#include "Config.h"
#include <cassert>
#include <cstring>
#include <iostream>
int main() {
    uint8_t packet[64]={};
    memcpy(packet,"THIS IS A CHAR",14);
    Status s=Status::NoSignal;
    assert(!decodeStatus(nullptr,64,s));
    assert(!decodeStatus(packet,35,s));
    for (int state=1;state<=3;++state) {
        packet[32]=state;
        assert(decodeStatus(packet,36,s) && int(s)==state);
    }
    packet[32]=4; assert(!decodeStatus(packet,64,s));
    packet[32]=1; packet[33]=1; assert(!decodeStatus(packet,64,s));
    packet[33]=0; packet[0]='X'; assert(!decodeStatus(packet,64,s));
    assert(presentation(Status::Closed).r==255);
    assert(presentation(Status::Open).g==255);
    assert(presentation(Status::Brb).r==255 && presentation(Status::Brb).g==255);
    assert(strcmp(presentation(Status::Open).text,"ELAB IS OPEN  ")==0);
    StatusTracker t;
    assert(t.current()==Status::NoSignal);
    assert(t.accept(Status::Open,1000));
    assert(!t.accept(Status::Open,11000));
    assert(!t.expire(45999));
    assert(t.expire(46000));
    assert(!t.expire(46001));
    assert(t.accept(Status::Brb,50000));
    assert(t.accept(Status::Closed,60000));
    assert(!t.accept(Status::NoSignal,70000));
    assert(t.expire(95000));
    assert(t.accept(Status::Open,0xfffffff0u));
    assert(!t.expire(0xfffffff0u+Config::TimeoutMs-1));
    assert(t.expire(0xfffffff0u+Config::TimeoutMs));
    std::cout << "PASS: packet validation, status/color mapping, heartbeat, timeout, rollover\n";
}
