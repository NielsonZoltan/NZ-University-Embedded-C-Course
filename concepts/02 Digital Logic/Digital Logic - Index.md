---
tags: [index, logic]
status: index
gen: 63bf21c88720
---
# Digital Logic - Index

The hardware building blocks behind registers, peripherals and the CPU itself. Knowing them makes bitwise operators and timing diagrams obvious.

## Signals
- [[Logic Level]]: The voltage ranges that count as 0 and 1 for a given logic family
- [[Logic Threshold]]: VIH is the minimum voltage read as 1, VIL the maximum read as 0
- [[Noise Margin]]: How much noise a signal can pick up and still be read correctly: the gap between output levels and input thresholds
- [[Logic Family]]: A family of logic chips sharing voltage levels and technology: TTL, CMOS, LVCMOS
- [[CMOS]]: Complementary MOS logic: a P-MOSFET and N-MOSFET pair
- [[TTL]]: Transistor-transistor logic: an older 5 V bipolar logic family; "TTL level" now loosely means 0/3.3 V or 0/5 V signals
- [[Active High]]: A signal that means "on" when it is high
- [[Active Low]]: A signal that means "on" when it is low, often written with a bar or an n prefix (nRESET)
- [[Rising Edge]]: The transition from 0 to 1
- [[Falling Edge]]: The transition from 1 to 0
- [[Propagation Delay]]: The time from an input change to the resulting output change
- [[Rise Time]]: How long a signal takes to go from low to high (usually 10% to 90%)
- [[Fall Time]]: How long a signal takes to go from high to low
- [[Glitch]]: A brief unwanted pulse, usually from unequal path delays
- [[Race Hazard]]: A glitch caused by two signal paths changing at slightly different times
- [[Timing Diagram]]: A drawing of several signals over time, showing their order and relationships
- [[Tri-State]]: A third output state, high impedance: the output is effectively disconnected so another device can drive the line
- [[Bus Contention]]: Two outputs driving the same line to different levels at once

## Gates
- [[Logic Gate]]: A circuit computing a boolean function of its inputs
- [[AND Gate]]: Output 1 only when all inputs are 1
- [[OR Gate]]: Output 1 when any input is 1
- [[NOT Gate]]: Output is the opposite of the input
- [[NAND Gate]]: AND then NOT
- [[NOR Gate]]: OR then NOT
- [[XOR Gate]]: Output 1 when the inputs differ
- [[XNOR Gate]]: Output 1 when the inputs are equal
- [[Buffer (logic)]]: A gate whose output equals its input, used to strengthen or isolate a signal
- [[Schmitt Trigger]]: An input with hysteresis: different thresholds for rising and falling, so slow or noisy edges switch cleanly once
- [[Universal Gate]]: A gate type from which any logic function can be built: NAND or NOR
- [[Truth Table]]: A table listing a logic function's output for every input combination
- [[Boolean Algebra]]: The algebra of true/false values with AND, OR and NOT
- [[De Morgan's Laws]]: NOT(a AND b) = NOT a OR NOT b; NOT(a OR b) = NOT a AND NOT b
- [[Karnaugh Map]]: A grid method for simplifying boolean expressions by hand

## Combinational logic
- [[Combinational Logic]]: Logic whose output depends only on its current inputs (no memory)
- [[Multiplexer]]: Selects one of several inputs to pass to the output, using select lines
- [[Demultiplexer]]: Routes one input to one of several outputs
- [[Decoder]]: Turns an n-bit code into one active line out of 2^n, e.g
- [[Encoder]]: The reverse of a decoder: outputs the code of the active input
- [[Priority Encoder]]: An encoder that reports the highest-priority active input, like an interrupt controller picking the most urgent request
- [[Half Adder]]: Adds two bits: sum = a XOR b, carry = a AND b
- [[Full Adder]]: Adds two bits plus a carry-in
- [[Comparator (digital)]]: Logic that compares two binary numbers for equal, less or greater
- [[Address Decoding]]: Logic that works out which memory or peripheral an address belongs to

## Sequential logic
- [[Sequential Logic]]: Logic with memory: outputs depend on inputs and on past state
- [[Latch]]: A level-sensitive memory element: transparent while enabled, holds when disabled
- [[SR Latch]]: Set-reset latch, the simplest one-bit memory
- [[D Latch]]: A latch that copies D to Q while enabled
- [[Flip-Flop]]: An edge-triggered memory element: samples its input on a clock edge
- [[D Flip-Flop]]: On the clock edge, Q takes the value of D and holds it
- [[JK Flip-Flop]]: A flip-flop with set, reset and toggle behaviour
- [[T Flip-Flop]]: Toggles its output on each clock edge when T is 1
- [[Register (hardware)]]: A group of flip-flops holding a multi-bit value
- [[Shift Register]]: Flip-flops chained so the data moves one place per clock
- [[Counter (digital)]]: A register that adds one on each clock
- [[Clock Divider]]: A circuit producing a slower clock, e.g
- [[Setup Time]]: How long data must be stable before the clock edge
- [[Hold Time]]: How long data must stay stable after the clock edge
- [[Metastability]]: A flip-flop stuck between 0 and 1 because its input changed too close to the clock edge
- [[Synchroniser]]: Two or more flip-flops in a row that bring an asynchronous signal safely into a clock domain
- [[Clock Domain Crossing]]: Passing a signal between parts of a design clocked by different clocks
- [[Finite State Machine (hardware)]]: Sequential logic stepping between defined states

## Logic in practice
- [[Edge Triggered]]: Reacting to a signal's transition rather than its level
- [[Level Triggered]]: Reacting to a signal's level for as long as it lasts
- [[Wired-AND]]: Several open-drain outputs on one line with a pull-up: the line is high only if all release it
- [[Programmable Logic]]: Chips whose logic is defined by configuration: CPLDs and FPGAs
- [[FPGA]]: Field-programmable gate array: a large grid of configurable logic, programmed with a hardware description language
- [[HDL]]: Hardware description language (Verilog, VHDL) used to describe digital circuits

## Related
- [[Firmware - Map]]
