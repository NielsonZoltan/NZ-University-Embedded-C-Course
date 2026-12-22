---
tags: [concept, debugging, group-debug-hardware]
status: seed
---
# Debug Connections

## The idea
Which wires join the probe to the chip, and what each one buys you.

Two separate jobs share the debug connector:

1. **Control:** halt the core, read and write memory, program flash. That's **SWD** or **JTAG**.
2. **Watching:** get information out while the code keeps running. That's **SWO**, **RTT** or **parallel trace**.

SWD plus reset covers most boards. Add the rest when you can say what it's for.

### Control: SWD or JTAG

| | SWD | JTAG |
|---|---|---|
| Signals | SWDIO, SWCLK | TCK, TMS, TDI, TDO (sometimes a test reset) |
| Data | one wire, both directions, taking turns | separate wires in and out |
| Several chips | normally one chip per connector | chips chain: one's TDO feeds the next one's TDI |
| Extra ability | leaves a pin free for SWO | boundary scan: test solder joints without firmware |
| Found on | Arm Cortex chips | almost everything: Arm, FPGAs, DSPs, other MCUs |

For one Arm microcontroller, choose SWD: it does the same debugging with fewer pins. Choose JTAG when the chip has no SWD, when
several chips share a connector, or when you want boundary scan.

On many Arm chips both use **the same pins**: SWDIO is TMS and SWCLK is TCK. The chip powers up listening for JTAG, and
the probe sends a switching sequence to select SWD. So one connector can serve both.

### The wires people forget
- **Target voltage (VTref, T_VCC).** On most probes this is an **input**. The probe measures it to learn your logic level. It
  usually doesn't power the board, and leaving it open is a classic reason for "no target found".
- **Ground.** It's the return path for a fast clock. Long loose jumper wires often work only at a low clock speed, so
  slow the clock before suspecting the chip.
- **Reset (NRST).** SWD has no reset signal of its own. The "line reset" in the SWD protocol only resynchronises
  the link. The NRST wire is separate and optional, until the day you need it.

### Three resets that aren't the same

| Reset | What it resets | Who does it |
|---|---|---|
| NRST pin | the chip, as a button press would | the probe's reset wire, or a person |
| System reset request | the core and peripherals, from software | the debugger, by writing a core register |
| Debug-link reset (SWD line reset, JTAG TRST) | only the debug link | the probe |

**Connect under reset** is why the NRST wire is worth its pin. Firmware can lock you out by reusing the SWD pins as GPIO
or going to sleep straight after start-up. The probe holds NRST low so none of that code runs, connects to the debug
port, asks the core to halt on its first instruction, then lets go. Without NRST wired, you're left with timing a button
press by hand or booting into the ROM bootloader.

### Watching: SWO, RTT and trace

| | Extra pins | What you get | The catch |
|---|---|---|---|
| UART printf | 1 | text, on any chip | slow, and blocks unless you use DMA |
| **SWO** | 1 | text, event timing, sampled program counter | one-way; both ends must agree on speed; not on Cortex-M0/M0+; shares the TDO pin, so not with 4-wire JTAG |
| **RTT** | 0 | fast text, both directions | needs a little RAM and a probe that supports it |
| **Parallel trace** | about 5 | every instruction executed | expensive probe, fast signals to route, and the chip must have it |

- **SWO** is a hardware output. The code drops a value in a register and the chip sends it. If the text is garbage,
  suspect the clock: the SWO speed is divided from a chip clock, so changing the clock breaks the setting.
- **RTT** (Real-Time Transfer, from SEGGER) is only a buffer in RAM. The code writes into it, and the probe reads it over SWD
  while the core runs. No new wires, and it's quick enough for most interrupt handlers.
- **Parallel trace** answers "how did we get here?" after a rare crash. Most projects never need it. If yours might,
  reserve the pins early, because they usually compete with other functions.

## Why it matters
- The connector is fixed when the board is ordered. A missing NRST or SWO wire costs a board revision or a soldered wire.
- Knowing the two jobs makes the choice short: control is required, watching is a trade between pins and visibility.
- Most "dead" boards are a debug connection problem: no target voltage, no ground, a clock that's too fast, or firmware
  that took over the pins.

## In our designs
A sensible default for a small Arm board: **VTref, GND, SWDIO, SWCLK, NRST, and SWO if the pin is free.**

- That fits the standard 10-pin, 1.27 mm Cortex debug connector. ST's 14-pin version adds a UART, so one cable carries
  both the debugger and a serial terminal.
- On the **NUCLEO-L412KB** the ST-LINK is already wired, so there's nothing to connect. PB3, the pin that blinks the LED
  in this course, is also the chip's SWO pin, so you can't use both at once.
- Put ESD protection at the connector if people will plug into it often.
- In a finished product, decide who may still use this port: see [[Debug Port Lockdown]].

## Related
- [[SWD]]
- [[JTAG]]
- [[SWO]]
- [[Debug Probe]]
- [[First Bring-Up with a Debugger]]
- [[Debug Port Lockdown]]
- [[Debugging and Testing - Index]]

## Check yourself
- The probe says "no target". The board has power. Name three wiring causes to check before blaming the chip.
- Your firmware sets the SWDIO pin as an output in its first line. How do you get back in, and which wire do you need?
- You have one spare pin and want live printf. When would you choose RTT over SWO?
- SWO text turned to garbage after you raised the core clock. Why?
- A board has an FPGA and an MCU on one debug connector. SWD or JTAG, and why?

## My notes


## Sources
- Arm IHI 0031H (ADIv5.2): B4.1 (JTAG selected at power-up on combined ports), B4.3.2 (weak pull-up on SWDIO), B4.3.3
  (line reset; SWD has no reset signal), B2.5 (the debug port stays reachable while the system reset pin is held low).
- ST UM2448 Rev 9 (STLINK-V3SET), Table 6: shared SWD/JTAG pins, target voltage as an input, SWO optional, UART on the
  14-pin connector.
- [SEGGER: RTT](https://kb.segger.com/RTT): RAM buffers read in the background while the core runs.
- PB3 as SWO: STM32L412 datasheet, alternate functions (not re-read for this note).
- SWD vs JTAG advice, connect under reset, SWO clock errors and the trace comparison: general practice (Claude), not
  checked against a specific source.
