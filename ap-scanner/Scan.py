import serial

s = serial.Serial('COM3', 115200, timeout=10)

while True:
    raw = s.readline()
    if not raw:
        print("No data - press the EN/RST button and run the script again.")
        break
    line = raw.decode('latin-1').strip()
    if line:
        print(line)
    if line == 'SCAN:DONE':
        break

s.close()
