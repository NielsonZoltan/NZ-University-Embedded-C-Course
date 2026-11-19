---
tags: [reference, bitfield, stm32l412, tim]
status: stub
gen: 8b8d68bf9ae0
---
# TIM15_CCER.CC2NP

**Capture/Compare 2 complementary output polarity**

| | |
|---|---|
| Register | [[TIM15_CCER]] |
| Bits | `[7]` (1 bit) |
| Access | read-write |
| Reset value | `0` (`0x0`) |
| CMSIS macros | `TIM_CCER_CC2NP`, `TIM_CCER_CC2NP_Msk`, `TIM_CCER_CC2NP_Pos` |

## In C
```c
TIM15->CCER |= TIM_CCER_CC2NP;    // set
TIM15->CCER &= ~TIM_CCER_CC2NP;   // clear
if (TIM15->CCER & TIM_CCER_CC2NP) { }  // test
```

## Related
- [[TIM15_CCER]]

## My notes


## Sources
- `STM32L412.svd` (STM32CubeIDE device database); RM0394 (STM32L41xxx/42xxx/43xxx/44xxx/45xxx/46xxx reference manual)
- CMSIS device header `stm32l412xx.h` (STMicroelectronics/cmsis_device_l4)
