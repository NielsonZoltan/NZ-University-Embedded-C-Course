---
tags: [reference, bitfield, stm32l412, lptim]
status: stub
gen: 3c0f0b2846bd
---
# LPTIM1_CNT.CNT

**Counter value**

| | |
|---|---|
| Register | [[LPTIM1_CNT]] |
| Bits | `[15:0]` (16 bits) |
| Access | read-only |
| Reset value | `0` (`0x0`) |
| CMSIS macros | `LPTIM_CNT_CNT`, `LPTIM_CNT_CNT_Msk`, `LPTIM_CNT_CNT_Pos` |

## In C
```c
uint32_t v = (LPTIM1->CNT & LPTIM_CNT_CNT_Msk) >> LPTIM_CNT_CNT_Pos;  // read
LPTIM1->CNT = (LPTIM1->CNT & ~LPTIM_CNT_CNT_Msk) | (new_value << LPTIM_CNT_CNT_Pos);  // write
```

## Driver functions that use it
[[LL_LPTIM_GetCounter]]

## Related
- [[LPTIM1_CNT]]

## My notes


## Sources
- `STM32L412.svd` (STM32CubeIDE device database); RM0394 (STM32L41xxx/42xxx/43xxx/44xxx/45xxx/46xxx reference manual)
- CMSIS device header `stm32l412xx.h` (STMicroelectronics/cmsis_device_l4)
