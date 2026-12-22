---
tags: [index, peripherals]
status: index
gen: c077ffe26f37
---
# Other Peripherals - Index

DMA, watchdogs, the RTC, flash programming and the smaller helpers. Each links to its registers in reference/STM32L412 Registers.

## Peripherals in general
- [[Peripheral]]: A hardware block on the MCU beside the CPU (GPIO, UART, timer, ADC), controlled through memory-mapped registers
- [[Peripheral Initialisation Sequence]]: Enable the clock, configure pins, configure the peripheral, enable its interrupt, then start it
- [[Status Register (peripheral)]]: A register of flags reporting a peripheral's state and events
- [[Control Register (peripheral)]]: A memory-mapped register whose fields configure how a peripheral operates, such as the GPIO port mode register
- [[Data Register]]: The register you read received data from or write data to send
- [[Reset Value]]: A register's value after reset, given in the reference manual
- [[Reserved Bits]]: Register bits with no function
- [[Peripheral Reset]]: RCC registers that reset a single peripheral to its defaults

## DMA
- [[DMA]]: Direct memory access controller: moves data between peripherals and memory without the CPU
- [[DMA Channel]]: One independent transfer path of a DMA controller, linked to a peripheral request
- [[DMA Request Mapping]]: Which peripheral request goes to which channel (CSELR on STM32L4)
- [[DMA Direction]]: Peripheral to memory, memory to peripheral, or memory to memory
- [[DMA Circular Mode]]: The DMA wraps to the start of the buffer and keeps going: continuous ADC or UART reception
- [[DMA Half-Transfer Interrupt]]: Fires when half the buffer is filled, so you can process that half while the other fills
- [[Double Buffering]]: Two buffers: one being filled by hardware while software processes the other
- [[DMA Increment Mode]]: Whether the peripheral and memory addresses advance after each transfer
- [[DMA Data Width]]: Byte, halfword or word per transfer, set separately for peripheral and memory
- [[DMA Priority]]: Which channel wins when several want the bus
- [[DMA Buffer Lifetime]]: DMA keeps writing after a function returns, so DMA buffers must be static or global, never locals

## Watchdogs and safety
- [[Independent Watchdog]]: A watchdog clocked by the LSI, independent of the main clock; can't be stopped once started
- [[Window Watchdog]]: A watchdog that resets if refreshed too late or too early
- [[Watchdog Refresh]]: Reloading the watchdog counter to show the firmware is alive
- [[Watchdog Strategy]]: Refresh only when every important task has checked in, not from a timer interrupt
- [[Firewall (STM32)]]: STM32L4 feature protecting a code and data region from access outside a call gate
- [[Memory Protection]]: Hardware restricting which code may access which memory

## Time
- [[Real-Time Clock]]: Keeps calendar time and date (in BCD), with alarms and wake-up, running from the LSE in low-power modes
- [[RTC Alarm]]: An interrupt at a set time and date
- [[RTC Wake-Up Timer]]: A periodic RTC interrupt that can wake the chip from Stop or Standby
- [[Backup Registers]]: RTC registers kept alive by VBAT across resets and power loss
- [[Timestamp]]: Recording when an event happened, e.g

## Flash and storage
- [[Flash Memory Interface]]: The STM32 peripheral controlling flash reads (wait states, caches) and erase/program operations
- [[Flash Erase and Program]]: Flash must be erased (to all 1s) a page at a time before it can be written; on STM32L4, in 64-bit double words
- [[Flash Page]]: The smallest erasable flash unit: 2 KiB on the STM32L412
- [[Flash Endurance]]: How many erase cycles flash can take (about 10,000)
- [[Flash Unlock Sequence]]: Writing two key values to FLASH KEYR to allow erasing and programming
- [[EEPROM Emulation]]: Storing small settings in flash pages with wear levelling, in place of a real EEPROM
- [[Wear Levelling]]: Spreading writes across flash so no page wears out early
- [[Non-Volatile Storage]]: Keeping settings or logs across power cycles in flash, EEPROM or an SD card
- [[File System (embedded)]]: FatFS or LittleFS on flash or SD for files

## Helpers
- [[CRC Peripheral]]: Hardware that computes CRCs quickly over data written to it
- [[Random Number Generator]]: Hardware true random numbers from analog noise
- [[Unique Device ID]]: A 96-bit number unique to each STM32, readable from a fixed address
- [[Debug MCU Configuration]]: Settings that keep timers and watchdogs stopped (or running) while the core is halted in the debugger
- [[Hardware Semaphore]]: A peripheral for locking resources between cores on multicore chips
- [[Cryptographic Accelerator]]: AES, hash or public-key hardware on some STM32s

## Related
- [[Firmware - Map]]
