---
tags: [reference, bitfield, stm32l412, lptim]
status: stub
gen: 85e32d9cf82a
---
# LPTIM1_ARR.ARR

**Auto reload value**

| | |
|---|---|
| Register | [[LPTIM1_ARR]] |
| Bits | `[15:0]` (16 bits) |
| Access | read-write |
| Reset value | `1` (`0x1`) |
| CMSIS macros | `LPTIM_ARR_ARR`, `LPTIM_ARR_ARR_Msk`, `LPTIM_ARR_ARR_Pos` |

## In C
```c
uint32_t v = (LPTIM1->ARR & LPTIM_ARR_ARR_Msk) >> LPTIM_ARR_ARR_Pos;  // read
LPTIM1->ARR = (LPTIM1->ARR & ~LPTIM_ARR_ARR_Msk) | (new_value << LPTIM_ARR_ARR_Pos);  // write
```

## Driver functions that use it
[[LL_LPTIM_GetAutoReload]], [[LL_LPTIM_SetAutoReload]]

## Related
- [[LPTIM1_ARR]]

## My notes


## Sources
- `STM32L412.svd` (STM32CubeIDE device database); RM0394 (STM32L41xxx/42xxx/43xxx/44xxx/45xxx/46xxx reference manual)
- CMSIS device header `stm32l412xx.h` (STMicroelectronics/cmsis_device_l4)
