---
tags: [reference, bitfield, stm32l412, iwdg]
status: stub
gen: 24731a77767a
---
# IWDG_KR.KEY

**Key value (write only, read 0x0000)**

| | |
|---|---|
| Register | [[IWDG_KR]] |
| Bits | `[15:0]` (16 bits) |
| Access | write-only |
| Reset value | `0` (`0x0`) |
| CMSIS macros | `IWDG_KR_KEY`, `IWDG_KR_KEY_Msk`, `IWDG_KR_KEY_Pos` |

## In C
```c
uint32_t v = (IWDG->KR & IWDG_KR_KEY_Msk) >> IWDG_KR_KEY_Pos;  // read
IWDG->KR = (IWDG->KR & ~IWDG_KR_KEY_Msk) | (new_value << IWDG_KR_KEY_Pos);  // write
```

## Driver functions that use it
[[LL_IWDG_DisableWriteAccess]], [[LL_IWDG_Enable]], [[LL_IWDG_EnableWriteAccess]], [[LL_IWDG_ReloadCounter]]

## Related
- [[IWDG_KR]]

## My notes


## Sources
- `STM32L412.svd` (STM32CubeIDE device database); RM0394 (STM32L41xxx/42xxx/43xxx/44xxx/45xxx/46xxx reference manual)
- CMSIS device header `stm32l412xx.h` (STMicroelectronics/cmsis_device_l4)
