---
tags: [index, design]
status: index
gen: c7d3315cab00
---
# Embedded Software Design - Index

How to structure firmware so it stays understandable as it grows. Modules 8 and 9 of the course.

## Architectures
- [[Firmware]]: Software that runs on a device's microcontroller, usually without an operating system
- [[Bare Metal]]: Firmware running directly on the hardware with no operating system
- [[Super Loop]]: main() initialises everything, then loops forever calling each job in turn
- [[Foreground-Background Architecture]]: ISRs (foreground) handle urgent events and set flags; the main loop (background) does the work
- [[Event-Driven Architecture]]: Code reacts to events (button pressed, byte received) from a queue rather than polling everything
- [[Time-Triggered Architecture]]: Tasks run at fixed times from a periodic tick, making timing predictable
- [[Cooperative Scheduler]]: Tasks run in turn and each must return quickly; no task is ever interrupted by another
- [[Preemptive Scheduler]]: A scheduler that can interrupt a running task to run a more important one
- [[Active Object]]: A pattern where each component has its own event queue and thread of control
- [[Layered Architecture]]: Splitting firmware into layers: hardware drivers, then services, then application logic
- [[Hardware Abstraction Layer (concept)]]: A layer hiding hardware details behind a stable interface so the application doesn't depend on the chip
- [[Board Support Package]]: Code that adapts drivers to one specific board: which pins, which peripherals
- [[Device Driver]]: Code that controls one peripheral or external device behind a clean interface
- [[Driver API Design]]: Init, read, write and status functions with clear ownership and error returns
- [[Module]]: A .c/.h pair with one job, a small public interface and private internals
- [[Encapsulation]]: Hiding a module's internals (static variables, opaque types) so others can only use its interface
- [[Coupling and Cohesion]]: Good modules are loosely coupled (few dependencies) and highly cohesive (one clear job)
- [[Dependency Injection]]: Passing a module what it depends on (e.g
- [[Separation of Concerns]]: Keeping unrelated responsibilities in different modules

## Patterns
- [[State Machine]]: Behaviour modelled as states, events and transitions
- [[Switch-Based State Machine]]: A state machine as an enum state and a switch statement
- [[State Transition Table]]: A state machine as a table of (state, event) to (next state, action)
- [[Hierarchical State Machine]]: States nested inside states, sharing common behaviour
- [[Dispatch Table]]: An array of function pointers indexed by a command or state
- [[Callback Registration]]: A module storing a function pointer that it calls when an event happens
- [[Observer Pattern]]: Several listeners registered to be notified of an event
- [[Ring Buffer]]: A fixed array with head and tail indexes that wrap: the standard ISR-to-main FIFO
- [[FIFO]]: First in, first out queue
- [[Producer-Consumer]]: One part produces data and another consumes it, decoupled by a buffer
- [[Command Pattern]]: Packaging requests as data (commands) to queue or log them
- [[Lookup Table]]: Precomputed values in an array, trading memory for speed (sine tables, CRC tables)

## Robustness
- [[Error Handling]]: Detecting and responding to failures: return codes, retries, safe states
- [[Error Codes]]: Functions returning a status (like HAL_StatusTypeDef) instead of failing silently
- [[Fail-Safe State]]: The state the system goes to when something goes wrong, e.g
- [[Graceful Degradation]]: Continuing with reduced function when part of the system fails
- [[Timeouts Everywhere]]: Every wait on hardware should have a timeout so a dead peripheral can't hang the system
- [[Assert Handler]]: What happens when an assertion fails in firmware: log, halt in debug, reset in production
- [[Logging]]: Recording events and errors (to UART, RAM buffer or flash) for later diagnosis
- [[Trace Buffer]]: A RAM buffer of recent events that can be inspected after a crash
- [[Configuration Management]]: Keeping settings (calibration, IDs) separate from code and stored safely
- [[Version Information in Firmware]]: Embedding the version and git hash in the binary so you know what's running
- [[Semantic Versioning]]: MAJOR.MINOR.PATCH version numbers
- [[Calibration]]: Measuring and storing corrections for a particular unit's sensors
- [[Initialisation Order]]: The order modules start in matters: clocks before peripherals, peripherals before drivers that use them
- [[Code Generation]]: Tools writing code for you, like STM32CubeMX's peripheral setup
- [[User Code Sections]]: The USER CODE BEGIN/END comments in CubeMX-generated files: only code between them survives regeneration
- [[Portability]]: Code that moves to another chip or compiler with little change

## Related
- [[Firmware - Map]]
