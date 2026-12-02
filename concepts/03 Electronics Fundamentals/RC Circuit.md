---
tags: [concept, electronics, group-rc-and-filters]
status: seed
---
# RC Circuit

## The idea
A resistor and capacitor: the basic timing and filtering circuit.

A capacitor charging through a resistor doesn't jump to the new voltage; it creeps there along an
exponential curve. The speed is set by the time constant **τ = R × C** (ohms × farads = seconds).

| Time | Charged to |
|---|---|
| 1 τ | 63 % |
| 3 τ | 95 % |
| 5 τ | 99 % (call it "done") |

Put the cap to ground after a series resistor and you have a **low-pass filter**: slow changes
get through, fast ones (noise, spikes) are smoothed away. Its corner frequency is
f = 1 / (2π R C).

## Why it matters
- Button debouncing in hardware: 10 kΩ and 100 nF (τ = 1 ms) smooth out contact bounce.
- Anti-aliasing before an ADC: a small RC on the input removes noise above what you sample.
- Reset circuits and slow edges: an [[Open-Drain Output|open-drain]] line rises as an RC curve
  (pull-up resistor × line capacitance).

## In our designs
- The NUCLEO-L412KB's NRST pin has a capacitor to ground so the reset is held briefly at power-up.
- An RC on an ADC input also acts as a charge reservoir for the ADC's sampling capacitor, which
  helps with short [[ADC Sample Time|sample times]].
- Module 6's software moving average is the digital cousin of an RC low-pass.

## Related
- [[Time Constant]]
- [[Low-Pass Filter]]
- [[Electronics Fundamentals - Index]]

## Check yourself
- What is τ for 4.7 kΩ and 1 µF? How long until the cap is "fully" charged?
- What corner frequency does 1 kΩ and 100 nF give?
- Why does a bigger I2C pull-up make the rising edges slower?

## My notes


## Sources
- RC time constant and corner frequency: general practice, not checked against a source.
- NUCLEO-32 reset circuit: UM1956 (STM32 Nucleo-32 boards user manual) schematics.
