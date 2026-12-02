---
tags: [concept, electronics, group-laws]
status: seed
---
# Voltage Divider

## The idea
Two resistors in series: Vout = Vin × R2 / (R1 + R2).

R1 goes from Vin to the middle point, R2 from the middle point to ground, and Vout is taken from
the middle. The same current flows through both, so the voltage splits in proportion to the
resistances ([[Ohm's Law]]).

```
Vin ──[R1]──┬── Vout
            │
           [R2]
            │
           GND
```

Two catches:
- **Loading.** The formula assumes nothing draws current from Vout. If whatever you connect has a
  resistance comparable to R2, the output drops.
- **Source impedance.** Seen from Vout, the divider looks like a source with resistance R1 ∥ R2.
  An ADC that samples quickly needs that to be low (see [[ADC Sample Time]]).

## Why it matters
It's how you bring a voltage bigger than 3.3 V (a battery, a 12 V or 24 V supply) into an ADC
pin that can only take 0..3.3 V, and how you set the output of an adjustable regulator.

## In our designs
- Module 6 measures a voltage on an ADC pin (e.g. PA0). To watch a 12 V rail, R1 = 27 kΩ,
  R2 = 6.8 kΩ gives 12 × 6.8 / 33.8 ≈ 2.41 V, leaving headroom under 3.3 V.
- Firmware undoes the divider: `vin_mv = adc_mv * (R1 + R2) / R2`, in fixed point
  (see [[Fixed-Point Arithmetic]]).
- On the MONK STM32N6 module the ADC input range is only 1.8 V, so dividers on the carrier scale
  analog signals down before they reach the module.

## Related
- [[Ohm's Law]]
- [[ADC Input Scaling]]
- [[Electronics Fundamentals - Index]]

## Check yourself
- Design a divider that turns 5 V into about 3.0 V using values from the E12 series.
- Why would 1 MΩ + 1 MΩ be a poor divider for an ADC input?
- If R1 = R2 = 10 kΩ and you load Vout with another 10 kΩ, what is Vout from 3.3 V?

## My notes


## Sources
- Divider formula and loading: general practice, not checked against a source.
- ADC input impedance vs sample time: RM0394 ADC section and the STM32L412xx datasheet ADC characteristics.
- Module 6: [06_adc_dac/README.md](../../06_adc_dac/README.md)
