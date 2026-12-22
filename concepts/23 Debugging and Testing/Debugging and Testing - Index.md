---
tags: [index, debugging]
status: index
gen: 5092e3ac95a9
---
# Debugging and Testing - Index

Finding out why it doesn't work, and proving that it does. Commands are in reference/GDB Commands.

## Debug hardware
- [[Debug Connections]]: Which wires join the probe to the chip, and what each buys you: SWD, JTAG, reset, SWO, RTT and trace
- [[First Bring-Up with a Debugger]]: Getting a new board from no power to your own code running, one proven step at a time
- [[Debugger]]: A tool that halts, steps and inspects a running program: GDB with a probe, or the IDE on top of it
- [[Debug Probe]]: Hardware connecting the PC to the chip's debug port: ST-LINK, J-Link, CMSIS-DAP
- [[SWD]]: ARM's 2-wire debug interface: SWDIO and SWCLK (plus GND and usually NRST)
- [[JTAG]]: The older 4/5-wire debug and boundary-scan interface: TCK, TMS, TDI, TDO
- [[SWO]]: Serial wire output: a one-pin trace channel for ITM printf and profiling data
- [[GDB]]: The GNU debugger
- [[GDB Server]]: A program (ST-LINK GDB server, OpenOCD) that GDB connects to and which talks to the probe
- [[OpenOCD]]: An open-source on-chip debugger and GDB server supporting many probes and chips

## Techniques
- [[Breakpoint]]: Stopping execution when a chosen line is reached
- [[Hardware Breakpoint]]: A breakpoint held in the core's FPB unit; works in flash; limited to 6 on Cortex-M4
- [[Software Breakpoint]]: A breakpoint made by writing a BKPT instruction into code; needs RAM or debugger flash patching
- [[Conditional Breakpoint]]: A breakpoint that only stops when an expression is true
- [[Watchpoint]]: Stopping when a memory location is read or written: finds who corrupts a variable
- [[Single Stepping]]: Running one line (or instruction) at a time: step into, step over, step out
- [[Call Stack]]: The chain of function calls that led to the current point
- [[Watch Expression]]: A variable or expression the debugger shows and updates as you step
- [[Live Expressions]]: CubeIDE's view of variables updating while the target runs
- [[Peripheral Register View]]: The debugger's view of peripheral registers (SFRs), built from the SVD file
- [[SVD File]]: System View Description: an XML file describing every peripheral register, used by debuggers
- [[Printf Debugging]]: Printing values over UART or SWO to see what code is doing
- [[LED Debugging]]: Toggling a pin or LED to show code reached a point, measurable on a scope with almost no timing cost
- [[Logic Analyzer]]: Captures many digital signals over time and decodes protocols (UART, SPI, I2C)
- [[Protocol Decoder]]: Software in a logic analyzer turning captured edges into bytes and transactions
- [[HardFault Analysis]]: Reading the stacked PC and LR and the fault status registers to find the faulting instruction
- [[Core Dump]]: Saving memory and registers at a crash for later analysis
- [[Rubber Duck Debugging]]: Explaining the problem line by line to someone (or something) until you spot the mistake
- [[Scientific Debugging]]: Form a hypothesis, test it, change one thing at a time, measure rather than guess
- [[Bisection]]: Halving the search space each step: comment out half the code, or git bisect between good and bad commits
- [[Heisenbug]]: A bug that disappears when you try to observe it, usually timing or uninitialised memory
- [[Profiling]]: Measuring where execution time goes
- [[Statistical Profiling]]: Sampling the PC periodically to see which functions take the most time
- [[Timing Measurement with GPIO]]: Setting a pin at the start of code and clearing it at the end, then measuring the pulse on a scope

## Testing
- [[Unit Testing]]: Testing one module in isolation, usually on the PC
- [[Test Framework]]: A library for writing and running tests: Unity, CppUTest, GoogleTest
- [[Unity (test framework)]]: A small C unit-test framework widely used for embedded code
- [[Ceedling]]: A build and test tool around Unity and CMock for embedded C projects
- [[CMock]]: Generates mock functions from C headers
- [[Mocking]]: Replacing a dependency (like a HAL function) with a fake that records calls and returns set values
- [[Test-Driven Development]]: Writing a failing test first, then the code to pass it
- [[Host-Based Testing]]: Compiling and testing firmware logic on the PC instead of the target
- [[Integration Testing]]: Testing modules working together
- [[Hardware-in-the-Loop Testing]]: Testing firmware on the real board with simulated inputs and measured outputs
- [[Regression Testing]]: Re-running tests to make sure old features still work after a change
- [[Code Coverage]]: The percentage of code lines or branches the tests run (gcov)
- [[Static Analysis]]: Finding bugs by analysing source without running it: compiler warnings, cppcheck, clang-tidy
- [[cppcheck]]: A free static analyser for C and C++
- [[Sanitizers]]: Runtime checks (AddressSanitizer, UBSan) that catch memory errors and UB; usable in host-based tests
- [[Boundary Value Testing]]: Testing at the edges of valid input ranges, where bugs cluster
- [[Fault Injection]]: Deliberately causing failures (bad data, unplugged sensor) to test error handling
- [[Soak Test]]: Running the system for a long time to find rare bugs and leaks

## Related
- [[Firmware - Map]]
