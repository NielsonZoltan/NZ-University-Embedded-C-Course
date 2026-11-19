---
tags: [reference, bitfield, stm32l412, tim]
status: stub
gen: 1a68725189f1
---
# TIM15_EGR.COMG

**Capture/Compare control update generation**

| | |
|---|---|
| Register | [[TIM15_EGR]] |
| Bits | `[5]` (1 bit) |
| Access | write-only |
| Reset value | `0` (`0x0`) |
| CMSIS macros | `TIM_EGR_COMG`, `TIM_EGR_COMG_Msk`, `TIM_EGR_COMG_Pos` |

## In C
```c
TIM15->EGR |= TIM_EGR_COMG;    // set
TIM15->EGR &= ~TIM_EGR_COMG;   // clear
if (TIM15->EGR & TIM_EGR_COMG) { }  // test
```

## Related
- [[TIM15_EGR]]

## My notes


## Sources
- `STM32L412.svd` (STM32CubeIDE device database); RM0394 (STM32L41xxx/42xxx/43xxx/44xxx/45xxx/46xxx reference manual)
- CMSIS device header `stm32l412xx.h` (STMicroelectronics/cmsis_device_l4)
