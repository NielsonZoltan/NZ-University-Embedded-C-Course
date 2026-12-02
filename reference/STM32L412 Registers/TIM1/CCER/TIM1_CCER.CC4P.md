---
tags: [reference, bitfield, stm32l412, tim]
status: stub
gen: be951a0c77ef
---
# TIM1_CCER.CC4P

**Capture/Compare 3 output Polarity**

| | |
|---|---|
| Register | [[TIM1_CCER]] |
| Bits | `[13]` (1 bit) |
| Access | read-write |
| Reset value | `0` (`0x0`) |
| CMSIS macros | `TIM_CCER_CC4P`, `TIM_CCER_CC4P_Msk`, `TIM_CCER_CC4P_Pos` |

## In C
```c
TIM1->CCER |= TIM_CCER_CC4P;    // set
TIM1->CCER &= ~TIM_CCER_CC4P;   // clear
if (TIM1->CCER & TIM_CCER_CC4P) { }  // test
```

## Related
- [[TIM1_CCER]]

## My notes


## Sources
- `STM32L412.svd` (STM32CubeIDE device database); RM0394 (STM32L41xxx/42xxx/43xxx/44xxx/45xxx/46xxx reference manual)
- CMSIS device header `stm32l412xx.h` (STMicroelectronics/cmsis_device_l4)
