---
tags: [reference, bitfield, stm32l412, rcc]
status: stub
gen: f5ce514efad6
---
# RCC_BDCR.LSEON

**LSE oscillator enable**

| | |
|---|---|
| Register | [[RCC_BDCR]] |
| Bits | `[0]` (1 bit) |
| Access | read-write |
| Reset value | `0` (`0x0`) |
| CMSIS macros | `RCC_BDCR_LSEON`, `RCC_BDCR_LSEON_Msk`, `RCC_BDCR_LSEON_Pos` |

## In C
```c
RCC->BDCR |= RCC_BDCR_LSEON;    // set
RCC->BDCR &= ~RCC_BDCR_LSEON;   // clear
if (RCC->BDCR & RCC_BDCR_LSEON) { }  // test
```

## Driver functions that use it
[[LL_RCC_LSE_Disable]], [[LL_RCC_LSE_Enable]]

## Related
- [[RCC_BDCR]]

## My notes


## Sources
- `STM32L412.svd` (STM32CubeIDE device database); RM0394 (STM32L41xxx/42xxx/43xxx/44xxx/45xxx/46xxx reference manual)
- CMSIS device header `stm32l412xx.h` (STMicroelectronics/cmsis_device_l4)
