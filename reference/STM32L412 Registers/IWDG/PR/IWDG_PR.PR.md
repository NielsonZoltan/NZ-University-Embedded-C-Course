---
tags: [reference, bitfield, stm32l412, iwdg]
status: stub
gen: b70f6991cf7a
---
# IWDG_PR.PR

**Prescaler divider**

| | |
|---|---|
| Register | [[IWDG_PR]] |
| Bits | `[2:0]` (3 bits) |
| Access | read-write |
| Reset value | `0` (`0x0`) |
| CMSIS macros | `IWDG_PR_PR`, `IWDG_PR_PR_Msk`, `IWDG_PR_PR_Pos` |

## In C
```c
uint32_t v = (IWDG->PR & IWDG_PR_PR_Msk) >> IWDG_PR_PR_Pos;  // read
IWDG->PR = (IWDG->PR & ~IWDG_PR_PR_Msk) | (new_value << IWDG_PR_PR_Pos);  // write
```

## Driver functions that use it
[[LL_IWDG_GetPrescaler]], [[LL_IWDG_SetPrescaler]]

## Related
- [[IWDG_PR]]

## My notes


## Sources
- `STM32L412.svd` (STM32CubeIDE device database); RM0394 (STM32L41xxx/42xxx/43xxx/44xxx/45xxx/46xxx reference manual)
- CMSIS device header `stm32l412xx.h` (STMicroelectronics/cmsis_device_l4)
