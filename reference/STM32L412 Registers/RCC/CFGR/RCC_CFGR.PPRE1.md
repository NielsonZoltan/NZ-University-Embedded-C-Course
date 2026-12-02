---
tags: [reference, bitfield, stm32l412, rcc]
status: stub
gen: 467e511f9c3c
---
# RCC_CFGR.PPRE1

**PB low-speed prescaler (APB1)**

| | |
|---|---|
| Register | [[RCC_CFGR]] |
| Bits | `[10:8]` (3 bits) |
| Access | read-write |
| Reset value | `0` (`0x0`) |
| CMSIS macros | `RCC_CFGR_PPRE1`, `RCC_CFGR_PPRE1_Msk`, `RCC_CFGR_PPRE1_Pos` |

## In C
```c
uint32_t v = (RCC->CFGR & RCC_CFGR_PPRE1_Msk) >> RCC_CFGR_PPRE1_Pos;  // read
RCC->CFGR = (RCC->CFGR & ~RCC_CFGR_PPRE1_Msk) | (new_value << RCC_CFGR_PPRE1_Pos);  // write
```

## Driver functions that use it
[[LL_RCC_GetAPB1Prescaler]], [[LL_RCC_SetAPB1Prescaler]]

## Related
- [[RCC_CFGR]]

## My notes


## Sources
- `STM32L412.svd` (STM32CubeIDE device database); RM0394 (STM32L41xxx/42xxx/43xxx/44xxx/45xxx/46xxx reference manual)
- CMSIS device header `stm32l412xx.h` (STMicroelectronics/cmsis_device_l4)
