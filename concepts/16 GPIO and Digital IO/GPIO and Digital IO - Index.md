---
tags: [index, gpio]
status: index
gen: 9f7bc8e03002
---
# GPIO and Digital IO - Index

Pins: the simplest peripheral and the one every other peripheral goes through. Module 3 of the course.

## GPIO
- [[GPIO]]: A pin software can drive high or low or read
- [[GPIO Port]]: A group of up to 16 pins (GPIOA, GPIOB ...) sharing one set of registers
- [[Pin Naming]]: STM32 pins are named by port and number: PA5 is port A, pin 5
- [[GPIO Mode]]: Input, output, alternate function or analog, set by the MODER register
- [[GPIO Input Mode]]: The pin is read through the input data register (IDR)
- [[GPIO Output Mode]]: The pin is driven from the output data register (ODR)
- [[GPIO Analog Mode]]: Disconnects the digital input: for ADC pins and to save power on unused pins
- [[Alternate Function]]: Hands a pin to a peripheral (UART TX, SPI SCK, TIM channel)
- [[Pin Multiplexing]]: Each pin can serve several functions; you choose one, which is why pin planning matters
- [[Pinout]]: Which signal is on which pin of a package or board
- [[Push-Pull Output]]: Actively drives both high and low
- [[Open-Drain Output]]: Only pulls low; a pull-up makes the high
- [[Pull-Up Resistor]]: Weakly holds a line high when nothing drives it
- [[Pull-Down Resistor]]: Weakly holds a line low when nothing drives it
- [[Floating Input]]: An input with nothing driving it and no pull: reads random values and picks up noise
- [[GPIO Output Speed]]: The OSPEEDR setting controlling edge rate
- [[Drive Strength]]: How much current a pin can source or sink
- [[Five-Volt Tolerant Pin]]: A pin that can take 5 V inputs even though the chip runs at 3.3 V (only while configured as input/AF)
- [[BSRR Atomic Set and Reset]]: Writing GPIOx BSRR sets or resets pins in one write, with no read-modify-write and so no race with interrupts
- [[GPIO Lock]]: The LCKR register can freeze a pin's configuration until the next reset
- [[Current-Limiting Resistor]]: A resistor in series with an LED or input to keep current safe

## Inputs
- [[Debouncing]]: Filtering the rapid on-off bounce of a mechanical switch (1-20 ms) in hardware or software
- [[Software Debounce]]: Accepting a new button state only after it has been stable for some milliseconds
- [[Button Matrix]]: Buttons wired in rows and columns, scanned to read many keys with few pins
- [[Keypad Scanning]]: Driving one row at a time and reading the columns
- [[Charlieplexing]]: Driving many LEDs from few pins using tri-state outputs
- [[Bit-Banging]]: Implementing a protocol by toggling GPIOs in software instead of using a peripheral
- [[Software SPI]]: SPI implemented by bit-banging GPIOs

## External interrupts
- [[EXTI]]: The extended interrupt controller: turns pin edges (and some internal events) into interrupts or wake-ups
- [[EXTI Line]]: One input of the EXTI: lines 0-15 come from pins with that number on any port, chosen in SYSCFG
- [[Edge Detection]]: Triggering on rising, falling or both edges of a signal
- [[System Configuration Controller]]: STM32 peripheral routing EXTI lines to ports and holding misc settings like memory remap
- [[Interrupt on Change]]: An interrupt when an input changes state, the EXTI's main job

## Related
- [[Firmware - Map]]
