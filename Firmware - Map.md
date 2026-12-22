---
tags: [map]
---
# Firmware - Map

The path through firmware programming, in learning order. Every base concept already has a note; most are
**stubs** (one line plus links) waiting for you to fill them in as you learn. See "Using this vault" at the bottom.

## 1. Foundations
- [[Number Systems and Data - Index|Number systems and data]]: [[Binary]], [[Hexadecimal]], [[Two's Complement]], [[Bit Mask]], [[Endianness]], [[Fixed-Point Arithmetic]]
- [[Digital Logic - Index|Digital logic]]: [[Logic Gate]], [[Flip-Flop]], [[Shift Register]], [[Tri-State]], [[Open-Drain Output]]
- [[Electronics Fundamentals - Index|Electronics fundamentals]]: [[Ohm's Law]], [[Voltage Divider]], [[RC Circuit]], [[Decoupling Capacitor]], [[Oscilloscope]]
- [[Electronic Components - Index|Electronic components]]: [[Resistor]], [[Capacitor]], [[MOSFET]], [[LDO Regulator]], [[Datasheet]]

## 2. The C language (course modules 1-2)
- [[C Language Basics - Index|C basics]]: [[Fixed-Width Integer Types]], [[Operator Precedence]], [[Integer Promotion]], [[Pass by Value]], [[Switch Statement]]
- [[C Pointers Memory and Data - Index|Pointers, memory and data]]: [[Pointer]], [[Array Decay]], [[C String]], [[Struct Padding]], [[volatile]], [[static]], [[Stack]]
- [[C Preprocessor UB and Style - Index|Preprocessor, UB and style]]: [[Macro]], [[Include Guard]], [[Conditional Compilation]], [[Undefined Behaviour]], [[MISRA C]]
- [[C Standard Library - Index|C standard library]]: [[newlib]], [[Retargeting printf]], [[printf Format Specifiers]]. Every function: [[C Standard Library]] → reference/C Library
- [[Build Toolchain - Index|Build toolchain]]: [[Compilation Stages]], [[Linker]], [[ELF File]], [[Map File]], [[Make]]. Every option: [[GCC Options - Warnings]], [[GCC Options - Optimisation]], [[GCC Options - ARM Target]], [[Linker Options Index]]

## 3. The machine
- [[Computer Architecture - Index|Computer architecture]]: [[CPU]], [[Pipeline]], [[Memory Map]], [[Memory-Mapped Register]], [[Bus Matrix]]
- [[ARM Cortex-M - Index|ARM Cortex-M]]: [[ARM Cortex-M4]], [[Exception (Cortex-M)]], [[NVIC]], [[Vector Table]], [[HardFault]], [[SysTick]]. Core registers: [[Cortex-M4 Core Register Map]]
- [[Thumb-2 Instruction Set - Index|Thumb-2 instruction set]]: read [[Disassembly]] to see what the compiler made
- [[Memory Linker and Startup - Index|Memory, linker and startup]] (module 7): [[Linker Script]], [[Data Section (.data)]], [[BSS Section (.bss)]], [[Startup Code]], [[Boot Mode]]

## 4. Peripherals (course modules 3-6)
- [[Clocks and Power - Index|Clocks and power]]: [[Reset and Clock Control]], [[Clock Tree]], [[Peripheral Clock Enable]], [[Low-Power Modes]]
- [[GPIO and Digital IO - Index|GPIO]] (module 3): [[GPIO Mode]], [[Push-Pull Output]], [[Pull-Up Resistor]], [[Debouncing]], [[EXTI]]
- [[Interrupts and Concurrency - Index|Interrupts and concurrency]] (module 4): [[Interrupt Service Routine]], [[Race Condition]], [[Critical Section]], [[Atomic Operation]]
- [[Timers and PWM - Index|Timers and PWM]] (module 4): [[Timer]], [[Timer Frequency Formula]], [[PWM]], [[Input Capture]], [[Dead Time]]
- [[Serial Communication - Index|Serial communication]] (modules 3 and 5): [[UART]], [[SPI]], [[I2C]], [[USB]], [[CRC]], [[Framing]]
- [[Analog Peripherals - Index|Analog]] (module 6): [[ADC]], [[ADC Sample Time]], [[Oversampling]], [[Analog Comparator]]
- [[Other Peripherals - Index|Other peripherals]]: [[DMA]], [[Independent Watchdog]], [[Real-Time Clock]], [[Flash Erase and Program]]
- Every register and bit field on the chip: [[STM32L412 Register Map]]. Every interrupt: [[STM32L412 Interrupt List]]

## 5. Building real firmware (modules 8-9)
- [[STM32 Ecosystem - Index|STM32 ecosystem]]: [[STM32CubeIDE]], [[STM32CubeMX]], [[HAL vs LL vs CMSIS]], [[Reference Manual]]. Every driver function: [[HAL Drivers Index]], [[LL Drivers Index]], [[CMSIS-Core Functions Index]]
- [[Embedded Software Design - Index|Embedded software design]]: [[Super Loop]], [[State Machine]], [[Ring Buffer]], [[Device Driver]], [[Error Handling]]
- [[Data Structures and Algorithms - Index|Data structures and algorithms]]: [[Queue (data structure)]], [[Memory Pool]], [[Binary Search]]
- [[Debugging and Testing - Index|Debugging and testing]]: start with [[First Bring-Up with a Debugger]] and [[Debug Connections]], then [[Debugger]], [[Breakpoint]], [[Watchpoint]], [[HardFault Analysis]], [[Logic Analyzer]], [[Unit Testing]]. Every gdb command: [[GDB Commands - Breakpoints]], [[GDB Commands - Data]], [[GDB Commands - Running]]

## 6. Beyond the course
- [[RTOS - Index|RTOS]]: [[Task]], [[Mutex]], [[Message Queue]], [[Priority Inversion]], [[FreeRTOS]]
- [[Signal Processing and Control - Index|Signal processing and control]]: [[Moving Average Filter]], [[Aliasing]], [[PID Controller]] (leads into the motor control course)
- [[Reliability Safety and Security - Index|Reliability, safety and security]]: [[Watchdog Strategy]], [[Bootloader]], [[Secure Boot]], [[Functional Safety]]
- [[Tools and Workflow - Index|Tools and workflow]]: [[Git]], [[Continuous Integration]], [[Anki]], [[Obsidian]]

## Using this vault
- **Concept notes** (`concepts/`) are the ideas. Each has The idea, Why it matters, In our designs, Related, Check yourself,
  My notes, Sources. When you learn one, fill it in and change `status:` from `stub` to `seed` (written) or `solid`
  (reviewed by someone).
- **Reference notes** (`reference/`) are generated from real sources: the STM32L412 SVD and CMSIS headers, ST's HAL/LL
  driver comments, and the ARM toolchain's own help (gcc, ld, gdb, newlib). Add your own notes under **My notes**.
- **Regenerating** (`python tools/vault/generate.py`) never overwrites a note you've edited, not even by one character.
- Things worth memorising go in `flashcards/` too (see [[Anki]]).
- Writing a new note: `_templates/Concept.md` (Obsidian: *Insert template*). New notes land in `concepts/`.
