---
tags: [index, clocks-power]
status: index
gen: 7f50dda8542a
---
# Clocks and Power - Index

Where every clock on the chip comes from, and how to spend as little power as possible. Peripherals don't work until their clock is on.

## Clocks
- [[Reset and Clock Control]]: The STM32 peripheral that selects clock sources, sets the PLL and enables each peripheral's clock
- [[Clock Tree]]: The diagram of clock sources, PLL, dividers and which peripheral gets which clock
- [[System Clock]]: The main clock the core runs from, up to 80 MHz on the STM32L412
- [[HCLK]]: The AHB bus and core clock, SYSCLK divided by the AHB prescaler
- [[PCLK1 and PCLK2]]: The APB1 and APB2 peripheral clocks
- [[Peripheral Clock Enable]]: Turning on a peripheral's clock in RCC (e.g
- [[HSI]]: High-speed internal 16 MHz RC oscillator
- [[HSE]]: High-speed external oscillator: a crystal or clock input, accurate
- [[MSI]]: Multi-speed internal oscillator (100 kHz-48 MHz) on STM32L4, the default clock after reset (4 MHz)
- [[MSI PLL Mode]]: Locking the MSI to the LSE crystal for accuracy good enough for USB
- [[LSI]]: Low-speed internal 32 kHz oscillator, used by the independent watchdog
- [[LSE]]: Low-speed external 32.768 kHz crystal, for an accurate RTC
- [[PLL]]: Phase-locked loop: multiplies a clock up to a higher frequency
- [[Prescaler]]: A divider that slows a clock down
- [[Clock Configuration]]: Setting up the oscillators, PLL, prescalers and flash wait states, usually in SystemClock_Config
- [[Flash Wait States]]: Extra cycles inserted when reading flash at higher clock speeds
- [[Flash Accelerator]]: ST's prefetch buffer and instruction/data caches (ART) that hide flash wait states
- [[Clock Security System]]: Detects an HSE failure and switches to the HSI, raising an NMI
- [[Clock Output]]: Outputs an internal clock on a pin (MCO) so you can measure it
- [[Clock Recovery System]]: Trims the 48 MHz internal oscillator against USB frames, so USB works without a crystal
- [[HSI48]]: The 48 MHz internal oscillator for USB and the RNG
- [[Clock Accuracy]]: How close a clock is to its nominal frequency, in % or ppm

## Power
- [[Power Control (PWR)]]: The STM32 peripheral managing voltage scaling, low-power modes and wake-up sources
- [[Low-Power Modes]]: Sleep, Low-power run, Stop 0/1/2, Standby and Shutdown on STM32L4, trading features for current
- [[Run Mode]]: Normal operation with the core running
- [[Low-Power Run Mode]]: Running from a slow clock (≤2 MHz) with the regulator in low-power mode
- [[Sleep Mode]]: The core stops; peripherals keep running and any interrupt wakes it
- [[Stop Mode]]: Most clocks stop, RAM and registers are kept; wakes on EXTI, RTC or some peripherals
- [[Standby Mode]]: Almost everything is off and RAM is lost (except optionally SRAM2); waking up is like a reset
- [[Shutdown Mode]]: The lowest-power mode: even the brown-out reset is off
- [[Wake-Up Source]]: What can bring the chip out of a low-power mode: wake-up pins, RTC alarm, EXTI, LPUART
- [[Wake-Up Pin]]: A dedicated pin that can wake the chip from Standby or Shutdown
- [[Voltage Scaling]]: Running the core regulator at a lower voltage (Range 2) for less power at a lower maximum clock
- [[Current Consumption]]: How much current the MCU and board draw, the number that sets battery life
- [[Battery Life Estimation]]: Capacity divided by average current, accounting for how long each mode lasts
- [[Duty Cycling]]: Waking briefly to work, then sleeping again, to cut average current
- [[Power Domain]]: A part of the chip with its own supply that can be powered separately, like VBAT for the RTC
- [[VBAT]]: A backup supply pin keeping the RTC and backup registers alive when main power is off
- [[Power Profiling]]: Measuring current over time to see where the energy goes
- [[Leakage Current]]: Small currents flowing even when circuits are off
- [[Floating Pin Power Drain]]: Unused inputs left floating can switch randomly and waste power

## Related
- [[Firmware - Map]]
