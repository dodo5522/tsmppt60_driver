---
type: Reference
title: TriStar MPPT EEPROM Settings
description: Persistent TCP settings, charge settings, counters, and controller identity
tags: [tristar, modbus, eeprom, settings]
sources:
  - id: tsmppt-v10.2
    resource: https://www.archcape.com/radio/acrepeater/manuals/TSMPPT.APP.Modbus.EN.10.2.pdf
    title: TriStar MPPT MODBUS Specification V10.2
---

# EEPROM settings

PDF pages 5–6 give the EEPROM register tables under Read Holding Registers
(`0x03`) and Read Input Registers (`0x04`). Page 7 identifies Write Single
Register (`0x06`) for EEPROM settings. The tables below distinguish those
settings from the source's read-only entries. A settings write can change
charging or network behavior and sets the EEPROM-changed fault. The controller
must be reset to clear that fault. See [register writes](coils.md#register-writes).

## TCP settings

The `Signed` column is blank for these entries. Page 5 lists the fields
and ranges, page 18 explains their operation, and page 26 identifies the
VLAN fields as Processor B V8.21 beta.

| PDU | Logical | Source name | Meaning |
|---|---:|---|---|
| `0x151B` | 5404 | `HTTPPort` | Web server port, 1–65535, default 80 |
| `0x151C` | 5405 | `MBIPPort` | Modbus TCP port, 1–65535, default 502 |
| `0x151D` | 5406 | `NetRules` | Bit 0 enables Ethernet-to-EIA-485 bridging. Other bits are reserved. Range 0–1. |
| `0x151E` | 5407 | `SNMPTrapRecPort` | SNMP trap destination port, 1–65535, default 162 |
| `0x151F` | 5408 | Ethernet Power Save Mode | Bit 0 enables Green Ethernet. Off by default. |
| `0x1520` | 5409 | VLAN Enable | Bit 0 enables recognition and sending of VLAN tags. |
| `0x1521` | 5410 | VLAN Parameters | Bits 0–11 are VID (0–4094, 4095 reserved). Bit 12 is CFI (usually 0). Bits 13–15 are PCP priority (0–7). |

When bridging is enabled, Ethernet Modbus requests addressed to other
devices are forwarded to EIA-485. This includes reads and writes. Green
Ethernet powers down the port in the absence of a connection and checks
periodically for a connection. Page 5 labels `0x1522`–`0x1528` and
`0x152B`–`0x1534` reserved and gives no entries for `0x1529`–`0x152A`.

## Charge settings

PDF pages 5–6 and 19–22 provide the following definitions. A dash in the
`Signed` column below represents a blank source cell. See
[scaling and signedness](scaling.md#signedness) for how to interpret blank cells.
`V_PU` and `I_PU` refer to the combined scaling factors.

| PDU | Logical | Source name | Unit | Signed | Scaling or range | Meaning |
|---|---:|---|---|---|---|---|
| `0xE000` | 57345 | `EV_absorp` | V | Checked | `raw × V_PU / 2^15` | Absorption target at 25 °C. The controller tapers current at the target. |
| `0xE001` | 57346 | `EV_float` | V | Checked | `raw × V_PU / 2^15` | Float target at 25 °C, entered after absorption. Zero disables float. |
| `0xE002` | 57347 | `Et_absorp` | s | — | 0–65535 | Absorption time before float |
| `0xE003` | 57348 | `Et_absorp_ext` | s | — | 0–65535 | Extended absorption timing after low battery voltage the previous night |
| `0xE004` | 57349 | `EV_absorp_ext` | V | Checked | `raw × V_PU / 2^15` | Threshold that triggers absorption extension |
| `0xE005` | 57350 | `EV_float_cancel` | V | Checked | `raw × V_PU / 2^15` | Low-voltage threshold that cancels float the following charging cycle |
| `0xE006` | 57351 | `Et_float_exit_cum` | s (table) | — | 0–65535 | Cumulative time below the float target before exiting float |
| `0xE007` | 57352 | `EV_eq` | V | Checked | `raw × V_PU / 2^15` | Equalize setpoint at 25 °C. Zero disables equalization. |
| `0xE008` | 57353 | `Et_eqcalendar` | days | — | 0–255 | Interval between equalization cycles |
| `0xE009` | 57354 | `Et_eq_above` | s | — | 0–65535 | Timeout above PWM regulation voltage during equalization |
| `0xE00A` | 57355 | `Et_eq_reg` | s | — | 0–65535 | Limit on time at the equalization setpoint |
| `0xE00B` | 57356 | `Et_batt_service` | days | — | Unspecified | Days between service reminders |
| `0xE00D` | 57558 (table), 57358 (definition) | `EV_tempcomp` | V (table), V/°C (definition) | — | `raw × V_PU / 2^16` | Magnitude of the temperature compensation coefficient at a 25 °C reference |
| `0xE00E` | 57359 | `EV_hvd` | V | Checked | `raw × V_PU / 2^15` | Battery high-voltage disconnect at 25 °C. Zero disables HVD. |
| `0xE00F` | 57360 | `EV_hvr` | V | Checked | `raw × V_PU / 2^15` | Clears the HVD fault or alarm when voltage drops below this value. |
| `0xE010` | 57361 | `Evb_ref_lim` | V | Checked | `raw × V_PU / 2^15` | Absolute regulation limit without temperature compensation. Zero disables the limit. |
| `0xE011` | 57362 | `ETb_max` | °C | Checked | Unspecified | Upper clamp on temperature compensation |
| `0xE012` | 57363 | `ETb_min` | °C | Checked | Unspecified | Lower clamp per the table and definition heading |
| `0xE015` | 57366 | `EV_soc_g_gy` | V | Checked | `raw × V_PU / 2^15` | LED threshold from green to green/yellow |
| `0xE016` | 57367 | `EV_soc_gy_y` | V | Checked | `raw × V_PU / 2^15` | LED threshold from green/yellow to yellow |
| `0xE017` | 57368 | `EV_soc_y_yr` | V | Checked | `raw × V_PU / 2^15` | LED threshold from yellow to yellow/red |
| `0xE018` | 57369 | `EV_soc_yr_r` | V | Checked | `raw × V_PU / 2^15` | LED threshold from yellow/red to red |
| `0xE019` | 57370 | `Emodbus_id` | — | — | 1–247 | Modbus address |
| `0xE01A` | 57371 | `Emeterbus_id` | — | — | 1–15 | Address on the separate RJ-11 MeterBus network |
| `0xE01D` | 57374 | `EIb_lim` | A | Checked | `raw × I_PU / 2^15` | Maximum battery current. Zero selects the default limit of 60 A. |
| `0xE020` | 57377 | `EVa_ref_fixed_init` | V | Checked | `raw × V_PU / 2^15` | Initial fixed array voltage |
| `0xE021` | 57378 | `EVa_ref_fixed_pct_init` | % | — | `raw × 100 / 2^16` | Initial fixed array voltage as a percentage of open-circuit voltage |

The source marks `0xE00C`, `0xE013`, and `0xE014` unused. The rows between
`0xE01A` and `0xE01D` and between `0xE01D` and `0xE020` are reserved.

The page-20 definition gives the temperature coefficient a negative sign
implicitly and specifies a positive stored magnitude. Its example for a
12 V lead-acid battery is about 0.03 V/°C. HVD also attempts to stop charging
by opening the MOSFETs. The battery service reminder raises an alarm that
can be cleared with the pushbutton, meter, or the [clear alarms coil](coils.md).

The source has the following inconsistencies:

- Page 19 refers to an `Et_float` timer when describing `EV_float`. The
  register table names the absorption timer `Et_absorp` and lists no
  `Et_float` register.
- Page 19 labels `Et_float_exit_cum` in volts. Page 5 specifies seconds and
  the description identifies a timer.
- Page 5 prints Logical Address 57558 and units V for `EV_tempcomp`.
  Page 20 gives 57358, which matches the adjacent addresses, and units V/°C.
- The page-21 description for `ETb_min` says maximum. Its table and
  definition heading identify it as the minimum clamp.

### Fixed array voltage at startup

At startup the controller copies `0xE020` into RAM `0x005A` and
`0xE021` into RAM `0x005B`. With either fixed-voltage mode active, MPPT
sweeping and tracking stop. In percentage mode, periodic open-circuit
voltage (Voc) checks update the target. Page 17 says a non-zero fixed
voltage at `0x005A` overrides the percentage at `0x005B`. Page 22
describes the same priority with the name `Va_ref_fixed_init` but prints
`0xE021`, the address of the percentage field itself. Verify startup
precedence on the target firmware. See [RAM registers](ram-registers.md)
for volatile control.

## Read-only persistent values

PDF pages 6 and 23–24 identify the following read-only EEPROM entries.
`LO/HI` means the lower PDU address contains the low word. See
[multi-word values](scaling.md#multi-word-values) for the separate RAM order.

| PDU | Logical | Source name | Unit | Signed | Meaning and encoding |
|---|---|---|---|---|---|
| `0xE080`/`0xE081` | 57473/57474 | `Ehourmeter_LO`/`Ehourmeter_HI` | h | — | Cumulative operation time. LO/HI, range 0–2^24−1, written every 24 hours. |
| `0xE082`/`0xE083` | 57475/57476 | `EAhc_r_LO`/`EAhc_r_HI` | Ah | — | Resettable charge counter. LO/HI, combined value × 0.1. |
| `0xE084`/`0xE085` | 57477/57478 | `EAhc_t_LO`/`EAhc_t_HI` | Ah | — | Long-term charge counter, also resettable. LO/HI, combined value × 0.1. |
| `0xE086` | 57479 | `EkWhc_r` | kWh | — | Resettable charge counter, one word |
| `0xE087` | 57480 | `EkWhc_t` | kWh | — | Total charge counter, one word |
| `0xE088` | 57481 | `EVb_min` | V | Checked | Minimum battery voltage over 24 hours, written every 24 hours |
| `0xE089` | 57482 | `EVb_max` | V | Checked | Maximum battery voltage over 24 hours, written every 24 hours |
| `0xE08A` | 57483 | `EVa_max` | V | Checked | Maximum array voltage over 24 hours, written every 24 hours |
| `0xE08B` | 57484 | `Etmr_eqcalendar` | days (table) | — | Days since the last equalization |
| `0xE08C` | 57485 | `Etmr_batt_service` | days | — | Days since the last battery service reminder |

The three voltage extrema use `raw × V_PU / 2^15`. Page 24 labels
`0xE08B` in volts, while its table and definition indicate days. Although
the persistent counters are read-only as registers, the
[counter reset coils](coils.md) act on the corresponding counters.

## Read-only identity

The table's `Signed` cells for the identity fields are blank.

| PDU | Logical | Source name | Meaning and encoding |
|---|---|---|---|
| `0xE0C0`–`0xE0C3` | 57537–57540 | `Eserial` | ASCII serial number, low byte before high byte within each word |
| `0xE0CC` | 57548 | `Emodel` | `0` for TS-MPPT-45, `1` for TS-MPPT-60 |
| `0xE0CD` | 57549 | `Ehw_version` | Hardware version, major in the upper byte and minor in the lower byte |

Page 24 decodes `0x3130`, `0x3332`, `0x3534`, `0x3736` as the serial
number `01234567` and `0x0102` as hardware version 1.2.
Both pages 6 and 24 print 57548 and 57549 as the Logical Addresses for model
and hardware version. These equal the numeric PDU addresses of those two
fields, while the serial-number rows use PDU plus one.
