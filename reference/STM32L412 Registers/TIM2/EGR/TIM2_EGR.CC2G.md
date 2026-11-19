---
tags: [reference, bitfield, stm32l412, tim]
status: stub
gen: 6ad0ba05c34c
---
# TIM2_EGR.CC2G

**Capture/compare 2 generation**

| | |
|---|---|
| Register | [[TIM2_EGR]] |
| Bits | `[2]` (1 bit) |
| Access | write-only |
| Reset value | `0` (`0x0`) |
| CMSIS macros | `TIM_EGR_CC2G`, `TIM_EGR_CC2G_Msk`, `TIM_EGR_CC2G_Pos` |

## In C
```c
TIM2->EGR |= TIM_EGR_CC2G;    // set
TIM2->EGR &= ~TIM_EGR_CC2G;   // clear
if (TIM2->EGR & TIM_EGR_CC2G) { }  // test
```

## Related
- [[TIM2_EGR]]

## My notes


## Sources
- `STM32L412.svd` (STM32CubeIDE device database); RM0394 (STM32L41xxx/42xxx/43xxx/44xxx/45xxx/46xxx reference manual)
- CMSIS device header `stm32l412xx.h` (STMicroelectronics/cmsis_device_l4)
