# System architecture and wireless protocol
The system has two branches: Raspberry Pi updates/reads the website and drives three active-low control lines to the ESP8266 sender. The sender broadcasts state over 2.4 GHz ESP-NOW on channel 1. The outside box retains its own receiver; the new ESP32-S3 is another listener, no website login, SSID or AP password required.

## Button controller (source-derived)
The Pi script uses BCM numbering: buttons green (named blue) 26, yellow 19, red 13; indicators green/blue 21, yellow 20, red 16. The outgoing lines are OPEN BCM12, CLOSED BCM5, BRB BCM6; intended ESP8266 inputs D7, D6, D5, respectively. All inputs are active low. This linkage is inferred from code labels, not continuity-tested. The website script has a 600-second website refresh loop. Leave the running controller unchanged when working on the sign.
Pi status numbering and the radio numbering differ:

| State | Pi local | Sender packet b | Radio input | Visible text |
|---|---:|---:|---|---|
| OPEN | 1 | 2 | D7 low | ELAB IS OPEN |
| BRB | 2 | 3 | D5 low | ELAB IS BRB |
| CLOSED | 3 | 1 | D6 low | ELAB IS CLOSED |

Sender prioritizes close, then BRB, then open; no active input defaults to close.

## Status packet
send.ino sends an in-memory struct with char a[32], int b, float c, Arduino String d, bool e. It sends roughly every 10 seconds to FF:FF:FF:FF:FF:FF. The new firmware validates the 14-byte marker THIS IS A CHAR at offset 0 and reads the 32-bit little-endian integer at offsets 32–35. Minimum 36 bytes. Only values 1, 2 and 3 are accepted. It deliberately ignores the trailing fields: a raw Arduino String object is not a portable wire format. No shared-memory struct or copied pointer is needed.

## Task boundaries
ESP-NOW callback runs in the Wi-Fi task: validate and place latest status in a one-element FreeRTOS queue. Arduino loop consumes it, updates a heartbeat timestamp, and draws only through MatrixDisplay. Repeated state packets refresh timeout without restarting the scrolling animation. Unsigned subtraction handles millis rollover. DMA performs display refresh independently.
 
## Security and reliability
Broadcast is unauthenticated, with no known sender MAC allowlist. It is an informational sign, not an access-control or safety interlock. Future work: capture and verify sender MAC, introduce a versioned authenticated protocol together with matching updates to the ESP8266 devices, and measure site/network failure behavior. A sender MAC filter alone is not cryptographic authentication.
