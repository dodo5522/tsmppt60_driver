---
type: Source
title: TriStar MPPT MODBUS Specification V10.2
description: Source metadata and maintenance information for this knowledge bundle
tags: [tristar, modbus, provenance]
---

# Source

| Field | Value |
|---|---|
| Title | TriStar MPPT MODBUS Specification |
| Version | V10.2 |
| Date | 5 December 2011 |
| Publisher | Morningstar Corporation |
| Source PDF | [TriStar MPPT MODBUS Specification V10.2](https://www.archcape.com/radio/acrepeater/manuals/TSMPPT.APP.Modbus.EN.10.2.pdf) |
| Pages | 26 |
| SHA-256 | `f81c4b382b01dccab15921d0ea3d7d14a909452cda728d439cccc318891d6b93` |

The PDF used for issue #76 matched this SHA-256. Page references use the
one-based PDF page numbers, which match the printed numbering where present.

## Section coverage

| PDF pages | Section | OKF reference |
|---|---|---|
| 1 | Title and publication details | [Source metadata](#source) |
| 2 | General information, serial parameters and TCP defaults | [Communication](communication.md) |
| 3–4, 8–15 | RAM tables, scaling factors, filtered measurements, status, charger and MPPT | [RAM registers](ram-registers.md), [scaling](scaling.md), [faults and alarms](faults-alarms.md) |
| 4, 15–17 | Current-day logger table and field definitions | [Daily logger](daily-logger.md) |
| 4, 17 | Manual RAM control table and definitions | [RAM registers](ram-registers.md) |
| 4–5, 7 | Active TCP settings and basic device identification | [Active network registers](network-registers.md), [communication](communication.md) |
| 5–6, 18–24 | Persistent network and charge settings and read-only EEPROM | [EEPROM settings](eeprom-settings.md) |
| 7 | Coils and single-register writes | [Coils and commands](coils.md) |
| 25 | Worked voltage and hourmeter examples | [Scaling](scaling.md) |
| 26 | References and document revision history | [References and revisions](#references-and-revisions) |

[Driver implementation coverage](driver-coverage.md) maps the current read
paths to these sections and records choices that merit separate investigation.
The [register JSON](registers.json) covers curated RAM registers, including the
driver's reads. Use the Markdown tables for other RAM rows, logger fields,
active network settings, EEPROM and coils. Presence in the JSON does not imply
that the driver exposes the field.

The bundle summarizes the specification. Consult the PDF for publication
contacts, table layout and original wording, and any reserved locations and
illustrative arithmetic omitted from the Markdown. Reserved locations have no
defined implementation semantics here. The TS-MPPT-600V specification belongs
to a different model and is outside this source review.

## References and revisions

Page 26 points to Modbus-IDA documentation, the June 1996 Modicon *MODBUS
Protocol Reference Guide* (PI-MODBUS-300 Rev. J), and the May 2002 *MODBUS
Application Protocol Specification*. Those references provide general
protocol context. The device-specific tables and descriptions here follow V10.2.

- V01–V03 introduced the specification and revised the RAM layout, EEPROM
  definitions, and daily values. The V03 note names the software version
  at `0x0005`; the V10.2 table and description put it at `0x0004`.
- V04–V06 updated supply scaling, slave control, daily Wh scaling, network
  settings and fallback address, and EEPROM definitions. The daily Wh and
  NetFlags revision notes differ from other sections. See
  [Daily logger](daily-logger.md) and [Active network registers](network-registers.md).
- V07 added fixed array voltage and charge current limits and revised the
  voltage example. V08 clarified serial stop bits, added the Signed column
  and BCD information, added the voltage extrema reset coil, and corrected the
  reference voltage scaling and kWh definitions.
- V09 added the Processor B VLAN beta registers. V10 moved the slave-timeout
  fault to bit 11. V10.2 corrected array voltage scaling and unit typos. See
  [EEPROM settings](eeprom-settings.md), [Faults and alarms](faults-alarms.md),
  and [RAM registers](ram-registers.md) for the resulting tables.

## Update policy

When adopting a new specification, record its version, date, URL, and verified
SHA-256, then review changed registers, descriptions and page references. Keep
conflicting source claims visible and distinguish firmware verification from
interpretations of ambiguous text or blank cells.
