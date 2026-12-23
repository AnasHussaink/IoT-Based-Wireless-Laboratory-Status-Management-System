# Release notes
## v1.0.2 (2026-12-23)
- Added the demonstration video, an animated preview and photos of the real system.
- Added a cover image to the video and the README.
- Updated the README around the video. The firmware is unchanged.

## v1.0.1 (2026-12-22)
- Fixed a compile error: Arduino's binary.h defines B1 as a macro, so pin constants now use a Pin prefix (PinB1). Pin numbers are unchanged.
- All three ESP32-S3 environments now compile. Tested by the project team on the real sign and working.
- Pinned Adafruit GFX to 2.0.1, the version used for that build.
- Reorganized into firmware, hardware and docs folders.

## v1.0 (2026-12-21)
- Reconstructed and modularized the successful scrolling status firmware.
- Retained known HUB75 pin map, channel 1, 50 ms scroll timing, 4× text, brightness 60/255 and 20 s setup delay.
- Added safe-length explicit little-endian decoder, one-slot queue, timeout, receiver and matrix test profiles.
- Added documentation, editable graphics, native unit tests and private recovery archive.
- New modular target build/physical acceptance and recovery restore still pending.
