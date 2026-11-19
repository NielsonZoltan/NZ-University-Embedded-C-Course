---
tags: [reference, bitfield, stm32l412, wwdg]
status: stub
gen: 9c8bcbc19e6b
---
# WWDG_CR.T

**7-bit counter (MSB to LSB)**

| | |
|---|---|
| Register | [[WWDG_CR]] |
| Bits | `[6:0]` (7 bits) |
| Access | read-write |
| Reset value | `127` (`0x7F`) |
| CMSIS macros | `WWDG_CR_T`, `WWDG_CR_T_Msk`, `WWDG_CR_T_Pos` |

## In C
```c
uint32_t v = (WWDG->CR & WWDG_CR_T_Msk) >> WWDG_CR_T_Pos;  // read
WWDG->CR = (WWDG->CR & ~WWDG_CR_T_Msk) | (new_value << WWDG_CR_T_Pos);  // write
```

## Driver functions that use it
[[LL_WWDG_GetCounter]], [[LL_WWDG_SetCounter]]

## Related
- [[WWDG_CR]]

## My notes


## Sources
- `STM32L412.svd` (STM32CubeIDE device database); RM0394 (STM32L41xxx/42xxx/43xxx/44xxx/45xxx/46xxx reference manual)
- CMSIS device header `stm32l412xx.h` (STMicroelectronics/cmsis_device_l4)
