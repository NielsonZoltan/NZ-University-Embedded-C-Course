---
tags: [reference, bitfield, stm32l412, rcc]
status: stub
gen: 5ef4c9dccc26
---
# RCC_ICSCR.HSITRIM

**HSI clock trimming**

| | |
|---|---|
| Register | [[RCC_ICSCR]] |
| Bits | `[28:24]` (5 bits) |
| Access | read-write |
| Reset value | `0` (`0x0`) |
| CMSIS macros | `RCC_ICSCR_HSITRIM`, `RCC_ICSCR_HSITRIM_Msk`, `RCC_ICSCR_HSITRIM_Pos` |

## In C
```c
uint32_t v = (RCC->ICSCR & RCC_ICSCR_HSITRIM_Msk) >> RCC_ICSCR_HSITRIM_Pos;  // read
RCC->ICSCR = (RCC->ICSCR & ~RCC_ICSCR_HSITRIM_Msk) | (new_value << RCC_ICSCR_HSITRIM_Pos);  // write
```

## Driver functions that use it
[[LL_RCC_HSI_GetCalibTrimming]], [[LL_RCC_HSI_SetCalibTrimming]]

## Related
- [[RCC_ICSCR]]

## My notes


## Sources
- `STM32L412.svd` (STM32CubeIDE device database); RM0394 (STM32L41xxx/42xxx/43xxx/44xxx/45xxx/46xxx reference manual)
- CMSIS device header `stm32l412xx.h` (STMicroelectronics/cmsis_device_l4)
