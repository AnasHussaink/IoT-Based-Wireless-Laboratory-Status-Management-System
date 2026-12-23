# Rebuild from zero to final sign

## 1. Prepare
- Install VS Code and the PlatformIO IDE extension. Use Arduino framework; a separate ESP-IDF project is not needed.
- Keep the original 32 MiB flash dump and verified working code safe before making changes.
- Open the firmware folder with File > Open Folder. PlatformIO reads platformio.ini automatically.
- Windows: core_dir = C:/pio is intentional; the prior toolchain had CreateProcess errors with the longer path. For Linux/macOS, delete this setting or set a suitable local directory.
- Check Device Manager > Ports (COM & LPT); update upload_port and monitor_port if COM11 has changed. Close other serial tools.

## 2. Understand settings
The generic board profile announces 8 MB/no PSRAM, but earlier working logs showed 32 MB flash and 8 MB PSRAM. The supplied settings retain the successful OPI flash and OPI PSRAM configuration. Do not copy these settings to a different S3 module without checking its exact variant.
default.csv intentionally matches the recent build; its app limit is 1,310,720 bytes, not the physical flash capacity. The original factory application used a different layout. No filesystem image is required here.
Platform: espressif32 6.9.0; Arduino 2.0.17; HUB75 DMA 3.0.12. Adafruit GFX 2.0.1.

## 3. Radio test (no matrix connected)
**Purpose:** confirm the signal and protocol before working on LED output.

Power off/disconnect all panel power and USB before removing/reseating the ESP32-S3. When isolated from the perfboard, connect the known USB data cable to native USB. Select PlatformIO > Project Tasks > receiver_test > General > Build, then Upload, then Monitor (115200).
If the port is missing, use the board's BOOT/RESET procedure: hold BOOT, briefly press/release RESET (or plug USB while holding BOOT), release BOOT, observe Device Manager again. Change COM if necessary. Do not erase flash.
Press the lab buttons and observe:
- CLOSED: 1
- OPEN: 2
- BRB: 3
Packets are sent roughly every 10 seconds, so allow at least one full interval after changing buttons. Stop Monitor before uploading.

## 4. Matrix-only test
**Purpose:** independently verify pin mapping, panel chaining, and DMA.
Select matrix_test > Build > Upload with the isolated ESP32-S3. Disconnect USB; with all power off, return the controller to its correct orientation in the original perfboard. Reconnect original panel wiring and power using the verified, appropriately rated supply. Wait ~20 seconds. Expect green HUB75 OK.
Never power the matrix from laptop USB. Do not simultaneously connect USB/external supply on this modified board unless its power isolation has been verified. GPIO20 is native USB D+ and also LAT: once matrix output begins, native USB serial may disappear. The 20-second delay is a programming convenience, not electrical isolation; isolate the controller while programming.

## 5. Final integrated firmware
**Purpose:** convert the status broadcasts into a readable scrolling status.
Repeat the isolated upload procedure for elab_esp32s3. Reinstall unpowered, then power using the established panel supply. Wait startup plus a broadcast. Test every button against the outside box and website.
Expected: all upper-case, full-size (4× classic 5×7 glyph, 28 lit rows where glyph uses 7 rows), scrolling with no long blank pause, brightness 60/255, one pixel per 50 ms (~20 px/s). The two trailing spaces form the gap between repeats. No valid packet for 35 seconds produces gray NO SIGNAL. Receiving again restores the state.
Change settings only in Config.h; text/color in StatusProtocol.cpp. Build before each upload.

## 6. Optional command line
In a PlatformIO terminal, from the firmware folder:
    pio run -e receiver_test
    pio run -e receiver_test -t upload
    pio device monitor -e receiver_test
    pio run -e matrix_test
    pio run -e elab_esp32s3
    pio run -e elab_esp32s3 -t upload

## 7. Troubleshooting
| Problem | Check |
|---|---|
| CreateProcess error | Short core_dir C:/pio; close IDE and rebuild; verify toolchain installation |
| COM11 missing | Isolate board, data cable, BOOT/RESET, Device Manager; don't confuse Bluetooth ports |
| Native USB disappears after boot | Expected possible GPIO20 conflict after matrix init |
| Nothing displayed | Correct env (not receiver_test), 20 s delay, panel power, ribbon input direction, orientation, pins |
| Wrong status | Sender mapping is 1 CLOSED, 2 OPEN, 3 BRB, not Pi's local numbering |
| Status slow | Broadcast ~10 s; website query/network can add delay |
| NO SIGNAL | Channel 1, sender running, radio range, compatible packet; radio-only test |
| Garbled or dim | Original power supply, proper ground, orientation, pin map, brightness; do not randomly rewire |
