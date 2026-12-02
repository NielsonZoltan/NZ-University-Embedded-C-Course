---
tags: [index, architecture]
status: index
gen: ddba620d3a18
---
# Computer Architecture - Index

How a CPU, memory and buses work together. The general ideas behind the Cortex-M specifics in the next section.

## CPU
- [[CPU]]: Fetches, decodes and executes instructions
- [[Microcontroller]]: CPU, flash, RAM and peripherals on one chip
- [[Microprocessor]]: A CPU chip that needs external memory and peripherals; the heart of a PC or a Linux board
- [[System on Chip]]: A chip integrating CPU, memory controllers, peripherals and often GPU and radios
- [[Instruction Set Architecture]]: The instructions, registers and memory model a CPU presents to software
- [[RISC]]: Reduced instruction set: simple, fixed-format instructions; memory accessed only by loads and stores
- [[CISC]]: Complex instruction set, e.g
- [[Load-Store Architecture]]: Arithmetic works only on registers; separate load and store instructions move data to and from memory
- [[CPU Register]]: A small, very fast storage location inside the CPU
- [[Program Counter]]: The register holding the address of the next instruction
- [[Stack Pointer]]: The register holding the top of the stack
- [[Link Register]]: Holds the return address after a function call on ARM
- [[Status Register]]: Holds condition flags and CPU state; on Cortex-M it is xPSR
- [[Condition Flags]]: N (negative), Z (zero), C (carry), V (overflow): set by arithmetic, tested by conditional branches
- [[Overflow Flag]]: Set when a signed result doesn't fit
- [[ALU]]: Arithmetic logic unit: the part of the CPU that adds, subtracts and does bitwise operations
- [[Instruction Cycle]]: Fetch, decode, execute
- [[Pipeline]]: Overlapping the fetch, decode and execute of successive instructions
- [[Branch Penalty]]: Cycles lost refilling the pipeline after a taken branch
- [[Clock Cycle]]: One tick of the CPU clock
- [[Cycles per Instruction]]: How many clock cycles an instruction takes on average
- [[Harvard Architecture]]: Separate buses for instructions and data, so both can be accessed at once
- [[Von Neumann Architecture]]: One shared bus and memory space for code and data
- [[Modified Harvard Architecture]]: Separate instruction and data buses but one shared address space: what Cortex-M uses

## Memory
- [[Memory Hierarchy]]: Registers, cache, RAM, flash, storage: each level bigger and slower
- [[Volatile Memory]]: Memory that loses its contents without power (RAM)
- [[Non-Volatile Memory]]: Memory that keeps its contents without power (flash, EEPROM)
- [[SRAM]]: Static RAM: fast, needs no refresh, used for MCU RAM
- [[DRAM]]: Dynamic RAM: dense but needs refreshing
- [[Flash Memory]]: Non-volatile memory erased in pages or sectors and written in words
- [[ROM]]: Read-only memory, programmed at manufacture
- [[Cache]]: A small fast memory holding recently used data
- [[Cache Coherency]]: Keeping cached copies consistent with memory, a problem with DMA on CPUs that have a cache
- [[Address Space]]: The range of addresses a CPU can generate: 4 GiB on a 32-bit CPU
- [[Memory Map]]: Which address ranges belong to flash, RAM and peripherals
- [[Memory-Mapped I O]]: Peripherals controlled by reading and writing addresses, just like memory
- [[Memory-Mapped Register]]: A hardware register at a fixed address, read and written through a volatile pointer
- [[Port-Mapped I O]]: Peripherals in a separate I/O address space reached with special instructions (x86)
- [[Unaligned Access]]: Reading a multi-byte value from an address not a multiple of its size
- [[Word Access]]: A 32-bit read or write

## Buses
- [[Bus]]: Shared wires carrying addresses, data and control between parts of a system
- [[Bus Matrix]]: The interconnect letting several bus masters (CPU, DMA) reach several slaves at once
- [[Bus Master]]: A device that can start bus transfers: the CPU, a DMA controller
- [[AMBA]]: ARM's family of on-chip bus standards: AHB, APB, AXI
- [[AHB]]: Advanced High-performance Bus: the fast bus for memory, DMA and fast peripherals
- [[APB]]: Advanced Peripheral Bus: a slower, simpler bus for most peripherals, bridged from AHB
- [[Bus Bridge]]: Connects two buses, e.g
- [[Wait State]]: An extra cycle the CPU waits for slow memory
- [[Bit-Banding]]: A Cortex-M3/M4 feature mapping each bit of a memory region to its own word, so one bit can be set atomically
- [[Endianness (CPU)]]: Cortex-M is little-endian

## Instruction sets
- [[Assembly Language]]: Human-readable machine instructions
- [[Machine Code]]: The binary instructions the CPU actually runs
- [[Instruction Encoding]]: How an instruction is packed into bits, e.g
- [[Addressing Mode]]: How an instruction finds its operand: immediate, register, register plus offset
- [[Immediate Value]]: A constant encoded inside an instruction
- [[Calling Convention]]: The rules for passing arguments, returning values and preserving registers across calls
- [[AAPCS]]: ARM's procedure call standard: arguments in R0-R3, result in R0, R4-R11 preserved by the callee
- [[Interrupt (concept)]]: A hardware signal that pauses normal code to run a handler
- [[Exception (CPU)]]: Any event that diverts the CPU to a handler: interrupts, faults, system calls
- [[Privilege Level]]: Whether code may access everything (privileged) or is restricted (unprivileged)
- [[DMA (concept)]]: Hardware that moves data between memory and peripherals without the CPU
- [[Watchdog (concept)]]: A timer that resets the system unless software proves it is alive
- [[Multicore]]: Several CPU cores on one chip
- [[Inter-Processor Communication]]: Passing data and signals between cores

## Related
- [[Firmware - Map]]
