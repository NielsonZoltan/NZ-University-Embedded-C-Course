---
tags: [index, cortex-m]
status: index
gen: 4e6a81df954c
---
# ARM Cortex-M - Index

The CPU core inside the STM32L412: its registers, modes, exceptions and core peripherals. Core registers are in reference/Cortex-M4 Core Registers.

## Family
- [[ARM]]: The company that designs the ARM architecture and licenses CPU cores to chip makers like ST
- [[ARM Cortex-M]]: ARM's microcontroller core family: M0/M0+ (small), M3, M4 (DSP + FPU), M7, M23/M33 (TrustZone), M55/M85
- [[ARM Cortex-M4]]: The STM32L412's core: 32-bit ARMv7E-M with DSP instructions and an optional single-precision FPU
- [[ARM Cortex-M0+]]: The smallest, lowest-power Cortex-M (ARMv6-M), a reduced instruction set
- [[ARM Cortex-M33]]: ARMv8-M core with TrustZone security, used in newer STM32s (L5, U5)
- [[ARM Cortex-M7]]: The fastest Cortex-M: superscalar, with caches and a double-precision FPU option
- [[ARMv7-M]]: The architecture of Cortex-M3/M4/M7; v7E-M adds DSP instructions
- [[Thumb-2]]: ARM's mixed 16/32-bit instruction set
- [[Thumb Bit]]: Bit 0 of a branch target address must be 1 on Cortex-M to stay in Thumb state; function pointers have it set

## Registers
- [[General-Purpose Registers]]: R0-R12: 13 32-bit registers for data and addresses
- [[Main Stack Pointer]]: The stack pointer used after reset and by exception handlers
- [[Process Stack Pointer]]: A second stack pointer, used by RTOS tasks so each has its own stack
- [[xPSR]]: The combined program status register: APSR (flags), IPSR (current exception number), EPSR (Thumb bit)
- [[IPSR]]: Holds the number of the exception being handled; 0 in thread mode
- [[PRIMASK]]: When 1, masks all configurable-priority exceptions
- [[FAULTMASK]]: When 1, masks everything except NMI, including HardFault escalation
- [[BASEPRI]]: Masks exceptions at or below a priority level, leaving more urgent ones enabled
- [[CONTROL Register]]: Selects the stack pointer (MSP/PSP), privilege, and whether FPU context is active
- [[Special Registers]]: PRIMASK, FAULTMASK, BASEPRI, CONTROL and xPSR, accessed with MRS and MSR

## Modes
- [[Thread Mode]]: Where normal code runs
- [[Handler Mode]]: Where exception handlers run, always privileged and on the MSP
- [[Privileged and Unprivileged]]: Unprivileged code can't change system registers or mask interrupts

## Exceptions
- [[Exception (Cortex-M)]]: Reset, NMI, faults, SVCall, PendSV, SysTick and external interrupts, each with a vector and a priority
- [[Exception Number]]: The index of an exception: 1 Reset, 2 NMI, 3 HardFault, 
- [[IRQ Number]]: An external interrupt's number: exception number minus 16
- [[Reset Exception]]: The first exception: loads the initial SP and jumps to Reset_Handler
- [[NMI]]: An exception that can't be disabled
- [[HardFault]]: The catch-all fault: bad memory access, invalid instruction, or an escalated fault
- [[MemManage Fault]]: A fault from an MPU violation or executing from non-executable memory
- [[BusFault]]: A fault from a bus error, e.g
- [[UsageFault]]: A fault from an undefined instruction, invalid state, unaligned access or divide by zero (if enabled)
- [[Imprecise BusFault]]: A BusFault reported some instructions after the write that caused it, so the stacked PC isn't exact
- [[INVSTATE]]: UsageFault flag: tried to execute with the Thumb bit clear, often a bad function pointer
- [[UNDEFINSTR]]: UsageFault flag: tried to execute an undefined instruction, often jumping into data
- [[Fault Escalation]]: A fault that can't be handled (disabled or too low priority) becomes a HardFault
- [[Fault Status Registers]]: CFSR, HFSR, MMFAR and BFAR in the SCB: why and where a fault happened
- [[SVCall]]: The exception triggered by the SVC instruction: a system call into privileged code
- [[PendSV]]: A software-triggered, lowest-priority exception used by RTOSes to switch context
- [[SysTick]]: A 24-bit down-counting timer built into the core, usually ticking every 1 ms

## Exception handling
- [[Vector Table]]: The table of initial SP and handler addresses at the start of flash (or wherever VTOR points)
- [[VTOR]]: Vector Table Offset Register: moves the vector table, e.g
- [[Exception Entry]]: The core automatically pushes R0-R3, R12, LR, PC and xPSR, then jumps to the handler
- [[Stacking]]: The automatic push of eight registers on exception entry
- [[Lazy Stacking]]: Reserving stack space for FPU registers on entry but only saving them if the handler uses the FPU
- [[Exception Return]]: Returning from a handler by loading a special EXC_RETURN value into the PC
- [[EXC_RETURN]]: The special value in LR inside a handler that tells the core how to return (which stack, FPU frame or not)
- [[Tail-Chaining]]: Going straight from one handler to the next pending one without restoring and re-saving registers
- [[Late Arrival]]: A higher-priority interrupt arriving during stacking takes over the stacking already in progress
- [[Interrupt Latency]]: The time from an interrupt request to the first instruction of its handler: 12 cycles on Cortex-M4
- [[Preemption]]: A higher-priority exception interrupting a lower-priority handler
- [[Nested Interrupts]]: Handlers interrupting other handlers by priority

## Core peripherals
- [[NVIC]]: Nested Vectored Interrupt Controller: enables, prioritises and pends interrupts
- [[Interrupt Priority]]: Each interrupt's urgency
- [[Priority Grouping]]: Splitting priority bits into preempt priority and subpriority
- [[Pending Interrupt]]: An interrupt that has been requested but not yet serviced
- [[System Control Block]]: Core registers for system control: vector table offset, fault status, sleep settings, reset
- [[System Reset Request]]: Resetting the MCU from software through SCB AIRCR (NVIC_SystemReset)
- [[Sleep on Exit]]: A mode where the core goes back to sleep as soon as an interrupt handler returns
- [[Memory Protection Unit]]: Hardware that enforces access rules on memory regions, catching wild writes and stack overflows
- [[Floating-Point Unit]]: Hardware for float arithmetic
- [[DSP Instructions]]: Cortex-M4 SIMD and saturating instructions for signal processing
- [[SIMD]]: Single instruction, multiple data: one instruction on several 8- or 16-bit values packed in a register
- [[Saturating Instructions]]: SSAT and USAT clamp results instead of wrapping
- [[Debug Halting Control]]: Core registers that let a debugger halt and step the CPU
- [[DWT]]: Data Watchpoint and Trace: hardware watchpoints and a cycle counter (CYCCNT) for timing code
- [[Cycle Counter]]: DWT CYCCNT counts CPU cycles: the most precise way to time code
- [[ITM]]: Instrumentation Trace Macrocell: lets firmware send printf-style data out through the SWO pin
- [[TPIU]]: Trace Port Interface Unit: formats trace data for the SWO pin or trace port
- [[FPB]]: Flash Patch and Breakpoint unit: provides the hardware breakpoints (6 on Cortex-M4)
- [[Private Peripheral Bus]]: The 0xE0000000 region where the core's own peripherals (NVIC, SCB, SysTick) live
- [[CMSIS]]: ARM's Cortex Microcontroller Software Interface Standard: core headers, register definitions and functions shared by every Cortex-M vendor
- [[TrustZone]]: ARMv8-M security extension splitting the chip into secure and non-secure worlds
- [[Sleep Instructions]]: WFI waits for an interrupt; WFE waits for an event

## Related
- [[Firmware - Map]]
