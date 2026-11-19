---
tags: [index, components]
status: index
gen: 27aa933e4238
---
# Electronic Components - Index

The parts on a board, what each does, and the specs worth comparing when you choose one.

## Passives
- [[Resistor]]: Limits current or sets a voltage
- [[Capacitor]]: Stores charge; blocks DC and passes AC
- [[Ceramic Capacitor]]: Small, cheap, low ESR
- [[Electrolytic Capacitor]]: High capacitance, polarised, higher ESR, wears out with heat
- [[Tantalum Capacitor]]: Compact high capacitance; can fail short
- [[Film Capacitor]]: Stable, low loss, larger
- [[DC Bias Derating]]: Class II ceramic capacitors losing capacitance under DC voltage: a 10 µF part may give 3 µF at its rated voltage
- [[ESR]]: The resistance inside a capacitor
- [[Dielectric (capacitor)]]: The insulator in a capacitor; sets stability: C0G stable, X7R general, Y5V poor
- [[Inductor]]: Stores energy in a magnetic field and resists changes in current
- [[Saturation Current]]: The current where an inductor's core saturates and its inductance collapses
- [[Ferrite Bead]]: A lossy inductor that soaks up high-frequency noise on a line
- [[Potentiometer]]: A variable resistor with a wiper: an adjustable voltage divider
- [[Thermistor]]: A resistor whose resistance changes strongly with temperature (NTC or PTC)
- [[Fuse]]: Breaks the circuit when current is too high
- [[Polyfuse]]: A resettable fuse that heats up and limits current, then recovers
- [[Crystal]]: A precise resonator setting a clock frequency; needs load capacitors
- [[Crystal Oscillator]]: A complete oscillator module (crystal plus circuit) that outputs a clock directly, used as an HSE bypass input
- [[Load Capacitance]]: The capacitance a crystal must see to oscillate at its stated frequency
- [[Ceramic Resonator]]: A cheaper, less accurate alternative to a crystal

## Diodes
- [[Diode]]: Lets current flow one way
- [[Forward Voltage]]: The voltage dropped across a conducting diode: about 0.7 V for silicon, 0.3 V for Schottky
- [[Schottky Diode]]: A diode with low forward voltage and fast switching, but more reverse leakage
- [[Zener Diode]]: Conducts in reverse at a set voltage
- [[LED]]: A diode that emits light
- [[TVS Diode]]: Clamps voltage spikes and ESD on a line
- [[Flyback Diode]]: A diode across an inductive load (relay, motor) that gives its current a path when switched off, preventing a damaging spike
- [[Body Diode]]: The diode built into every MOSFET, from source to drain
- [[Bridge Rectifier]]: Four diodes turning AC into DC
- [[Photodiode]]: A diode producing current when light falls on it

## Transistors
- [[Transistor]]: A semiconductor switch or amplifier
- [[BJT]]: A current-controlled transistor: base current controls a larger collector current
- [[MOSFET]]: A voltage-controlled transistor: gate voltage switches the drain-source channel
- [[Logic-Level MOSFET]]: A MOSFET fully on with a 3.3-5 V gate drive, so a GPIO can switch it
- [[Rds(on)]]: A MOSFET's on-resistance
- [[Gate Threshold Voltage]]: Where a MOSFET just starts to turn on
- [[Gate Charge]]: The charge needed to switch a MOSFET's gate
- [[Low-Side Switch]]: A switch between the load and ground (usually an N-MOSFET)
- [[High-Side Switch]]: A switch between the supply and the load (usually a P-MOSFET)
- [[H-Bridge]]: Four switches that drive a motor in either direction
- [[Half-Bridge]]: Two switches in series between supply and ground, the output taken from the middle
- [[Gate Driver]]: An IC that drives a MOSFET's gate hard and fast from a logic signal
- [[Darlington Pair]]: Two BJTs cascaded for high current gain

## ICs and modules
- [[Integrated Circuit]]: Many components on one piece of silicon in a package
- [[Op-Amp]]: A high-gain differential amplifier used with feedback to amplify, buffer and filter
- [[Voltage Follower]]: An op-amp with gain 1: copies a voltage while presenting high input impedance
- [[Comparator (analog part)]]: Outputs high or low depending on which input voltage is larger
- [[Voltage Reference]]: An IC giving a precise, stable voltage, e.g
- [[Voltage Regulator]]: Holds an output voltage steady as input and load change
- [[LDO Regulator]]: A linear regulator that works with little headroom
- [[Dropout Voltage]]: The minimum Vin - Vout an LDO needs to stay in regulation
- [[Switching Regulator]]: A regulator that switches an inductor rapidly: efficient but noisy
- [[Buck Converter]]: A switching regulator that steps voltage down
- [[Boost Converter]]: A switching regulator that steps voltage up
- [[Charge Pump]]: Makes a different voltage using switched capacitors instead of an inductor
- [[Level Shifter]]: Translates signals between voltage domains, e.g
- [[Optocoupler]]: Passes a signal through light, giving galvanic isolation
- [[Galvanic Isolation]]: No direct electrical path between two circuits, for safety or noise
- [[Digital Isolator]]: A chip passing digital signals across an isolation barrier (capacitive or magnetic)
- [[Relay]]: An electrically operated mechanical switch
- [[EEPROM]]: Small non-volatile memory, often on I2C or SPI, that can be rewritten byte by byte
- [[External Flash]]: A separate flash chip (often Quad-SPI) for storing data or code
- [[Sensor]]: A device that turns a physical quantity into an electrical signal
- [[Temperature Sensor]]: Measures temperature: thermistor, analog IC, or digital (I2C) sensor
- [[Accelerometer]]: Measures acceleration (and so tilt), usually over I2C or SPI
- [[IMU]]: Accelerometer plus gyroscope (and often magnetometer) in one part
- [[Motor Driver]]: An IC containing a bridge and protection for driving a motor
- [[Buzzer]]: Makes sound; a passive buzzer needs a PWM signal, an active one just power
- [[Rotary Encoder]]: A knob or shaft sensor giving quadrature pulses as it turns
- [[Push Button]]: A momentary switch

## Choosing parts
- [[Datasheet]]: The manufacturer's document for a part: ratings, characteristics, pinout, timing
- [[Absolute Maximum Ratings]]: Limits beyond which a part may be damaged
- [[Recommended Operating Conditions]]: The range where the datasheet's specs are guaranteed
- [[Derating]]: Using a part below its rating for margin and life, e.g
- [[Package (IC)]]: The physical housing: SOIC, QFN, LQFP, SOT-23, DIP
- [[Footprint]]: The copper pads on a PCB that a part solders to; must match the package
- [[PCB Layout]]: Placing parts and routing copper on a printed circuit board
- [[Thermal Resistance]]: °C of temperature rise per watt
- [[Junction Temperature]]: The temperature of the silicon inside a part
- [[Tolerance]]: How far a part's real value may be from its nominal value, e.g
- [[Temperature Coefficient]]: How much a value changes with temperature, e.g
- [[Second Source]]: An equivalent part from another maker, to protect against shortages

## Related
- [[Firmware - Map]]
