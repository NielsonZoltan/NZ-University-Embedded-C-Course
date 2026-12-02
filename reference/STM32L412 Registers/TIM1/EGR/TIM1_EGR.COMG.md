---
tags: [reference, bitfield, stm32l412, tim]
status: stub
gen: d1926d9475aa
---
# TIM1_EGR.COMG

**Capture/Compare control update generation**

| | |
|---|---|
| Register | [[TIM1_EGR]] |
| Bits | `[5]` (1 bit) |
| Access | write-only |
| Reset value | `0` (`0x0`) |
| CMSIS macros | `TIM_EGR_COMG`, `TIM_EGR_COMG_Msk`, `TIM_EGR_COMG_Pos` |

## In C
```c
TIM1->EGR |= TIM_EGR_COMG;    // set
TIM1->EGR &= ~TIM_EGR_COMG;   // clear
if (TIM1->EGR & TIM_EGR_COMG) { }  // test
```

## Driver functions that use it
[[LL_TIM_GenerateEvent_COM]]

## Related
- [[TIM1_EGR]]

## My notes


## Sources
- `STM32L412.svd` (STM32CubeIDE device database); RM0394 (STM32L41xxx/42xxx/43xxx/44xxx/45xxx/46xxx reference manual)
- CMSIS device header `stm32l412xx.h` (STMicroelectronics/cmsis_device_l4)
