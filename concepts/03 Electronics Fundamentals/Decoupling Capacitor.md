---
tags: [concept, electronics, group-ground-and-supplies]
status: seed
---
# Decoupling Capacitor

## The idea
A small capacitor (often 100 nF) right at an IC's power pin, supplying fast current and shunting noise.

A chip doesn't draw current smoothly: every clock edge, thousands of transistors switch at once
and want a burst of current for a few nanoseconds. The regulator is too far away (the trace has
inductance) to deliver it in time, so the supply pin's voltage dips. A capacitor right next to
the pin is a tiny local reservoir that supplies those bursts, and it also shorts high-frequency
noise to ground.

Rules of thumb:
- One 100 nF ceramic per power pin, as close to the pin as possible, with a short path to ground.
- Plus a bigger "bulk" cap (1-10 µF) per chip or per rail.
- Placement matters more than value: a cap 2 cm away barely helps.

## Why it matters
Missing or badly placed decoupling gives faults that look like software bugs: random resets,
corrupted ADC readings, a USB or crystal that only works sometimes, a chip that fails when a
motor starts. Before blaming the firmware, check the supply on the [[Oscilloscope]].

## In our designs
- The STM32L412 datasheet's power supply scheme lists the capacitors it needs on VDD, VDDA and
  VREF+. VDDA (the ADC's supply) gets its own decoupling because ADC accuracy depends on it.
- On MONK modules the decoupling caps sit on top next to the MCU; BGA parts like the STM32N6 make
  this harder because the pins are under the chip.

## Related
- [[Bypass Capacitor]]
- [[Capacitor]]
- [[Electronics Fundamentals - Index]]

## Check yourself
- Why does a 100 nF cap near the pin help more than a 10 µF cap near the regulator?
- What symptoms might a board with missing decoupling show?
- Why does VDDA get separate decoupling from VDD?

## My notes


## Sources
- Required capacitors: STM32L412xx datasheet, "Power supply scheme" figure.
- Decoupling practice: general practice, not checked against a source.
