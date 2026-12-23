# Hardware and logical wiring

## Bill of materials (as built)
- ESP32-S3 development board with ESP32-S3-WROOM-2 module; working boot reports 32 MiB flash, 8 MiB PSRAM.
- Two 64 × 32 RGB HUB75-D LED panels, chained horizontally (128 × 32 total).
- Custom perfboard adapter with two TI SN74ALS241AN octal buffers, headers, ribbon connector, screw terminal and bulk capacitor(s).
- Original regulated panel power supply, ribbon and power harnesses.
- Raspberry Pi button controller, ESP8266 sender and outside status box (ESP8266 receiver with APA102 LEDs).
- Optional multimeter for unpowered continuity checks.

## Authoritative pin mapping
Taken from the **original firmware boot log**, which initialized the working HUB75 display. Earlier continuity notes disagreed; do not replace these known-good software definitions with guesses.

| HUB75 signal | GPIO | Purpose |
|---|---:|---|
| R1 | 39 | Upper half red |
| G1 | 13 | Upper half green |
| B1 | 48 | Upper half blue |
| R2 | 47 | Lower half red |
| G2 | 14 | Lower half green |
| B2 | 21 | Lower half blue |
| A | 40 | Row address bit 0 |
| B | 11 | Row address bit 1 |
| C | 41 | Row address bit 2 |
| D | 12 | Row address bit 3 |
| E | -1 | Not used |
| LAT | 20 | Latch shifted data |
| OE | 1 | Output enable |
| CLK | 42 | Shift clock |
| GND | Common | Reference |

See the [wiring diagram](diagrams/SVG/02_HUB75_Hardware_Wiring.svg) and [wiring.csv](wiring.csv). These are **functional wiring diagrams**, not manufacturing schematics. The SN74ALS241AN per-pin netlist, precise enables and ground/power routing have not been independently traced; the adapter is already working and remains unchanged. Do not use the figures to fabricate a copy without tracing those pins and confirming supply compatibility.

## Safe verification
- Power off, unplug USB and supply and disconnect ribbon before continuity work. Allow capacitors to discharge and verify near-zero voltage first.
- A buffer input is not a direct wire to its output, so absence of continuity across the chip is not proof of a fault.
- Verify panel connector labeling and input/output arrows, and keep the original ribbon orientation.
- Use the verified regulated supply; verify the panel's voltage rating (typically 5 V) and current capacity from its label/specification. No panel power via GPIO or laptop USB.
- GPIO20 doubles as native USB D+ on this S3. Do not run full matrix with an attached native USB cable unless hardware isolation and pin conflict have been addressed. GPIO19/20 are not available for extra functions while native USB and matrix share the board.
