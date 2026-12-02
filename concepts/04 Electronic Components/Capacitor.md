---
tags: [concept, components, group-passives]
status: seed
---
# Capacitor

## The idea
Stores charge; blocks DC and passes AC. Specs: capacitance, voltage, dielectric, ESR.

Two plates separated by an insulator. Charge stored Q = C × V, and the current is
I = C × dV/dt: a capacitor resists *changes* in voltage. Hence the uses: smoothing supplies,
supplying bursts of current, setting timing with a resistor ([[RC Circuit]]), and filtering.

Specs that matter:
- **Capacitance** (pF, nF, µF).
- **Voltage rating**, with margin.
- **Dielectric.** C0G/NP0 ceramics are stable (timing, filters, crystals). X7R/X5R pack more
  capacitance but lose a lot of it under DC bias and temperature: a 10 µF 6.3 V X5R may be only a
  few µF at 5 V.
- **ESR** (equivalent series resistance): low is good for decoupling and regulators, though some
  regulators need a minimum.

## Why it matters
Capacitors are why boards power up cleanly, why ADC readings are stable, and why crystals
oscillate. They are also a common cause of "works on the bench, fails in the field" (wrong
dielectric, too little voltage margin, an electrolytic drying out).

## In our designs
- [[Decoupling Capacitor|Decoupling]] on every MCU power pin.
- The load capacitors on the 32.768 kHz LSE crystal (used by the RTC) are small C0G parts.
- An [[LDO Regulator]] needs input and output caps of the type and size its datasheet specifies.

## Related
- [[Decoupling Capacitor]]
- [[Ceramic Capacitor]]
- [[Electrolytic Capacitor]]
- [[Electronic Components - Index]]

## Check yourself
- What happens to the capacitance of an X5R ceramic as its DC voltage increases?
- Why would you pick C0G for crystal load caps?
- A 100 µF cap and a 100 nF cap are both on a rail. What does each do?

## My notes


## Sources
- Capacitor basics: general practice, not checked against a source.
- DC-bias derating of class 2 ceramics: see the capacitor manufacturer's characteristic curves for the exact part.
