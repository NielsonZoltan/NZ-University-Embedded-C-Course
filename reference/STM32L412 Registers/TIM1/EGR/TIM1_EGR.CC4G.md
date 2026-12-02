---
tags: [reference, bitfield, stm32l412, tim]
status: stub
gen: b13bffbde7fa
---
# TIM1_EGR.CC4G

**Capture/compare 4 generation**

| | |
|---|---|
| Register | [[TIM1_EGR]] |
| Bits | `[4]` (1 bit) |
| Access | write-only |
| Reset value | `0` (`0x0`) |
| CMSIS macros | `TIM_EGR_CC4G`, `TIM_EGR_CC4G_Msk`, `TIM_EGR_CC4G_Pos` |

## In C
```c
TIM1->EGR |= TIM_EGR_CC4G;    // set
TIM1->EGR &= ~TIM_EGR_CC4G;   // clear
if (TIM1->EGR & TIM_EGR_CC4G) { }  // test
```

## Driver functions that use it
[[LL_TIM_GenerateEvent_CC4]]

## Related
- [[TIM1_EGR]]

## My notes


## Sources
- `STM32L412.svd` (STM32CubeIDE device database); RM0394 (STM32L41xxx/42xxx/43xxx/44xxx/45xxx/46xxx reference manual)
- CMSIS device header `stm32l412xx.h` (STMicroelectronics/cmsis_device_l4)
