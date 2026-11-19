---
tags: [reference, bitfield, stm32l412, rcc]
status: stub
gen: cc9bf9e1d125
---
# RCC_BDCR.LSERDY

**LSE oscillator ready**

| | |
|---|---|
| Register | [[RCC_BDCR]] |
| Bits | `[1]` (1 bit) |
| Access | read-only |
| Reset value | `0` (`0x0`) |
| CMSIS macros | `RCC_BDCR_LSERDY`, `RCC_BDCR_LSERDY_Msk`, `RCC_BDCR_LSERDY_Pos` |

## In C
```c
RCC->BDCR |= RCC_BDCR_LSERDY;    // set
RCC->BDCR &= ~RCC_BDCR_LSERDY;   // clear
if (RCC->BDCR & RCC_BDCR_LSERDY) { }  // test
```

## Driver functions that use it
[[LL_RCC_LSE_IsReady]]

## Related
- [[RCC_BDCR]]

## My notes


## Sources
- `STM32L412.svd` (STM32CubeIDE device database); RM0394 (STM32L41xxx/42xxx/43xxx/44xxx/45xxx/46xxx reference manual)
- CMSIS device header `stm32l412xx.h` (STMicroelectronics/cmsis_device_l4)
