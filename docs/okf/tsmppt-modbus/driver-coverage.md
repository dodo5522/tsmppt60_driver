---
type: Reference
title: Driver Implementation Coverage
description: Mapping of current driver behavior to the V10.2 specification
tags: [tristar, driver, coverage]
---

# Driver implementation coverage

This inventory covers `tsmppt60-driver` 1.0.2 with the charge state names
introduced by PR #79 (baseline `2ea8ead`). Group names and result labels come
from [the controller classes](../../../src/tsmppt60_driver/controller/) and
[RegisterMap](../../../src/tsmppt60_driver/hal/register/_map.py).
The register operations in this inventory are reads.

`n` is a decoded word or word pair. `V_PU` and `I_PU` are the voltage and
current scales read from the device. The Signed column below records the
specification's markings. See [scaling and signedness](scaling.md#signedness)
for the interpretation of blank cells and the difference from driver behavior.

| PDU | Logical | Driver group and label or use | V10.2 Signed cell | Conversion and unit | PDF pages and OKF |
|---|---:|---|---|---|---|
| `0x0000`–`0x0001` | 1–2 | Internal voltage scale | blank | HI + LO / 2^16, V | 3, 8, 25 · [Scaling](scaling.md) |
| `0x0002`–`0x0003` | 3–4 | Internal current scale | blank | HI + LO / 2^16, A per table | 3, 8 · [Scaling](scaling.md) |
| `0x0004` | 5 | Software Version, defined in RegisterMap only | blank | BCD in V10.2 | 3, 8 · [RAM](ram-registers.md) |
| `0x001B` | 28 | SolarArray · Array Voltage | checked | n × V_PU / 2^15, V | 3, 9 · [RAM](ram-registers.md) |
| `0x001D` | 30 | SolarArray · Array Current | checked | n × I_PU / 2^15, A | 3, 9 · [RAM](ram-registers.md) |
| `0x0023` | 36 | ChargeController · Heat Sink Temperature | checked | unscaled, °C | 3, 10 · [RAM](ram-registers.md) |
| `0x0025` | 38 | Battery · Battery Temperature | checked | unscaled, °C | 3, 10 · [RAM](ram-registers.md) |
| `0x0026` | 39 | Battery · Battery Voltage, slow filtered | checked | n × V_PU / 2^15, V | 3, 10–11 · [RAM](ram-registers.md) |
| `0x0027` | 40 | Battery · Charge Current, slow filtered | checked | n × I_PU / 2^15, A | 3, 11 · [RAM](ram-registers.md) |
| `0x0031` | 50 | ChargeController · LED State | blank | unscaled state code | 3, 12–13 · [State values](ram-registers.md#state-values) |
| `0x0032` | 51 | ChargeController · Charge State | blank | unscaled state code | 3, 13 · [Charge state codes](ram-registers.md#charge-state-codes) |
| `0x0033` | 52 | Battery · Target Voltage | checked | n × V_PU / 2^15, V | 3, 14 · [RAM](ram-registers.md) |
| `0x0034`–`0x0035` | 53–54 | ChargeController · Amp Hours, resettable | blank | HI then LO, combined n × 0.1, Ah | 4, 14 · [Scaling](scaling.md#multi-word-values) |
| `0x0038` | 57 | ChargeController · Kilowatt Hours, resettable | blank | one word in kWh, no factor specified in V10.2 | 4, 14 · [RAM](ram-registers.md) |
| `0x003A` | 59 | Battery · Output Power | blank | n × V_PU × I_PU / 2^17, W | 4, 14 · [RAM](ram-registers.md) |
| `0x003C` | 61 | SolarArray · Sweep Pmax | blank | n × V_PU × I_PU / 2^17, W | 4, 14 · [RAM](ram-registers.md) |
| `0x003D` | 62 | SolarArray · Sweep Vmp | checked | n × V_PU / 2^15, V | 4, 15 · [RAM](ram-registers.md) |
| `0x003E` | 63 | SolarArray · Sweep Voc | checked | n × V_PU / 2^15, V | 4, 15 · [RAM](ram-registers.md) |

## Communication and decoding

- The [HTTP reader](../../../src/tsmppt60_driver/hal/mod_bus/_base.py) sends
  GET requests to `/MBCSV.cgi` with `ID=1` and `F=4`. It passes the zero-based
  PDU address and word count as high/low query fields and combines returned
  byte pairs high byte first. See [Communication](communication.md) and PDF
  pages 2–3 for the default ID, PDU addressing, and function `0x04`.
  V10.2 describes native Modbus over serial and TCP. It does not specify the
  CGI query fields, CSV response, timeout, or retry behavior.
- Port 80 is the LiveView HTTP default (PDF page 18). The driver allows an HTTP
  port override, fixes the unit ID at 1, and uses a five-second timeout by
  default. It makes up to three attempts for non-200 HTTP responses.
- Each controller group's [ModBus reader](../../../src/tsmppt60_driver/hal/mod_bus/_mod_regular.py)
  loads the two scaling pairs at initialization. Each selected measurement is
  read separately. The reader converts each one-word measurement as signed
  16-bit, combines a two-word measurement as unsigned HI then LO, and rounds
  the result to two decimal places. It leaves the temperature, state codes,
  and kWh at their decoded magnitudes. There is no BCD conversion or public
  read path for the defined Software Version register.
- `Charge State` includes the original code and a display `name`. Codes 0–9
  map in order to `Start`, `Night Check`, `Disconnect`, `Night`, `Fault`,
  `MPPT`, `Absorption`, `Float`, `Equalize`, and `Slave`. Other codes receive
  `Unknown`. `LED State` remains numeric. Both report the driver unit label
  `Numbers` for dimensionless codes.
- `TsMppt60.get()` sets `measured_at` from the host's UTC clock once at the start
  of the call, before reading the selected groups. V10.2 assigns no timestamp
  register to these measurements. This API field gives the start of a series
  of reads; the reads can span different instants.

## Open interpretation questions

- V10.2 explicitly marks voltage, current and temperature rows as signed. It
  leaves the Signed cells blank for power, kWh and state codes. The driver's
  signed conversion can produce negative numbers for these blank-cell fields
  when bit 15 is set. Confirm firmware behavior before changing the decoder.
  See [signedness](scaling.md#signedness).
- The resettable Ah pair follows the HI/LO sequence in the page 4 table.
  That sequence establishes the order for this pair. The hourmeter has a
  separate conflicting worked example on page 25 and is outside the driver
  inventory. See [multi-word values](scaling.md#multi-word-values).
- The fast array-current reading can differ from the actual input current by
  ±20% (page 9). Page 14 also qualifies the accuracy of input power. See
  [RAM registers](ram-registers.md) for source measurement limitations.
