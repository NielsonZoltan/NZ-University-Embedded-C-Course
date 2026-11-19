---
tags: [reference, bitfield, stm32l412, lptim]
status: stub
gen: a6b384630cc3
---
# LPTIM1_CMP.CMP

**Compare value**

| | |
|---|---|
| Register | [[LPTIM1_CMP]] |
| Bits | `[15:0]` (16 bits) |
| Access | read-write |
| Reset value | `0` (`0x0`) |
| CMSIS macros | `LPTIM_CMP_CMP`, `LPTIM_CMP_CMP_Msk`, `LPTIM_CMP_CMP_Pos` |

## In C
```c
uint32_t v = (LPTIM1->CMP & LPTIM_CMP_CMP_Msk) >> LPTIM_CMP_CMP_Pos;  // read
LPTIM1->CMP = (LPTIM1->CMP & ~LPTIM_CMP_CMP_Msk) | (new_value << LPTIM_CMP_CMP_Pos);  // write
```

## Driver functions that use it
[[LL_LPTIM_GetCompare]], [[LL_LPTIM_SetCompare]]

## Related
- [[LPTIM1_CMP]]

## My notes


## Sources
- `STM32L412.svd` (STM32CubeIDE device database); RM0394 (STM32L41xxx/42xxx/43xxx/44xxx/45xxx/46xxx reference manual)
- CMSIS device header `stm32l412xx.h` (STMicroelectronics/cmsis_device_l4)
