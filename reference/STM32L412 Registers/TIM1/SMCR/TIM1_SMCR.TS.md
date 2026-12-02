---
tags: [reference, bitfield, stm32l412, tim]
status: stub
gen: 2c76668eb00f
---
# TIM1_SMCR.TS

**Trigger selection**

| | |
|---|---|
| Register | [[TIM1_SMCR]] |
| Bits | `[6:4]` (3 bits) |
| Access | read-write |
| Reset value | `0` (`0x0`) |
| CMSIS macros | `TIM_SMCR_TS`, `TIM_SMCR_TS_Msk`, `TIM_SMCR_TS_Pos` |

## In C
```c
uint32_t v = (TIM1->SMCR & TIM_SMCR_TS_Msk) >> TIM_SMCR_TS_Pos;  // read
TIM1->SMCR = (TIM1->SMCR & ~TIM_SMCR_TS_Msk) | (new_value << TIM_SMCR_TS_Pos);  // write
```

## Driver functions that use it
[[LL_TIM_SetTriggerInput]]

## Related
- [[TIM1_SMCR]]

## My notes


## Sources
- `STM32L412.svd` (STM32CubeIDE device database); RM0394 (STM32L41xxx/42xxx/43xxx/44xxx/45xxx/46xxx reference manual)
- CMSIS device header `stm32l412xx.h` (STMicroelectronics/cmsis_device_l4)
