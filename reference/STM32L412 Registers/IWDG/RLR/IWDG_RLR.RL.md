---
tags: [reference, bitfield, stm32l412, iwdg]
status: stub
gen: 69a092efd7f0
---
# IWDG_RLR.RL

**Watchdog counter reload value**

| | |
|---|---|
| Register | [[IWDG_RLR]] |
| Bits | `[11:0]` (12 bits) |
| Access | read-write |
| Reset value | `4095` (`0xFFF`) |
| CMSIS macros | `IWDG_RLR_RL`, `IWDG_RLR_RL_Msk`, `IWDG_RLR_RL_Pos` |

## In C
```c
uint32_t v = (IWDG->RLR & IWDG_RLR_RL_Msk) >> IWDG_RLR_RL_Pos;  // read
IWDG->RLR = (IWDG->RLR & ~IWDG_RLR_RL_Msk) | (new_value << IWDG_RLR_RL_Pos);  // write
```

## Driver functions that use it
[[LL_IWDG_GetReloadCounter]], [[LL_IWDG_SetReloadCounter]]

## Related
- [[IWDG_RLR]]

## My notes


## Sources
- `STM32L412.svd` (STM32CubeIDE device database); RM0394 (STM32L41xxx/42xxx/43xxx/44xxx/45xxx/46xxx reference manual)
- CMSIS device header `stm32l412xx.h` (STMicroelectronics/cmsis_device_l4)
