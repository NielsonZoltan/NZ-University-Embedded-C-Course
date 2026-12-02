---
tags: [reference, bitfield, stm32l412, tim]
status: stub
gen: f64c6e2d6890
---
# TIM2_SMCR.ETPS

**External trigger prescaler**

| | |
|---|---|
| Register | [[TIM2_SMCR]] |
| Bits | `[13:12]` (2 bits) |
| Access | read-write |
| Reset value | `0` (`0x0`) |
| CMSIS macros | `TIM_SMCR_ETPS`, `TIM_SMCR_ETPS_Msk`, `TIM_SMCR_ETPS_Pos` |

## In C
```c
uint32_t v = (TIM2->SMCR & TIM_SMCR_ETPS_Msk) >> TIM_SMCR_ETPS_Pos;  // read
TIM2->SMCR = (TIM2->SMCR & ~TIM_SMCR_ETPS_Msk) | (new_value << TIM_SMCR_ETPS_Pos);  // write
```

## Related
- [[TIM2_SMCR]]

## My notes


## Sources
- `STM32L412.svd` (STM32CubeIDE device database); RM0394 (STM32L41xxx/42xxx/43xxx/44xxx/45xxx/46xxx reference manual)
- CMSIS device header `stm32l412xx.h` (STMicroelectronics/cmsis_device_l4)
