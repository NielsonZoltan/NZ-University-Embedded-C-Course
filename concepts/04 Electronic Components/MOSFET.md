---
tags: [concept, components, group-transistors]
status: seed
---
# MOSFET

## The idea
A voltage-controlled transistor: gate voltage switches the drain-source channel. The usual power switch.

An N-channel MOSFET turns on when its gate is several volts above its source; the drain-source
path then behaves like a small resistor, Rds(on). With the gate at the source voltage it's off.
The gate is insulated, so it draws no steady current, only a burst to charge its capacitance
when it switches.

Key specs:
- **Vds max**: the voltage it can block.
- **Rds(on)** at a given gate voltage: conduction loss is I² × Rds(on).
- **Vgs(th)**: only where it *starts* to turn on. For full-on, look at the Vgs that Rds(on) is
  specified at. A "logic-level" MOSFET is specified at 4.5 V or lower; driving from 3.3 V needs
  one specified at 2.5-3.3 V.
- **Gate charge (Qg)**: how much charge the driver must move each switch; it sets switching speed
  and losses.

## Why it matters
Whenever firmware switches something bigger than an LED (a relay, a heater, a motor, a power
rail), there's a MOSFET between the GPIO and the load. Motor inverters are six of them, driven by
PWM through gate drivers.

## In our designs
- Low-side switch from a GPIO: N-MOSFET source to ground, load between supply and drain, a gate
  resistor (tens of ohms) and a pull-down on the gate so it stays off while the MCU is in reset.
- In a motor inverter the MCU's PWM drives a gate driver, which drives the MOSFETs fast;
  [[Dead Time]] stops the high- and low-side switches in one leg being on together.

## Related
- [[Logic-Level MOSFET]]
- [[Rds(on)]]
- [[Gate Charge]]
- [[Electronic Components - Index]]

## Check yourself
- Why is Vgs(th) not the voltage to drive the gate with?
- A MOSFET with Rds(on) = 10 mΩ carries 20 A. How much power does it dissipate?
- Why put a pull-down resistor on a MOSFET gate driven by a GPIO?

## My notes


## Sources
- MOSFET parameters: general practice, not checked against a source; read the specific part's datasheet for Rds(on) vs Vgs curves.
