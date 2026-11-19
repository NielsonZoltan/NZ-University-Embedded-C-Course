---
tags: [reference, bitfield, stm32l412, tim]
status: stub
gen: f60acee163e7
---
# TIM2_SMCR.ETF

**External trigger filter**

| | |
|---|---|
| Register | [[TIM2_SMCR]] |
| Bits | `[11:8]` (4 bits) |
| Access | read-write |
| Reset value | `0` (`0x0`) |
| CMSIS macros | `TIM_SMCR_ETF`, `TIM_SMCR_ETF_Msk`, `TIM_SMCR_ETF_Pos` |

## In C
```c
uint32_t v = (TIM2->SMCR & TIM_SMCR_ETF_Msk) >> TIM_SMCR_ETF_Pos;  // read
TIM2->SMCR = (TIM2->SMCR & ~TIM_SMCR_ETF_Msk) | (new_value << TIM_SMCR_ETF_Pos);  // write
```

## Related
- [[TIM2_SMCR]]

## My notes


## Sources
- `STM32L412.svd` (STM32CubeIDE device database); RM0394 (STM32L41xxx/42xxx/43xxx/44xxx/45xxx/46xxx reference manual)
- CMSIS device header `stm32l412xx.h` (STMicroelectronics/cmsis_device_l4)
