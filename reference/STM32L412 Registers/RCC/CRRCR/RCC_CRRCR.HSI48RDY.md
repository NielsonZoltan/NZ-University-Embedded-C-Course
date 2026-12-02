---
tags: [reference, bitfield, stm32l412, rcc]
status: stub
gen: d5894799e20a
---
# RCC_CRRCR.HSI48RDY

**HSI48 clock ready flag**

| | |
|---|---|
| Register | [[RCC_CRRCR]] |
| Bits | `[1]` (1 bit) |
| Access | read-only |
| Reset value | `0` (`0x0`) |
| CMSIS macros | `RCC_CRRCR_HSI48RDY`, `RCC_CRRCR_HSI48RDY_Msk`, `RCC_CRRCR_HSI48RDY_Pos` |

## In C
```c
RCC->CRRCR |= RCC_CRRCR_HSI48RDY;    // set
RCC->CRRCR &= ~RCC_CRRCR_HSI48RDY;   // clear
if (RCC->CRRCR & RCC_CRRCR_HSI48RDY) { }  // test
```

## Driver functions that use it
[[LL_RCC_HSI48_IsReady]]

## Related
- [[RCC_CRRCR]]

## My notes


## Sources
- `STM32L412.svd` (STM32CubeIDE device database); RM0394 (STM32L41xxx/42xxx/43xxx/44xxx/45xxx/46xxx reference manual)
- CMSIS device header `stm32l412xx.h` (STMicroelectronics/cmsis_device_l4)
