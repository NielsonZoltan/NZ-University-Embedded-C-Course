---
tags: [reference, bitfield, stm32l412, lptim]
status: stub
gen: ef0eb4952209
---
# LPTIM1_RCR.REP

**Repetition register value**

| | |
|---|---|
| Register | [[LPTIM1_RCR]] |
| Bits | `[7:0]` (8 bits) |
| Access | read-write |
| Reset value | `0` (`0x0`) |
| CMSIS macros | `LPTIM_RCR_REP`, `LPTIM_RCR_REP_Msk`, `LPTIM_RCR_REP_Pos` |

## In C
```c
uint32_t v = (LPTIM1->RCR & LPTIM_RCR_REP_Msk) >> LPTIM_RCR_REP_Pos;  // read
LPTIM1->RCR = (LPTIM1->RCR & ~LPTIM_RCR_REP_Msk) | (new_value << LPTIM_RCR_REP_Pos);  // write
```

## Driver functions that use it
[[LL_LPTIM_GetRepetition]], [[LL_LPTIM_SetRepetition]]

## Related
- [[LPTIM1_RCR]]

## My notes


## Sources
- `STM32L412.svd` (STM32CubeIDE device database); RM0394 (STM32L41xxx/42xxx/43xxx/44xxx/45xxx/46xxx reference manual)
- CMSIS device header `stm32l412xx.h` (STMicroelectronics/cmsis_device_l4)
