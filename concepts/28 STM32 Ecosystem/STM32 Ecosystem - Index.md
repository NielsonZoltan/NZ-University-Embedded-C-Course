---
tags: [index, stm32]
status: index
gen: e65b5de0d169
---
# STM32 Ecosystem - Index

ST's chips, boards, tools, libraries and documents: the specific world the course works in.

## Chips and boards
- [[STM32]]: ST's family of ARM Cortex-M microcontrollers
- [[STM32 Naming]]: STM32L412KB: L = low power, 4 = series (Cortex-M4), 12 = line, K = 32 pins, B = 128 KiB flash
- [[STM32L4 Series]]: ST's ultra-low-power Cortex-M4 line with FPU, up to 80 MHz
- [[STM32L412]]: The course's MCU: Cortex-M4F at 80 MHz, 128 KiB flash, 40 KiB SRAM, USB, 12-bit ADCs, no DAC
- [[NUCLEO-L412KB]]: ST's 32-pin Nucleo board for the STM32L412KB, with an on-board ST-LINK and virtual COM port
- [[Nucleo Board]]: ST's cheap development boards: Nucleo-32, -64 and -144, all with an ST-LINK
- [[Discovery Board]]: ST's feature-rich evaluation boards with sensors and displays
- [[ST-LINK]]: ST's debug probe, built into Nucleo boards: SWD, flashing and a virtual COM port
- [[STM32 Product Lines]]: F (mainstream), G (general), L (low power), U (ultra-low-power), H (high performance), W (wireless), C (entry)

## Software
- [[STM32CubeIDE]]: ST's Eclipse-based IDE with CubeMX, GCC and the debugger built in
- [[STM32CubeMX]]: ST's graphical tool for pins, clocks and peripheral setup that generates initialisation code
- [[ioc File]]: The CubeMX project file storing the pin and peripheral configuration
- [[STM32CubeProgrammer]]: ST's tool for flashing, option bytes and reading memory over ST-LINK, UART or USB
- [[STM32Cube Firmware Package]]: A series' HAL, LL, CMSIS, middleware and examples (STM32CubeL4)
- [[STM32CubeMonitor]]: ST's tool for plotting variables from a running target
- [[HAL (Hardware Abstraction Layer)]]: ST's high-level, portable peripheral API (HAL_GPIO_WritePin, HAL_UART_Transmit)
- [[LL (Low-Layer) Drivers]]: ST's thin inline functions over the registers (LL_GPIO_SetOutputPin): fast and small
- [[HAL vs LL vs CMSIS]]: CMSIS: ARM's core and register definitions
- [[HAL Handle]]: The struct (UART_HandleTypeDef, TIM_HandleTypeDef) holding a peripheral instance's configuration and state
- [[HAL MSP Callbacks]]: HAL_xxx_MspInit: user hooks that set up clocks, pins and interrupts for a peripheral
- [[HAL Callbacks]]: Weak functions like HAL_UART_RxCpltCallback that you override to handle events
- [[HAL Status]]: HAL_OK, HAL_ERROR, HAL_BUSY, HAL_TIMEOUT: what most HAL functions return
- [[HAL Blocking vs IT vs DMA]]: Most HAL drivers come in three flavours: polling, interrupt (_IT) and DMA (_DMA)
- [[HAL Utilities]]: HAL core functions: HAL_Init, HAL_Delay, HAL_GetTick, HAL_IncTick
- [[HAL_Delay]]: Blocks for N milliseconds using the HAL tick
- [[Device Header]]: stm32l412xx.h: CMSIS register structs, bit definitions and IRQ numbers for the chip
- [[Middleware]]: Higher-level stacks shipped with Cube: USB device, FatFS, FreeRTOS, TouchSensing

## Documents
- [[Reference Manual]]: ST's register-level description of every peripheral in a series (RM0394 for STM32L41x/42x)
- [[Datasheet (STM32)]]: The chip-specific document: pinout, electrical characteristics, package, alternate functions
- [[Programming Manual]]: ARM core details for ST chips: instruction set, core peripherals (PM0214 for Cortex-M4)
- [[Errata Sheet]]: ST's list of known silicon bugs and workarounds
- [[Application Note]]: ST documents explaining how to use a feature well, e.g
- [[User Manual (board)]]: The Nucleo or Discovery board document: schematics, jumpers, solder bridges
- [[Solder Bridge]]: A pad pair on a board you bridge or open with solder to change connections

## Related
- [[Firmware - Map]]
