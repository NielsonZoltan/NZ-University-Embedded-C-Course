---
tags: [reference, bitfield, stm32l412, rcc]
status: stub
gen: 708b49c19bb4
---
# RCC_CRRCR.HSI48CAL

**HSI48 clock calibration**

| | |
|---|---|
| Register | [[RCC_CRRCR]] |
| Bits | `[15:7]` (9 bits) |
| Access | read-only |
| Reset value | `0` (`0x0`) |
| CMSIS macros | `RCC_CRRCR_HSI48CAL`, `RCC_CRRCR_HSI48CAL_Msk`, `RCC_CRRCR_HSI48CAL_Pos` |

## In C
```c
uint32_t v = (RCC->CRRCR & RCC_CRRCR_HSI48CAL_Msk) >> RCC_CRRCR_HSI48CAL_Pos;  // read
RCC->CRRCR = (RCC->CRRCR & ~RCC_CRRCR_HSI48CAL_Msk) | (new_value << RCC_CRRCR_HSI48CAL_Pos);  // write
```

## Driver functions that use it
[[LL_RCC_HSI48_GetCalibration]]

## Related
- [[RCC_CRRCR]]

## My notes


## Sources
- `STM32L412.svd` (STM32CubeIDE device database); RM0394 (STM32L41xxx/42xxx/43xxx/44xxx/45xxx/46xxx reference manual)
- CMSIS device header `stm32l412xx.h` (STMicroelectronics/cmsis_device_l4)
