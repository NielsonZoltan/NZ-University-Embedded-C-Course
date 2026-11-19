---
tags: [reference, bitfield, stm32l412, rcc]
status: stub
gen: 181de97bea75
---
# RCC_AHB2SMENR.RNGSMEN

**Random Number Generator clocks enable during Sleep and Stop modes**

| | |
|---|---|
| Register | [[RCC_AHB2SMENR]] |
| Bits | `[18]` (1 bit) |
| Access | read-write |
| Reset value | `1` (`0x1`) |
| CMSIS macros | `RCC_AHB2SMENR_RNGSMEN`, `RCC_AHB2SMENR_RNGSMEN_Msk`, `RCC_AHB2SMENR_RNGSMEN_Pos` |

## In C
```c
RCC->AHB2SMENR |= RCC_AHB2SMENR_RNGSMEN;    // set
RCC->AHB2SMENR &= ~RCC_AHB2SMENR_RNGSMEN;   // clear
if (RCC->AHB2SMENR & RCC_AHB2SMENR_RNGSMEN) { }  // test
```

## Related
- [[RCC_AHB2SMENR]]

## My notes


## Sources
- `STM32L412.svd` (STM32CubeIDE device database); RM0394 (STM32L41xxx/42xxx/43xxx/44xxx/45xxx/46xxx reference manual)
- CMSIS device header `stm32l412xx.h` (STMicroelectronics/cmsis_device_l4)
