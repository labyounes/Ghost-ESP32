# Ghost — ESP32 WiFi Toolkit

Custom ESP32 firmware for WiFi research and security testing, built with ESP-IDF.
Currently includes a WiFi access point scanner, with more modules planned.

Step by step tutorial for the scanner, with all the code explained: [embeddedhubdiy.com](https://embeddedhubdiy.com/blog/ghost-esp32-wifi-scanner/)

## Modules

| Folder | Description |
|---|---|
| `ap-scanner/` | Scan nearby WiFi access points over UART |

---

## Hardware

NodeMCU ESP32-WROOM-32 (38-pin)

---

## Communication

Scan results arrive over **USB** — no external wiring needed. The NodeMCU has a built-in USB-to-UART chip (CP2102) that handles the connection transparently. Just plug in the USB cable and run the Python script.

The firmware uses two separate UARTs:

| Port | Pins | Used for |
|---|---|---|
| UART0 | TX0 / RX0, also wired to USB | Scan results (`printf`), output only |
| UART2 | GPIO17 (TX) / GPIO16 (RX) | Scan results and incoming commands |

Both run at 115200 baud.

> **Note for extension:** To control Ghost from external hardware (e.g. Flipper Zero), connect it to **GPIO16/GPIO17** and share GND. Commands sent over USB or RX0 are ignored, because the firmware only reads commands from UART2.
>
> Tested on: UART0 over USB (NodeMCU ESP32-WROOM-32). The UART2 command path has not been verified on hardware yet.

---

## License

MIT
