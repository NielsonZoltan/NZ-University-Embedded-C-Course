---
tags: [reference, bitfield, stm32l412, rcc]
status: stub
gen: 10edf53b7c4b
---
# RCC_CRRCR.HSI48ON

**HSI48 clock enable**

| | |
|---|---|
| Register | [[RCC_CRRCR]] |
| Bits | `[0]` (1 bit) |
| Access | read-write |
| Reset value | `0` (`0x0`) |
| CMSIS macros | `RCC_CRRCR_HSI48ON`, `RCC_CRRCR_HSI48ON_Msk`, `RCC_CRRCR_HSI48ON_Pos` |

## In C
```c
RCC->CRRCR |= RCC_CRRCR_HSI48ON;    // set
RCC->CRRCR &= ~RCC_CRRCR_HSI48ON;   // clear
if (RCC->CRRCR & RCC_CRRCR_HSI48ON) { }  // test
```

## Driver functions that use it
[[LL_RCC_HSI48_Disable]], [[LL_RCC_HSI48_Enable]]

## Related
- [[RCC_CRRCR]]

## My notes


## Sources
- `STM32L412.svd` (STM32CubeIDE device database); RM0394 (STM32L41xxx/42xxx/43xxx/44xxx/45xxx/46xxx reference manual)
- CMSIS device header `stm32l412xx.h` (STMicroelectronics/cmsis_device_l4)
