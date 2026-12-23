# eLab SmartConnect — engineering graphics
**IoT-Based Wireless Laboratory Status Management System**

These original technical diagrams document the collaborative eLab project. PNG files are 2400 × 1350 pixels (16:9). Editable SVG vectors are retained for presentations, reports, and GitHub. All visuals can be regenerated with Python 3 and Inkscape using generate_diagrams.py.

| Diagram | Coverage |
|---|---|
| 01_System_Architecture | Physical buttons, Raspberry Pi, website, ESP8266 sender and both receivers |
| 02_HUB75_Hardware_Wiring | Verified firmware GPIO map, signal buffers, panel chain and programming note |
| 03_Button_Interface | Source-derived BCM GPIO to ESP8266 active-low interface |
| 04_ESP_NOW_Packet_Protocol | Payload offsets, status codes and decoder validation |
| 05_Modular_Firmware_Architecture | Source modules, queue, callback and DMA boundaries |
| 06_Runtime_Status_Flow | Startup, status transition, heartbeat and timeout |
| 07_LED_Display_States | Illustrative pixel display viewports in status colors |
| 08_Project_Overview | Portfolio visual, engineering scope and hardware/firmware overview |

The graphics record confirmed software GPIO assignments and the intended system interface. Physical IC pin-level routing has not been traced. Do not treat the functional wiring drawing as a fabrication schematic. Device illustrations and display views are schematic renderings, not photographs or literal captured panel output. Modular firmware logic was host-tested; the project team has tested the modular release on the real hardware. No private firmware or credentials are included.

