---
tags: [reference, bitfield, stm32l412, rcc]
status: stub
gen: f2986ace2bd2
---
# RCC_AHB2ENR.GPIOHEN

**IO port H clock enable**

| | |
|---|---|
| Register | [[RCC_AHB2ENR]] |
| Bits | `[7]` (1 bit) |
| Access | read-write |
| Reset value | `0` (`0x0`) |
| CMSIS macros | `RCC_AHB2ENR_GPIOHEN`, `RCC_AHB2ENR_GPIOHEN_Msk`, `RCC_AHB2ENR_GPIOHEN_Pos` |

## In C
```c
RCC->AHB2ENR |= RCC_AHB2ENR_GPIOHEN;    // set
RCC->AHB2ENR &= ~RCC_AHB2ENR_GPIOHEN;   // clear
if (RCC->AHB2ENR & RCC_AHB2ENR_GPIOHEN) { }  // test
```

## Related
- [[RCC_AHB2ENR]]

## My notes


## Sources
- `STM32L412.svd` (STM32CubeIDE device database); RM0394 (STM32L41xxx/42xxx/43xxx/44xxx/45xxx/46xxx reference manual)
- CMSIS device header `stm32l412xx.h` (STMicroelectronics/cmsis_device_l4)
