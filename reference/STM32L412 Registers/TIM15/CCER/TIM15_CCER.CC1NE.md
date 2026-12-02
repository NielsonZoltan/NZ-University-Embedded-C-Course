---
tags: [reference, bitfield, stm32l412, tim]
status: stub
gen: efa3d2ac1375
---
# TIM15_CCER.CC1NE

**Capture/Compare 1 complementary output enable**

| | |
|---|---|
| Register | [[TIM15_CCER]] |
| Bits | `[2]` (1 bit) |
| Access | read-write |
| Reset value | `0` (`0x0`) |
| CMSIS macros | `TIM_CCER_CC1NE`, `TIM_CCER_CC1NE_Msk`, `TIM_CCER_CC1NE_Pos` |

## In C
```c
TIM15->CCER |= TIM_CCER_CC1NE;    // set
TIM15->CCER &= ~TIM_CCER_CC1NE;   // clear
if (TIM15->CCER & TIM_CCER_CC1NE) { }  // test
```

## Related
- [[TIM15_CCER]]

## My notes


## Sources
- `STM32L412.svd` (STM32CubeIDE device database); RM0394 (STM32L41xxx/42xxx/43xxx/44xxx/45xxx/46xxx reference manual)
- CMSIS device header `stm32l412xx.h` (STMicroelectronics/cmsis_device_l4)
