---
tags: [index, electronics]
status: index
gen: 7f55cb6070e9
---
# Electronics Fundamentals - Index

The circuit theory a firmware engineer needs to read schematics, size a resistor, and understand why a pin behaves the way it does.

## Quantities
- [[Voltage]]: The electrical potential difference between two points, in volts (V)
- [[Current]]: The flow of charge, in amps (A)
- [[Resistance]]: Opposition to current, in ohms
- [[Power (electrical)]]: Energy per second, in watts: P = V × I
- [[Energy (electrical)]]: Power over time, in joules or watt-hours
- [[Battery Capacity]]: How much charge a battery holds, in mAh; energy is mAh × voltage
- [[Charge]]: Quantity of electricity, in coulombs
- [[Impedance]]: Opposition to AC current, combining resistance and reactance; depends on frequency
- [[Reactance]]: The frequency-dependent opposition of capacitors and inductors
- [[Frequency]]: Cycles per second, in hertz (Hz)
- [[Period]]: Time for one cycle: T = 1 / f
- [[Duty Cycle]]: The fraction of a period a signal is high
- [[SI Prefixes]]: p, n, µ, m, k, M, G: 10^-12 to 10^9
- [[Engineering Notation]]: Writing numbers with powers of ten in multiples of 3 so they match SI prefixes (4.7k, 100n)
- [[Decibel]]: A logarithmic ratio: 20 log10 for voltage, 10 log10 for power

## Laws
- [[Ohm's Law]]: V = I × R
- [[Kirchhoff's Current Law]]: The currents into a node sum to zero
- [[Kirchhoff's Voltage Law]]: The voltages around a closed loop sum to zero
- [[Series Circuit]]: Components in a chain: the same current flows through all
- [[Parallel Circuit]]: Components side by side: all see the same voltage
- [[Voltage Divider]]: Two resistors in series: Vout = Vin × R2 / (R1 + R2)
- [[Current Divider]]: Parallel branches share current in inverse proportion to their resistance
- [[Thevenin Equivalent]]: Any linear circuit seen from two terminals equals a voltage source plus a series resistance
- [[Superposition]]: In a linear circuit, the effect of several sources is the sum of each one alone
- [[Power Dissipation]]: Power turned into heat in a component, e.g

## Ground and supplies
- [[Ground]]: The reference point (0 V) all other voltages are measured against
- [[Common Ground]]: Connected boards must share a ground, or their signal levels mean nothing to each other
- [[Ground Plane]]: A solid copper layer of ground on a PCB: a low-impedance return path for every signal, cutting noise and EMI
- [[Ground Loop]]: Multiple ground paths forming a loop that picks up noise currents
- [[Supply Rail]]: A power net at a fixed voltage, e.g
- [[Decoupling Capacitor]]: A small capacitor (often 100 nF) right at an IC's power pin, supplying fast current and shunting noise
- [[Bypass Capacitor]]: Another name for a decoupling capacitor; sometimes means the bulk capacitor
- [[Bulk Capacitor]]: A larger capacitor that supplies slower current surges on a board
- [[Brown-Out]]: A supply dip below the voltage a circuit needs, which can corrupt a running MCU
- [[Inrush Current]]: The surge when power is first applied and capacitors charge

## AC and signals
- [[Direct Current]]: Current flowing one way, at a steady value
- [[Alternating Current]]: Current that reverses direction periodically
- [[RMS]]: The DC value that would deliver the same power as an AC signal
- [[Peak-to-Peak]]: The difference between a signal's highest and lowest values
- [[Ripple]]: The small AC variation left on a DC supply
- [[Phase]]: The time offset of a periodic signal, expressed in degrees
- [[Gain-Bandwidth Product]]: For an op-amp, gain × bandwidth is roughly constant: more gain means less bandwidth
- [[Bandwidth]]: The range of frequencies a circuit passes well
- [[Gain]]: The ratio of output to input

## RC and filters
- [[RC Circuit]]: A resistor and capacitor: the basic timing and filtering circuit
- [[Time Constant]]: τ = R × C
- [[Low-Pass Filter]]: Passes low frequencies, attenuates high ones
- [[High-Pass Filter]]: Passes high frequencies, blocks DC and low frequencies
- [[Band-Pass Filter]]: Passes a range of frequencies
- [[Cutoff Frequency]]: The frequency where a filter's output has dropped 3 dB (to about 70.7%)
- [[LC Circuit]]: An inductor and capacitor: resonates at f = 1 / (2π√(LC))
- [[Resonance]]: The frequency where a circuit's reactances cancel, giving a peak or dip

## Signal integrity
- [[Signal Integrity]]: Whether a signal arrives clean: no ringing, reflections or excessive noise
- [[Ringing]]: Oscillation after a fast edge, from inductance and capacitance in the path
- [[Reflection]]: Part of a signal bouncing back from an impedance mismatch on a long trace
- [[Transmission Line]]: A trace long enough relative to the edge speed that it must be treated as having a characteristic impedance
- [[Characteristic Impedance]]: The impedance a transmission line presents, e.g
- [[Series Termination]]: A small resistor at the driver to damp ringing and reflections
- [[Crosstalk]]: A signal coupling into a neighbouring trace
- [[EMI]]: Unwanted electromagnetic energy that disturbs circuits
- [[EMC]]: A device neither emitting too much interference nor being upset by it
- [[ESD]]: A sudden static discharge that can damage inputs; handle boards with care and protect connectors
- [[Slew Rate]]: How fast a voltage changes (V/µs)
- [[Source Impedance]]: The resistance of whatever drives a signal
- [[Input Impedance]]: The resistance an input presents to the signal driving it
- [[Loading]]: An input drawing enough current to change the voltage it is measuring

## Measurement
- [[Multimeter]]: Measures voltage, current, resistance and continuity
- [[Continuity Test]]: A multimeter mode that beeps when two points are connected
- [[Oscilloscope]]: Shows voltage over time, so you can see edges, noise and timing
- [[Probe]]: The lead connecting an instrument to a circuit; scope probes are usually 10:1 to reduce loading
- [[Bench Power Supply]]: An adjustable lab supply with a current limit
- [[Current Limit]]: The maximum current a supply will deliver
- [[Function Generator]]: An instrument producing sine, square and other test waveforms

## Related
- [[Firmware - Map]]
