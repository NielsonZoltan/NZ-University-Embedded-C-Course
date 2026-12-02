---
tags: [reference, bitfield, stm32l412, tim]
status: stub
gen: 7767938de632
---
# TIM16_EGR.CC1G

**Capture/compare 1 generation**

| | |
|---|---|
| Register | [[TIM16_EGR]] |
| Bits | `[1]` (1 bit) |
| Access | write-only |
| Reset value | `0` (`0x0`) |
| CMSIS macros | `TIM_EGR_CC1G`, `TIM_EGR_CC1G_Msk`, `TIM_EGR_CC1G_Pos` |

## In C
```c
TIM16->EGR |= TIM_EGR_CC1G;    // set
TIM16->EGR &= ~TIM_EGR_CC1G;   // clear
if (TIM16->EGR & TIM_EGR_CC1G) { }  // test
```

## Related
- [[TIM16_EGR]]

## My notes


## Sources
- `STM32L412.svd` (STM32CubeIDE device database); RM0394 (STM32L41xxx/42xxx/43xxx/44xxx/45xxx/46xxx reference manual)
- CMSIS device header `stm32l412xx.h` (STMicroelectronics/cmsis_device_l4)
