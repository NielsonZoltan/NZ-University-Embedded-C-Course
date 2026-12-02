---
tags: [reference, bitfield, stm32l412, tim]
status: stub
gen: e2a7ca439c68
---
# TIM1_PSC.PSC

**Prescaler value**

| | |
|---|---|
| Register | [[TIM1_PSC]] |
| Bits | `[15:0]` (16 bits) |
| Access | read-write |
| Reset value | `0` (`0x0`) |
| CMSIS macros | `TIM_PSC_PSC`, `TIM_PSC_PSC_Msk`, `TIM_PSC_PSC_Pos` |

## In C
```c
uint32_t v = (TIM1->PSC & TIM_PSC_PSC_Msk) >> TIM_PSC_PSC_Pos;  // read
TIM1->PSC = (TIM1->PSC & ~TIM_PSC_PSC_Msk) | (new_value << TIM_PSC_PSC_Pos);  // write
```

## Driver functions that use it
[[LL_TIM_GetPrescaler]], [[LL_TIM_SetPrescaler]]

## Related
- [[TIM1_PSC]]

## My notes


## Sources
- `STM32L412.svd` (STM32CubeIDE device database); RM0394 (STM32L41xxx/42xxx/43xxx/44xxx/45xxx/46xxx reference manual)
- CMSIS device header `stm32l412xx.h` (STMicroelectronics/cmsis_device_l4)
