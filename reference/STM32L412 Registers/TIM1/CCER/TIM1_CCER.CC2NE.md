---
tags: [reference, bitfield, stm32l412, tim]
status: stub
gen: bd534da86e28
---
# TIM1_CCER.CC2NE

**Capture/Compare 2 complementary output enable**

| | |
|---|---|
| Register | [[TIM1_CCER]] |
| Bits | `[6]` (1 bit) |
| Access | read-write |
| Reset value | `0` (`0x0`) |
| CMSIS macros | `TIM_CCER_CC2NE`, `TIM_CCER_CC2NE_Msk`, `TIM_CCER_CC2NE_Pos` |

## In C
```c
TIM1->CCER |= TIM_CCER_CC2NE;    // set
TIM1->CCER &= ~TIM_CCER_CC2NE;   // clear
if (TIM1->CCER & TIM_CCER_CC2NE) { }  // test
```

## Related
- [[TIM1_CCER]]

## My notes


## Sources
- `STM32L412.svd` (STM32CubeIDE device database); RM0394 (STM32L41xxx/42xxx/43xxx/44xxx/45xxx/46xxx reference manual)
- CMSIS device header `stm32l412xx.h` (STMicroelectronics/cmsis_device_l4)
