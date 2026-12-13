---
type: Reference
title: TriStar MPPT Scaling and Word Order
description: Rules for converting Modbus register values to physical values
tags: [modbus, scaling, endian, registers]
sources:
  - id: tsmppt-v10.2
    resource: https://www.archcape.com/radio/acrepeater/manuals/TSMPPT.APP.Modbus.EN.10.2.pdf
    title: TriStar MPPT MODBUS Specification V10.2
---

# Scaling

## V_PU and I_PU

`V_PU` is built from RAM `0x0000` (HI) and `0x0001` (LO). `I_PU` is built from RAM
`0x0002` (HI) and `0x0003` (LO).

```text
Vscaling = V_PU_hi + V_PU_lo / 2^16
Iscaling = I_PU_hi + I_PU_lo / 2^16
```

On page 8, `V_PU_hi = 0x004E` and `V_PU_lo = 0x03A6` give
`78 + 934 / 65536 ≈ 78.01425`. Page 3 gives amps for the whole term of
`I_PU`, whereas the page 8 definition prints volts for the current scale.
The example on page 25 calls the voltage components bytes, but demonstrates
16-bit register words and a denominator of 2^16 for the fractional term.

Most voltage values use `raw * Vscaling / 2^15` and most current values
use `raw * Iscaling / 2^15`. The array percent-of-Voc settings use
`raw * 100 / 2^16`. Power values generally use
`raw * Vscaling * Iscaling / 2^17`. The
[RAM](ram-registers.md#core-measurements) and
[EEPROM tables](eeprom-settings.md) identify values with other factors.

## Signedness

The RAM and EEPROM tables on PDF pages 3–6 have a `Signed` column. Page 26
records its addition in revision V08. A check mark explicitly identifies
a signed value. Examples include the voltage and current measurements at
`0x0018`–`0x001D`, slow measurements and extrema at `0x0026`–`0x0029`, and
target voltage at `0x0033`.

The hourmeter (`0x002A`/`0x002B`), alarm bitfield (`0x002E`/`0x002F`), and
charge-Ah counters (`0x0034`-`0x0037`) have blank `Signed` cells. Reading these
as unsigned combined values is an interpretation. The PDF has no legend
defining a blank cell. Register count alone does not determine signedness.

`registers.json` preserves the evidence in `signed_column` (`checked` or `blank`)
and identifies the printed PDF page with `source_page`. Checked entries also have
`signed: true`. An omitted `signed` field alone is not evidence of unsigned data;
consult `signed_column` and the source. This distinction also applies to one-word
power values, whose `Signed` cells are blank on page 4.

For a 16-bit two's-complement interpretation, boundary examples are
`0x0000 -> 0`, `0x7FFF -> 32767`, `0x8000 -> -32768`, and `0xFFFF -> -1`.
For an unsigned two-word value, `HI=0xFFFF`, `LO=0xFFFF` combines to
`4294967295`. These examples illustrate encoding boundaries. The individual
register definitions give any stated measurement range or sentinel value.

## Multi-word values

The specification's page-25 example uses LO `0x002A` and HI `0x002B`:

```text
value = (HI << 16) | LO
```

Pages 3 and 11 list `0x002A` as HI and `0x002B` as LO. See the
[hourmeter discrepancy](ram-registers.md#hourmeter-word-order).

The charge-Ah pairs at `0x0034`/`0x0035` and `0x0036`/`0x0037` are HI/LO
in the page-4 table. Combine the words first, then multiply the combined value by
`0.1` to obtain Ah. Their descriptions are on page 14. Each kWh counter
at `0x0038` and `0x0039` is a separate one-word value.

The page-25 hourmeter example combines `HI=0x0022` and `LO=0x13D8` into
`0x002213D8` (2,233,304 hours). Its top bit is clear, so the example cannot
establish signed versus unsigned behavior at the 32-bit boundary.

## Example

With `V_PU_hi=0x007B`, `V_PU_lo=0xE041`, and battery raw=`0x0DB0`,
`Vscaling=123.876` and the battery voltage is approximately 13.25 V.
