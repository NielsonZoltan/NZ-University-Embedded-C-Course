---
tags: [reference, bitfield, stm32l412, tim]
status: stub
gen: b1fe9e3bab23
---
# TIM6_CNT.UIFCPY

**UIF Copy**

| | |
|---|---|
| Register | [[TIM6_CNT]] |
| Bits | `[31]` (1 bit) |
| Access | read-write |
| Reset value | `0` (`0x0`) |
| CMSIS macros | `TIM_CNT_UIFCPY`, `TIM_CNT_UIFCPY_Msk`, `TIM_CNT_UIFCPY_Pos` |

## In C
```c
TIM6->CNT |= TIM_CNT_UIFCPY;    // set
TIM6->CNT &= ~TIM_CNT_UIFCPY;   // clear
if (TIM6->CNT & TIM_CNT_UIFCPY) { }  // test
```

## Related
- [[TIM6_CNT]]

## My notes


## Sources
- `STM32L412.svd` (STM32CubeIDE device database); RM0394 (STM32L41xxx/42xxx/43xxx/44xxx/45xxx/46xxx reference manual)
- CMSIS device header `stm32l412xx.h` (STMicroelectronics/cmsis_device_l4)
