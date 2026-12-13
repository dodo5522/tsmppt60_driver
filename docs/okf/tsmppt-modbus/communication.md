---
type: Reference
title: TriStar MPPT Modbus Communication
description: RTU, TCP, supported function codes, and address conventions
tags: [modbus, rtu, tcp, communication]
sources:
  - id: tsmppt-v10.2
    resource: https://www.archcape.com/radio/acrepeater/manuals/TSMPPT.APP.Modbus.EN.10.2.pdf
    title: TriStar MPPT MODBUS Specification V10.2
---

# Communication

## Serial

The serial interfaces use Modbus RTU over RS-232 or EIA-485 (PDF page 2).

| Parameter | Value |
|---|---|
| Baud rate | 9600 bps |
| Parity | None |
| Data bits | 8 |
| Stop bits | Receives 1 or 2 and sends 2 for extra padding |
| Flow control | None |

## TCP

PDF page 2 lists Modbus TCP over Ethernet for the TS-MPPT-60 only.

| Parameter | Default or DHCP fallback |
|---|---|
| DHCP | Enabled by default |
| Modbus TCP port | 502 |
| Modbus ID | 1 |
| NetBIOS name | `tsmppt` followed by the serial number, with no spaces |
| LiveView URL | `http://tsmpptXXXXXXX`, with the serial number in place of `XXXXXXX` |
| Fallback IP address | `192.168.1.253` |
| Fallback gateway, primary DNS, secondary DNS | `192.168.1.1` for all three |
| Fallback subnet mask | `255.255.255.0` |

V10.2 says the controller closes the TCP socket after each Modbus response
and marks a change to this behavior as pending. See the
[active network settings](network-registers.md) and the
[persistent TCP settings](eeprom-settings.md#tcp-settings).

## Supported functions

| Function | Operation | PDF pages |
|---|---|---|
| `0x01` | Read Coils | 7 |
| `0x02` | Read Discrete Inputs | 7 |
| `0x03` | Read Holding Registers | 3–6 |
| `0x04` | Read Input Registers | 3–6 |
| `0x05` | Write Single Coil | 7 |
| `0x06` | Write Single Register | 7 |
| `0x2B`, subcode `0x0E` | Read Device Identification | 7 |

Use the 16-bit PDU address in the Modbus request. Logical Address is a separate
source-table column and is typically one greater than the PDU address. The
tables contain exceptions and omissions. See [coils](coils.md),
[EEPROM charge settings](eeprom-settings.md#charge-settings), and
[active network registers](network-registers.md). Device Identification
supports only Basic Device Identification stream access (ID code `0x01`).
