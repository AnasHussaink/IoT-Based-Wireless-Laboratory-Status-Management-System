# Original firmware and recovery
The private complete archive includes private-originals/original_backup.bin (33,554,432 bytes) and the sender, receiver and Pi source files. This public repository intentionally excludes them. The .bin is raw flash, not original human-readable C++ source; it may contain private credentials, settings and data. Store securely.
SHA256SUMS.txt under private-originals/ records exact supplied bytes.

The original backup command recorded during development (esptool 5.x):
    py -m esptool --chip esp32s3 --port COM11 --baud 460800 --before no-reset read-flash 0 ALL original_backup.bin

For recovery, first verify original backup size and checksum, confirm the exact same board, disconnect panel and isolate the ESP32, close monitor, enter ROM download mode. Use the same esptool version and its write-flash help. The intended full-flash restore is writing the image from address 0x0 while preserving its flash parameters. Example for esptool 5.x (not retested):
    py -m esptool --chip esp32s3 --port COM11 --baud 460800 --before no-reset write-flash --flash-mode keep --flash-size keep --flash-freq keep 0x0 original_backup.bin

Check the installed version's options before proceeding. This overwrites the new firmware and original data partitions, not just the app; do not use on any other board, do not erase separately or force on errors. If tool/stub cannot handle 32 MB correctly, stop and consult the official tool documentation; do not assume recovery has succeeded. After verified restore, disconnect USB, reinstall unpowered and verify original behavior. Never change the Pi or ESP8266 firmware as part of this restore.
