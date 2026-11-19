---
tags: [reference, bitfield, stm32l412, tim]
status: stub
gen: 5c57f241bdc1
---
# TIM16_CCER.CC1NP

**Capture/Compare 1 output Polarity**

| | |
|---|---|
| Register | [[TIM16_CCER]] |
| Bits | `[3]` (1 bit) |
| Access | read-write |
| Reset value | `0` (`0x0`) |
| CMSIS macros | `TIM_CCER_CC1NP`, `TIM_CCER_CC1NP_Msk`, `TIM_CCER_CC1NP_Pos` |

## In C
```c
TIM16->CCER |= TIM_CCER_CC1NP;    // set
TIM16->CCER &= ~TIM_CCER_CC1NP;   // clear
if (TIM16->CCER & TIM_CCER_CC1NP) { }  // test
```

## Related
- [[TIM16_CCER]]

## My notes


## Sources
- `STM32L412.svd` (STM32CubeIDE device database); RM0394 (STM32L41xxx/42xxx/43xxx/44xxx/45xxx/46xxx reference manual)
- CMSIS device header `stm32l412xx.h` (STMicroelectronics/cmsis_device_l4)
