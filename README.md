<div align="center">

# IoT-Based Wireless Laboratory Status Management System

## eLab SmartConnect

### Is the lab open? Now everyone can see it.

A complete wireless status system for the university electronics lab. Press one button, and the website, the status box outside and a large LED sign all show whether the lab is **open**, **closed** or **back soon**.

![ESP32-S3](https://img.shields.io/badge/ESP32--S3-E7352C?logo=espressif&logoColor=white)
![C++](https://img.shields.io/badge/C%2B%2B-00599C?logo=cplusplus&logoColor=white)
![PlatformIO](https://img.shields.io/badge/PlatformIO-F5822A?logo=platformio&logoColor=white)
![ESP-NOW](https://img.shields.io/badge/ESP--NOW-2.4%20GHz-1f6feb)
![KiCad](https://img.shields.io/badge/KiCad-314CB0?logo=kicad&logoColor=white)

[Video](#video-demonstration) · [The problem](#the-problem) · [My solution](#my-solution) · [How it works](#how-it-works) · [Build it](#build-it) · [Status](#project-status) · [Docs](#documentation)

<a href="docs/media/eLab_SmartConnect_Demo.mp4"><img src="docs/media/video-poster.jpg" alt="Watch the eLab SmartConnect demo video, 1 minute 12 seconds" width="900"></a>

</div>

## Video demonstration

**[▶ Watch the full video](docs/media/eLab_SmartConnect_Demo.mp4)** (1 min 12 s, with sound and captions). It covers the problem, the idea, how the system works, how it was built, and the real signs changing.

<div align="center">
<img src="docs/media/demo.gif" alt="Press the green button: the website, the status box and the LED sign all change to open" width="560">

*One press on green: the website, the status box and the LED sign all show open. Real footage, filmed in separate takes.*
</div>

## The problem

You walk across campus to the electronics lab, and the door is shut. Is it closed for the day? Is someone back in five minutes? Should you wait?

At the eLab at the University of Siegen, there was nothing to tell students and visitors. The people inside knew the lab's status. The people outside had to guess.

## My solution

My idea was simple: **the lab should tell people itself.** Staff press one button, and everyone can see the answer, on campus or online.

We proposed a complete system and built it from the button to the sign:

- 🔘 **Three buttons** inside the lab: Open, Closed and Be Right Back
- 🌐 **The website**, so students can check before they set off
- 📦 **A status box** outside the lab
- 💡 **A 128 × 32 LED sign** with large, scrolling, colour-coded text

The displays get the status over ESP-NOW, a direct wireless link between the boards. They need no router, no Wi-Fi password and no cable back to the buttons.

| Lab status | Sign shows | Colour |
|---|---|---|
| Open | `ELAB IS OPEN` | 🟢 Green |
| Closed | `ELAB IS CLOSED` | 🔴 Red |
| Be right back | `ELAB IS BRB` | 🟡 Yellow |
| No broadcast for 35 s | `NO SIGNAL` | ⚪ Grey |

| Closed | Open |
|:---:|:---:|
| <img src="docs/media/door-box-closed.jpg" alt="Status box with the red Geschlossen label lit" width="420"> | <img src="docs/media/door-box-open.jpg" alt="Status box with the green Geöffnet label lit" width="420"> |
| <img src="docs/media/led-sign-closed.jpg" alt="LED sign scrolling ELAB IS CLOSED in red" width="420"> | <img src="docs/media/led-sign-open.jpg" alt="LED sign scrolling ELAB IS OPEN in green" width="420"> |

*The real status box and LED sign. On the box, Geöffnet means open, Geschlossen means closed and gleich zurück means back soon.*

The last row of the status table matters: a wrong sign is worse than no sign. If the signal is lost, the display says so instead of showing an old status.

<img src="docs/diagrams/PNG/07_LED_Display_States.png" alt="Illustration of the four display states" width="800">

*Illustration of the display states, not a photo.*

## How it works

<img src="docs/diagrams/PNG/08_Project_Overview.png" alt="eLab SmartConnect overview: buttons, wireless link, ESP32-S3 and LED matrix" width="900">

1. Someone in the lab presses a button.
2. A Raspberry Pi updates the website and passes the status to an ESP8266.
3. The ESP8266 broadcasts it over ESP-NOW about every 10 seconds.
4. The outside box and the ESP32-S3 sign each receive it, independently.
5. The ESP32-S3 checks the message and scrolls it across the LED panels.

We built it in stages. The buttons, website and outside box came first. The LED sign joined later as one more listener, **without changing anything that was already running**. More signs could be added the same way.

### Engineering challenges

| Challenge | Solution |
|---|---|
| Uncertain LED panel wiring | Continuity checks gave conflicting results, so the pin map came from the boot log of firmware known to work |
| Status packet includes a raw Arduino `String`, which is not portable between boards | Decode only the stable part: a 14-byte marker and a 32-bit status at offset 32 |
| Radio callback must not draw to the display | A one-slot FreeRTOS queue passes the latest status to the main loop |
| Repeated packets could restart the scroll | Repeats refresh the timeout; only a real change redraws the message |
| The latch pin (GPIO20) is also USB D+ | 20-second startup delay, plus separate radio-only and display-only test builds |
| Arduino defines `B1` as a macro, which broke the build | Pin constants use a `Pin` prefix |

<details>
<summary><b>More diagrams: architecture, wiring, packet, firmware</b></summary>
<br>

![System architecture](docs/diagrams/PNG/01_System_Architecture.png)
![HUB75 wiring](docs/diagrams/PNG/02_HUB75_Hardware_Wiring.png)
![ESP-NOW packet](docs/diagrams/PNG/04_ESP_NOW_Packet_Protocol.png)
![Firmware architecture](docs/diagrams/PNG/05_Modular_Firmware_Architecture.png)
![Runtime flow](docs/diagrams/PNG/06_Runtime_Status_Flow.png)

</details>

## Hardware

| Control box | Hand-wired adapter board (zero PCB) |
|:---:|:---:|
| <img src="docs/media/buttons.jpg" alt="Control box with Open, BRB and Close buttons" width="420"> | <img src="docs/media/adapter-board.jpg" alt="ESP32-S3 and two buffer chips on a hand-wired zero PCB" width="420"> |

- Raspberry Pi with three buttons and indicator LEDs
- Two ESP8266 boards: the sender and the outside status box
- ESP32-S3-WROOM-2 development board (32 MB flash, 8 MB PSRAM)
- Two 64 × 32 HUB75 RGB panels, chained to 128 × 32
- Two SN74ALS241AN buffers on a hand-wired perfboard (zero PCB) adapter
- A regulated supply rated for the panels

I also drew a **proposed** [KiCad schematic](hardware/schematic/README.md) ([PDF](hardware/schematic/eLab_SmartConnect_Schematic.pdf)) as a step towards a custom PCB. It passes KiCad's electrical rules check, but it is not ready for fabrication.

<img src="hardware/schematic/eLab_SmartConnect_Schematic.png" alt="Proposed KiCad schematic, Rev A" width="900">

## Build it

> [!WARNING]
> GPIO20 is shared between USB and the display. Read the [rebuild guide](docs/REBUILD.md) before connecting USB or panel power.

You need [VS Code](https://code.visualstudio.com/) with [PlatformIO](https://platformio.org/). Open the `firmware/` folder and set your own serial port in `platformio.ini` (it is `COM11` now). On Linux or macOS, also remove the `core_dir` line.

```sh
cd firmware
pio run -e receiver_test    # radio only, prints the status over serial
pio run -e matrix_test      # display only, shows "HUB75 OK"
pio run -e elab_esp32s3     # the complete sign
```

Add `-t upload` to flash. The decoder and timeout tests run on a PC with Python and `g++`:

```sh
python tests/run_native_tests.py
```

## Project status

| Item | Status |
|---|---|
| Whole chain: button, website, status box and LED sign | ✅ Working, shown in the [video](docs/media/eLab_SmartConnect_Demo.mp4) |
| Sign on the real hardware, all three states | ✅ Demonstrated with the earlier single-file firmware |
| Modular firmware: PC tests | ✅ Pass |
| Modular firmware: all three ESP32-S3 builds | ✅ Compile (main build uses 53.5% of app flash, 13.5% of RAM) |
| Modular firmware on the real hardware | ✅ Tested by the team and working |
| KiCad schematic, Rev A | 📐 Proposal; no PCB layout yet |

**Next:** design the PCB, add over-the-air updates and authenticate the broadcast. ESP-NOW messages are currently unauthenticated, so this is an information sign, not a safety or access-control device.

## Documentation

| | |
|---|---|
| [Rebuild guide](docs/REBUILD.md) | From an empty PC to a working sign |
| [Hardware](docs/HARDWARE.md) | Parts, pin map and safe checks ([CSV](docs/wiring.csv)) |
| [Protocol](docs/PROTOCOL.md) | Packet layout and system boundaries |
| [Validation](docs/VALIDATION.md) | What has been tested and what has not |
| [Recovery](docs/RECOVERY.md) | Returning to the original firmware |
| [Diagrams](docs/diagrams/README.md) | All eight, as PNG and SVG |
| [Project report](docs/eLab_SmartConnect_Project_Report.docx) | Full write-up (Word) |
| [Changelog](CHANGELOG.md) | Release notes |

```
firmware/    LED sign code (ESP32-S3), test builds and PC tests
hardware/    Proposed KiCad schematic, BOM and netlist checks
docs/        Guides, report, diagrams, video and photos
```

## Built with

[ESP32 HUB75 DMA library](https://github.com/mrcodetastic/ESP32-HUB75-MatrixPanel-DMA) · [Adafruit GFX](https://github.com/adafruit/Adafruit-GFX-Library) · [ESP-NOW](https://docs.espressif.com/projects/esp-idf/en/v4.4.7/esp32s3/api-reference/network/esp_now.html) · [Arduino-ESP32](https://github.com/espressif/arduino-esp32) · [KiCad](https://www.kicad.org/)

## Author

**Anas Hussain Khan**: project idea and development.

Proposed and built with the eLab team at the University of Siegen.

The video uses real project footage with an AI-generated voice and music. The cover image is an illustration, not a photo of the build.

This repository contains the LED sign firmware, the schematic and the documentation for the whole system. The Raspberry Pi and ESP8266 code is kept private.
