---
tags: [reference, bitfield, stm32l412, rcc]
status: stub
gen: 8fbb98d8ae1b
---
# RCC_ICSCR.MSICAL

**MSI clock calibration**

| | |
|---|---|
| Register | [[RCC_ICSCR]] |
| Bits | `[7:0]` (8 bits) |
| Access | read-only |
| Reset value | `0` (`0x0`) |
| CMSIS macros | `RCC_ICSCR_MSICAL`, `RCC_ICSCR_MSICAL_Msk`, `RCC_ICSCR_MSICAL_Pos` |

## In C
```c
uint32_t v = (RCC->ICSCR & RCC_ICSCR_MSICAL_Msk) >> RCC_ICSCR_MSICAL_Pos;  // read
RCC->ICSCR = (RCC->ICSCR & ~RCC_ICSCR_MSICAL_Msk) | (new_value << RCC_ICSCR_MSICAL_Pos);  // write
```

## Driver functions that use it
[[LL_RCC_MSI_GetCalibration]]

## Related
- [[RCC_ICSCR]]

## My notes


## Sources
- `STM32L412.svd` (STM32CubeIDE device database); RM0394 (STM32L41xxx/42xxx/43xxx/44xxx/45xxx/46xxx reference manual)
- CMSIS device header `stm32l412xx.h` (STMicroelectronics/cmsis_device_l4)
