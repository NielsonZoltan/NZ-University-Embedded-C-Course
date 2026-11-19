---
tags: [reference, bitfield, stm32l412, rcc]
status: stub
gen: 1e836412b23f
---
# RCC_AHB2ENR.GPIOAEN

**IO port A clock enable**

| | |
|---|---|
| Register | [[RCC_AHB2ENR]] |
| Bits | `[0]` (1 bit) |
| Access | read-write |
| Reset value | `0` (`0x0`) |
| CMSIS macros | `RCC_AHB2ENR_GPIOAEN`, `RCC_AHB2ENR_GPIOAEN_Msk`, `RCC_AHB2ENR_GPIOAEN_Pos` |

## In C
```c
RCC->AHB2ENR |= RCC_AHB2ENR_GPIOAEN;    // set
RCC->AHB2ENR &= ~RCC_AHB2ENR_GPIOAEN;   // clear
if (RCC->AHB2ENR & RCC_AHB2ENR_GPIOAEN) { }  // test
```

## Related
- [[RCC_AHB2ENR]]

## My notes


## Sources
- `STM32L412.svd` (STM32CubeIDE device database); RM0394 (STM32L41xxx/42xxx/43xxx/44xxx/45xxx/46xxx reference manual)
- CMSIS device header `stm32l412xx.h` (STMicroelectronics/cmsis_device_l4)
