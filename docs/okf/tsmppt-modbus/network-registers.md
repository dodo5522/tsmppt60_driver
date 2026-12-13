---
type: Reference
title: Active Network Registers
description: Active Ethernet settings and identification
tags: [tristar, modbus, network]
sources:
  - id: tsmppt-v10.2
    resource: https://www.archcape.com/radio/acrepeater/manuals/TSMPPT.APP.Modbus.EN.10.2.pdf
    title: TriStar MPPT MODBUS Specification V10.2
---

# Active network registers

PDF pages 4–5 list these active registers under Read Holding Registers
(`0x03`) and Read Input Registers (`0x04`). The source supplies PDU addresses
only and gives no numeric scaling. Page 26 explicitly marks the MAC address
registers as read-only. For packed fields, the byte indices below are in source
order, such as `[1][0]`. The table gives no example of display order for IP
addresses, MAC addresses, or ASCII strings.

| PDU | Source variable or content | Format |
|---|---|---|
| `0x1000` | `ProcessorB_Version` | Processor B firmware version, encoding unspecified |
| `0x1001`–`0x100E` | Reserved | |
| `0x100F`–`0x1010` | `IPAddrByte` | `[1][0]`, `[3][2]` |
| `0x1011`–`0x1012` | `SubNetMask` | `[1][0]`, `[3][2]` |
| `0x1013`–`0x1014` | `Gateway` | `[1][0]`, `[3][2]` |
| `0x1015`–`0x1016` | `PrimaryDNS` | `[1][0]`, `[3][2]` |
| `0x1017`–`0x1018` | `SecondaryDNS` | `[1][0]`, `[3][2]` |
| `0x1019`–`0x101C` | Reserved | |
| `0x101D`–`0x1024` | `ControllerID` | 16-byte ASCII field with a zero terminator |
| `0x1025` | `NetFlags` | `0x4000` means DHCP enabled, `0x0000` disabled |
| `0x1026`–`0x1028` | `MACAddress` | `[1][0]`, `[3][2]`, `[5][4]` |
| `0x1029`–`0x1030` | NetBIOS Name | 16-byte ASCII field with a zero terminator |

The V04 revision history on page 26 gives `0x1517` for `NetFlags`, while the
active table on page 5 gives `0x1025`. The history gives no access details for
the earlier address. See [communication](communication.md#tcp) for defaults.

## Device identification

Page 7 lists Basic Device Identification stream access (ID code `0x01`) as
the only supported form of function `0x2B`, subcode `0x0E`.

| Object ID | Name | Typical value or interpretation |
|---|---|---|
| `0x00` | VendorName | `Morningstar Corp.` |
| `0x01` | Product Code | `TS-MPPT-45` or `TS-MPPT-60` |
| `0x02` | MajorMinorRevision | `v01.01.01`, with hardware major and minor followed by software revision |

The [EEPROM identity fields](eeprom-settings.md#read-only-identity) provide
the serial number, model flag, and hardware revision through register reads.
