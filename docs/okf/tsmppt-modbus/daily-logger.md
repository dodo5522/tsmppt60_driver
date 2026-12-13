---
type: Reference
title: TriStar MPPT Daily Logger
description: Current-day measurements, events, and timing
tags: [tristar, modbus, logger]
---

# Daily logger

PDF pages 4 and 15–17 describe today's RAM values under Read Holding
Registers (0x03) and Read Input Registers (0x04). The logical address in
this table is PDU + 1. The scale factors are defined in [scaling](scaling.md).
Here `n` is the raw register value. A checked Signed cell explicitly marks
signed data. V10.2 gives no legend for blank cells.

| PDU | Logical | Variable | Value | Unit and scale or range | Signed cell |
|---|---:|---|---|---|---|
| `0x0040` | 65 | `vb_min_daily` | Minimum battery voltage | V, n × Vscaling / 2^15 | checked |
| `0x0041` | 66 | `vb_max_daily` | Maximum battery voltage | V, n × Vscaling / 2^15 | checked |
| `0x0042` | 67 | `va_max_daily` | Maximum input voltage | V, n × Vscaling / 2^15 | checked |
| `0x0043` | 68 | `Ahc_daily` | Total charge | Ah, n × 0.1 | blank |
| `0x0044` | 69 | `whc_daily` | Total energy | Wh, see source details below | blank |
| `0x0045` | 70 | `flags_daily` | Event flags | Bitfield | blank |
| `0x0046` | 71 | `Pout_max_daily` | Maximum power delivered to the battery | W, n × Vscaling × Iscaling / 2^17 | blank |
| `0x0047` | 72 | `Tb_min_daily` | Minimum battery temperature | °C, −127 to +127 | checked |
| `0x0048` | 73 | `Tb_max_daily` | Maximum battery temperature | °C, −127 to +127 | checked |
| `0x0049` | 74 | `fault_daily` | Faults | Bitfield | blank |
| `0x004A` | 75 | — | Reserved | — | — |
| `0x004B`/`0x004C` | 76/77 | `alarm_daily HI`/`alarm_daily LO` | Alarms, HI/LO | Bitfield | blank |
| `0x004D` | 78 | `time_ab_daily` | Absorption time | Seconds | blank |
| `0x004E` | 79 | `time_eq_daily` | Equalization time | Seconds | blank |
| `0x004F` | 80 | `time_fl_daily` | Float time | Seconds | blank |

Event flags are sticky: bit 0 reset detected, 1 equalization triggered, 2 entered
float, 3 an alarm occurred, and 4 a fault occurred. Daily fault and alarm bits
are sticky and use the same bit positions as the current
[faults and alarms](faults-alarms.md). The three stage timers are cumulative
and reset at night.

## Timing and source discrepancies

- Page 15 says daily measurements are stored at the end of the charging
  day. Several entries describe record creation a number of hours after
  NIGHT, without giving that number. The Wh entry places record creation
  at dawn the next day. V10.2 provides addresses for today's live values
  and describes record storage without specifying a Modbus layout or read
  operation for historical daily records.
- Page 4 leaves the scaling factor for `whc_daily` blank. The V04 history
  on page 26 reports a scaling change from 0.1 to 1. Page 15 says the
  reading advances in 10 Wh increments. Verify firmware behavior before
  treating the stated resolution as a conversion factor.
- The page 4 table and page 15 heading for `0x0042` give array input
  voltage. The page 15 prose says battery voltage.
- Page 16 labels `0x0046`–`0x0048` as bitfields. The page 4 table instead
  specifies scaled watts for `0x0046` and signed °C for `0x0047`–`0x0048`.
