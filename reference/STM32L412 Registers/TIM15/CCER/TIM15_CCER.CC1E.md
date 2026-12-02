---
tags: [reference, bitfield, stm32l412, tim]
status: stub
gen: 7c0025574ed5
---
# TIM15_CCER.CC1E

**Capture/Compare 1 output enable**

| | |
|---|---|
| Register | [[TIM15_CCER]] |
| Bits | `[0]` (1 bit) |
| Access | read-write |
| Reset value | `0` (`0x0`) |
| CMSIS macros | `TIM_CCER_CC1E`, `TIM_CCER_CC1E_Msk`, `TIM_CCER_CC1E_Pos` |

## In C
```c
TIM15->CCER |= TIM_CCER_CC1E;    // set
TIM15->CCER &= ~TIM_CCER_CC1E;   // clear
if (TIM15->CCER & TIM_CCER_CC1E) { }  // test
```

## Related
- [[TIM15_CCER]]

## My notes


## Sources
- `STM32L412.svd` (STM32CubeIDE device database); RM0394 (STM32L41xxx/42xxx/43xxx/44xxx/45xxx/46xxx reference manual)
- CMSIS device header `stm32l412xx.h` (STMicroelectronics/cmsis_device_l4)
