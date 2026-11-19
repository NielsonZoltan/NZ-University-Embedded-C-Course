---
tags: [reference, bitfield, stm32l412, tim]
status: stub
gen: 3f19a1979bd4
---
# TIM1_EGR.TG

**Trigger generation**

| | |
|---|---|
| Register | [[TIM1_EGR]] |
| Bits | `[6]` (1 bit) |
| Access | write-only |
| Reset value | `0` (`0x0`) |
| CMSIS macros | `TIM_EGR_TG`, `TIM_EGR_TG_Msk`, `TIM_EGR_TG_Pos` |

## In C
```c
TIM1->EGR |= TIM_EGR_TG;    // set
TIM1->EGR &= ~TIM_EGR_TG;   // clear
if (TIM1->EGR & TIM_EGR_TG) { }  // test
```

## Driver functions that use it
[[LL_TIM_GenerateEvent_TRIG]]

## Related
- [[TIM1_EGR]]

## My notes


## Sources
- `STM32L412.svd` (STM32CubeIDE device database); RM0394 (STM32L41xxx/42xxx/43xxx/44xxx/45xxx/46xxx reference manual)
- CMSIS device header `stm32l412xx.h` (STMicroelectronics/cmsis_device_l4)
