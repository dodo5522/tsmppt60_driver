---
type: Reference
title: TriStar MPPT RAM Registers
description: Measurement, status, MPPT, daily logger, and volatile control registers
tags: [tristar, modbus, ram, registers]
sources:
  - id: tsmppt-v10.2
    resource: https://www.archcape.com/radio/acrepeater/manuals/TSMPPT.APP.Modbus.EN.10.2.pdf
    title: TriStar MPPT MODBUS Specification V10.2
---

# RAM registers

V10.2 groups RAM under Read Holding Registers (0x03) and Read Input Registers
(0x04) on pages 3–4 and describes its continuously updated values on pages
8–17. The measurement, status, and counter tables below describe reads. See
[volatile control](#volatile-control) for registers with documented writes,
[daily logger](daily-logger.md) for today's values, and
[active network settings](network-registers.md) for network RAM.

In the tables, `n` is the raw register value and `V_PU` and `I_PU` refer to the
combined scale factors. A checked Signed cell explicitly marks signed data.
See [scaling](scaling.md#signedness) for the interpretation of a blank cell and
[registers.json](registers.json) for selected machine-readable rows.

## Scaling words and software version

| PDU | Logical | Variable | Unit and encoding | Signed cell |
|---:|---:|---|---|---|
| `0x0000` | 1 | `V_PU hi` | V, whole term | blank |
| `0x0001` | 2 | `V_PU lo` | Fractional term, divided by 2^16 | blank |
| `0x0002` | 3 | `I_PU hi` | A, whole term | blank |
| `0x0003` | 4 | `I_PU lo` | Fractional term, divided by 2^16 | blank |
| `0x0004` | 5 | `ver_sw` | Controller firmware version, BCD | blank |

Page 8 shows that version 12 is encoded as `0x0012` and identifies the web
interface as the place to view the network software version. The V03 history
on page 26 mentions `sw_ver` at `0x0005`. The V10.2 table and description
agree on `0x0004`. The page 3 table labels PDU `0x0005`–`0x0017` reserved
but prints only Logical Addresses 6–9 for that range.

## Core measurements

| PDU | Logical | Variable | Measurement | Unit and scale or range | Signed cell |
|---:|---:|---|---|---|---|
| `0x0018` | 25 | `adc_vb_f_med` | Filtered battery regulation voltage | V, n × V_PU / 2^15 | checked |
| `0x0019` | 26 | `adc_vbterm_f` | Filtered battery terminal voltage | V, n × V_PU / 2^15 | checked |
| `0x001A` | 27 | `adc_vbs_f` | Filtered battery sense voltage | V, n × V_PU / 2^15 | checked |
| `0x001B` | 28 | `adc_va_f` | Filtered solar input terminal voltage | V, n × V_PU / 2^15 | checked |
| `0x001C` | 29 | `adc_ib_f_shadow` | Filtered battery charge current | A, n × I_PU / 2^15 | checked |
| `0x001D` | 30 | `adc_ia_f_shadow` | Filtered solar input current | A, n × I_PU / 2^15 | checked |
| `0x001E` | 31 | `adc_p12_f` | Filtered 12 V supply | V, n × 18.612 / 2^15 | checked |
| `0x001F` | 32 | `adc_p3_f` | Filtered 3 V supply | V, 6.6 / 2^15 as printed | checked |
| `0x0020` | 33 | `adc_pmeter_f` | Filtered MeterBus supply | V, n × 18.612 / 2^15 | checked |
| `0x0021` | 34 | `adc_p18_f` | Filtered 1.8 V supply | V, n × 3 / 2^15 | checked |
| `0x0022` | 35 | `adc_v_ref` | External reference voltage | V, n × 3 / 2^15 | checked |
| `0x0023` | 36 | `T_hs` | Heatsink temperature | °C, −127 to +127 | checked |
| `0x0024` | 37 | `T_rts` | Remote temperature sensor | °C, −127 to +127, `0x80` means disconnected | checked |
| `0x0025` | 38 | `T_batt` | Battery regulation temperature | °C, −127 to +127 | checked |

- The filtered regulation voltage follows the battery sense connections when
  valid and otherwise follows the battery power terminals. The controller
  measures battery charge current with its onboard shunts. The solar input
  current measurement can differ from actual current by ±20% because it
  lacks precision shunt measurement (page 9).
- Page 3 leaves the filtered ADC time constants unspecified with
  `τ ≈ ?s`. The `0x001F` formula has no `n` term in print. Verify the 3 V
  supply scaling before interpreting the register.
- Page 10 refers to a SunSaver MPPT in the heatsink description. The V10.2
  TriStar RAM table lists the heatsink reading at the same address. Battery
  temperature uses the ambient sensor or the optional RTS when connected.
  Page 3 lists the RTS sentinel as `0x80` without stating how it is extended
  in the register word.

## Status and charging

| PDU | Logical | Variable | Measurement or state | Unit and scale | Signed cell |
|---:|---:|---|---|---|---|
| `0x0026` | 39 | `adc_vb_f_1m` | Slow filtered battery voltage | V, n × V_PU / 2^15 | checked |
| `0x0027` | 40 | `adc_ib_f_1m` | Slow filtered charging current | A, n × I_PU / 2^15 | checked |
| `0x0028` | 41 | `vb_min` | Minimum battery voltage | V, n × V_PU / 2^15 | checked |
| `0x0029` | 42 | `vb_max` | Maximum battery voltage | V, n × V_PU / 2^15 | checked |
| `0x002A`/`0x002B` | 43/44 | `hourmeter_HI`/`hourmeter_LO` | Total operating time, HI/LO as listed on pages 3 and 11 | h, combined word value | blank |
| `0x002C` | 45 | `fault.all` | Current faults | Bitfield | blank |
| `0x002E`/`0x002F` | 47/48 | `alarm_HI`/`alarm_LO` | Current alarms, HI/LO | Bitfield | blank |
| `0x0030` | 49 | `dip.all` | DIP switch positions | Bitfield | blank |
| `0x0031` | 50 | `led.state` | LED state | Unscaled code | blank |
| `0x0032` | 51 | `charge_state` | Charge state | Unscaled code | blank |
| `0x0033` | 52 | `vb_ref` | Target regulation voltage | V, n × V_PU / 2^15 | checked |
| `0x0034`/`0x0035` | 53/54 | `Ahc_r HI`/`Ahc_r LO` | Resettable charge counter, HI/LO | Ah, combine before multiplying by 0.1 | blank |
| `0x0036`/`0x0037` | 55/56 | `Ahc_t HI`/`Ahc_t LO` | Total charge counter, HI/LO | Ah, combine before multiplying by 0.1 | blank |
| `0x0038` | 57 | `kwhc_r` | Resettable energy counter | kWh, one word, no factor specified | blank |
| `0x0039` | 58 | `kwhc_t` | Total energy counter | kWh, one word, no factor specified | blank |
| `0x003A` | 59 | `power_out_shadow` | Output power to the battery | W, n × V_PU × I_PU / 2^17 | blank |
| `0x003B` | 60 | `power_in_shadow` | Input power from the array | W, n × V_PU × I_PU / 2^17 | blank |
| `0x003C` | 61 | `sweep_Pin_max` | Maximum array power from the last sweep | W, n × V_PU × I_PU / 2^17 | blank |
| `0x003D` | 62 | `sweep_vmp` | Array maximum-power voltage from the last sweep | V, n × V_PU / 2^15 | checked |
| `0x003E` | 63 | `sweep_voc` | Array open-circuit voltage from the last sweep | V, n × V_PU / 2^15 | checked |

- The slow voltage and current have a filter time constant of approximately
  one minute. The long-term battery extrema reset when resettable Ah is
  cleared. The coil table also lists a dedicated extrema clear at `0x0019`.
- Pages 11–12 define the [fault and alarm bits](faults-alarms.md). DIP
  switch 1 is bit 0.
- The target voltage varies with the charge stage and is temperature
  compensated. Input power may inherit significant error from the solar
  input current measurement (page 14).
- Page 14 calls `Ahc_t` the total cumulative counter, but repeats the
  resettable counter's description of counting since the last Ah reset.
  The table distinguishes the two counters. Page 7 lists separate
  [clear coils](coils.md) for each counter.
- Page 4 leaves the units cells blank or dashed for both energy counters.
  Page 14 specifies kWh and describes the resettable counter as counting
  since the last Ah/kWh reset and the total counter as cumulative. Its
  descriptions give no numeric scaling or resolution.

### Hourmeter word order

Pages 3 and 11 list `0x002A` as HI and `0x002B` as LO. The worked
example on page 25 reverses those roles. The table and the machine-readable
entries follow pages 3 and 11. Verify the order on the target firmware or
hardware before relying on the combined counter.

## State values

The LED and charge states are read-only values. Page 13 lists these LED
codes for `0x0031` (Logical Address 50).

| Code | LED state |
|---:|---|
| 0 | `LED_START` |
| 1 | `LED_START2` |
| 2 | `LED_BRANCH` |
| 3 | Fast green blink |
| 4 | Slow green blink |
| 5 | Green blink at 1 Hz |
| 6 | Green |
| 7 | Undefined |
| 8 | Yellow |
| 9 | Undefined |
| 10 | Red blink |
| 11 | Red |
| 12 | R-Y-G error |
| 13 | R/Y-G error |
| 14 | R/G-Y error |
| 15 | R-Y error (HTD) |
| 16 | R-G error (HVD) |
| 17 | R/Y-G/Y error |
| 18 | G/Y/R error |
| 19 | G/Y/R twice |

### Charge state codes

Page 13 lists these charge states for `0x0032` (Logical Address 51).

| Code | Charge state |
|---:|---|
| 0 | START |
| 1 | NIGHT_CHECK |
| 2 | DISCONNECT |
| 3 | NIGHT |
| 4 | FAULT |
| 5 | MPPT |
| 6 | ABSORPTION |
| 7 | FLOAT |
| 8 | EQUALIZE |
| 9 | SLAVE |

## Volatile control

Page 4 lists these registers under the RAM read functions. Page 17 documents
their writes. Treat each as an explicit control operation because writing
changes the behavior of a live charger.

| PDU | Logical | Variable | Unit and scale | Signed cell |
|---:|---:|---|---|---|
| `0x0059` | 90 | `vb_ref_slave` | V, n × V_PU / 2^15 | checked |
| `0x005A` | 91 | `va_ref_fixed` | V, n × V_PU / 2^15 | checked |
| `0x005B` | 92 | `va_ref_fixed_pct` | %, n × 100 / 2^16 | blank |

- A nonzero `0x0059` overrides battery regulation and forces SLAVE state.
  The override requires refresh at intervals of at most 60 seconds to
  avoid a fault. Page 17 states that a write after timeout clears that
  state and resumes operation.
- A nonzero `0x005A` takes precedence and stops MPPT sweeping and tracking
  to hold a fixed array voltage. It can be adjusted during operation.
- A nonzero `0x005B` takes effect if `0x005A` is zero. It stops MPPT
  sweeping and tracking and sets the target as a percentage of array
  open-circuit voltage. The target adjusts at periodic Voc checks, so a
  change in the percentage waits for the next check.
- The two array controls require processor A firmware V09 or later. At
  startup they take their initial settings from `0xE020` and `0xE021`,
  respectively. See [EEPROM settings](eeprom-settings.md).
