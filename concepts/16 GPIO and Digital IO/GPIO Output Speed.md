---
tags: [concept, gpio, group-gpio]
status: seed
---
# GPIO Output Speed

## The idea
The OSPEEDR setting controlling edge rate. Use the slowest that works to reduce EMI.

Despite the name, `OSPEEDR` doesn't set a frequency. It selects how strongly the output driver
switches, which sets the [[Slew Rate]] (how fast the pin rises and falls) and so the highest
frequency the pin can toggle cleanly into a given load. 2 bits per pin:

| OSPEEDR | HAL name |
|---|---|
| `00` | `GPIO_SPEED_FREQ_LOW` |
| `01` | `GPIO_SPEED_FREQ_MEDIUM` |
| `10` | `GPIO_SPEED_FREQ_HIGH` |
| `11` | `GPIO_SPEED_FREQ_VERY_HIGH` |

The maximum toggle frequency for each setting depends on the supply voltage and the load
capacitance; it's in the datasheet's I/O AC characteristics table.

## Why it matters
- Fast edges radiate: sharp current spikes cause [[EMI]], [[Ringing]] on longer traces, crosstalk and
  ground bounce. An LED or a chip-select toggling at a few kHz gains nothing from very high speed.
- Too slow is also a bug: a fast SPI clock on a low-speed pin has rounded, slow edges and can
  violate the slave's timing.
- Rule of thumb: start low, raise it only for signals that need it (fast SPI, SDIO, high-rate timer
  outputs), and check the edges on a scope.

## In our designs
- Module 4's LL example sets the LED pin to `LL_GPIO_SPEED_FREQ_LOW`, the right choice for a blink.
- STM32L412 reset values: `GPIOB_OSPEEDR = 0x00000000` (all low), while `GPIOA_OSPEEDR = 0x0C000000`
  puts PA13 (SWDIO) at very high speed for the debugger.
- CubeMX sets speed per pin in the GPIO settings; peripheral pins sometimes default higher than they
  need.

## Related
- [[Slew Rate]]
- [[GPIOA_OSPEEDR]]
- [[EMI]]
- [[GPIO and Digital IO - Index]]

## Check yourself
- Does `OSPEEDR` set the frequency a pin toggles at? What does it set?
- Why would you not just set every pin to very high speed?
- Where do you find the maximum frequency for "medium" speed at 3.3 V and 50 pF?

## My notes


## Sources
- OSPEEDR encoding: RM0394, GPIO registers ("GPIO port output speed register"); reset values in
  [[GPIOA_OSPEEDR]] (from `STM32L412.svd`).
- Maximum frequency per speed setting: STM32L412xx datasheet, I/O AC characteristics.
- EMI guidance: ST AN4899 (STM32 GPIO configuration for hardware settings and low-power
  consumption); general practice.
- Module 4 LL example: [04_timers_interrupts/examples/led_toggle_ll.c](../../04_timers_interrupts/examples/led_toggle_ll.c)
