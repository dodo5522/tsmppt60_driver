---
type: Reference
title: TriStar MPPT Coils and Commands
description: Coil operations and EEPROM write effects
tags: [tristar, modbus, coils, commands]
sources:
  - id: tsmppt-v10.2
    resource: https://www.archcape.com/radio/acrepeater/manuals/TSMPPT.APP.Modbus.EN.10.2.pdf
    title: TriStar MPPT MODBUS Specification V10.2
---

# Coils and commands

PDF page 7 lists the following entries under Read Coils (`0x01`), Read Discrete
Inputs (`0x02`), and Write Single Coil (`0x05`). It does not give a per-coil
function matrix. Set-only entries always read as zero. Coil writes can change
the charging state, reset counters and diagnostics, or restart the device.

| PDU | Logical | Operation |
|---|---:|---|
| `0x0000` | 1 | Equalize triggered |
| `0x0002` | 3 | Force the charging disconnect state when set to 1 |
| `0x0010` | 17 | Clear resettable Ah (set-only) |
| `0x0011` | 18 | Clear total Ah (set-only) |
| `0x0012` | 19 | Clear resettable kWh (set-only) |
| `0x0013` | 20 | Reset the battery service calendar |
| `0x0014` | 21 | Clear faults |
| `0x0015` | 22 | Clear alarms |
| `0x0016` | 23 | Force EEPROM update (set-only) |
| `0x0018` | 25 | Clear total kWh (set-only) |
| `0x0019` | 26 | Clear `Vb_min` and `Vb_max` (set-only) |
| `0x00F0` | 241 | Test a single phase (test mode only) |
| `0x00FF` | 256 | Reset control |
| `0x1000`–`0x1003` | 4096–4099 | Send a test notification (1–4) |
| `0x10FF` | 4351 | Reset the communications server |

The source explicitly reserves Logical Addresses 2, 4–16, 24, 27–240, and
242–255. It leaves the response timing of `0x00FF` open by asking if the
controller responds before resetting. It gives no further behavior for the
notification commands or communications-server reset. For those commands,
the printed Logical Address equals the numeric PDU address. Earlier rows
use PDU plus one.

## Register writes

Write Single Register (`0x06`) is documented on page 7. Any EEPROM write
sets an EEPROM-changed fault that requires a controller reset. The
controller performs no write verification. See
[EEPROM settings](eeprom-settings.md) for writable and read-only entries and
[RAM registers](ram-registers.md) for volatile controls.
