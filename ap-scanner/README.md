# Ghost — Custom ESP32 WiFi Scanner Firmware

A custom ESP32 firmware for WiFi network scanning built from scratch using ESP-IDF. Prints scan results over USB and accepts text commands on UART2.

---

## Hardware Required

- NodeMCU ESP32-WROOM-32 (38-pin version)
- USB cable (data capable, not charge-only)

---

## Development Environment Setup (Windows)

### 1. Install ESP-IDF

Download and run the ESP-IDF Windows Installer:
- Select **Core** features only
- Select all **Required Tools** (11 tools)
- Install to `C:\esp32`

### 2. Activate ESP-IDF environment

Open CMD (not PowerShell) and run:

```cmd
C:\esp32\v6.0.1\esp-idf\install.bat esp32
C:\esp32\v6.0.1\esp-idf\export.bat
```

> You must run `export.bat` every time you open a new CMD window.

---

## Project Setup

```cmd
cd "your\project\folder"
idf.py create-project ghost
cd ghost
idf.py set-target esp32
```

## Build & Flash

### Build
```cmd
C:\esp32\v6.0.1\esp-idf\export.bat
cd "your\project\folder\ghost"
idf.py build
```

### Flash
```cmd
idf.py -p COM3 flash
```

> **Important:** When `Connecting......` appears, hold the **BOOT** button on the NodeMCU and release it once the flashing starts in the terminal.

---

## Monitor (optional)

You can watch the scan output live directly in the terminal:

```cmd
idf.py -p COM3 monitor
```

Once Ghost boots the scan runs automatically and you will see the networks printed in real time:

![Monitor output](Boot_Ghost.png)

Press **Strg+]** to exit the monitor.

---

## Testing via Python

`Scan.py` reads the automatic scan that runs at boot. Close the monitor first — only one program can use the COM port at a time.

```cmd
pip install pyserial
python Scan.py
```

Example output (network names replaced):

```
Ghost ready.
SCAN:START
Found 14 networks
AP:HomeNetwork,-42,4
AP:Neighbor-1,-44,1
AP:Neighbor-2,-52,6
...
SCAN:DONE
```

To scan again, press **EN/RST** or rerun the script.

---

## UART Protocol

Commands are only read on **UART2** (GPIO16 = RX, GPIO17 = TX, 115200 baud), not over USB.

| Command        | Description               |
|----------------|---------------------------|
| `CMD:SCAN_AP`  | Scan nearby WiFi networks |

| Response          | Description        |
|-------------------|--------------------|
| `GHOST:READY`     | Firmware booted (UART2 only) |
| `SCAN:START`      | Scan started       |
| `AP:SSID,RSSI,CH` | Network found      |
| `SCAN:DONE`       | Scan complete      |
| `ERR:UNKNOWN`     | Unknown command (UART2 only) |


## Roadmap

- [x] UART communication
- [x] WiFi AP scanning


---

## License

MIT
