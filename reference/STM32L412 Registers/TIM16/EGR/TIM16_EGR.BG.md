---
tags: [reference, bitfield, stm32l412, tim]
status: stub
gen: d872f3fd04e0
---
# TIM16_EGR.BG

**Break generation**

| | |
|---|---|
| Register | [[TIM16_EGR]] |
| Bits | `[7]` (1 bit) |
| Access | write-only |
| Reset value | `0` (`0x0`) |
| CMSIS macros | `TIM_EGR_BG`, `TIM_EGR_BG_Msk`, `TIM_EGR_BG_Pos` |

## In C
```c
TIM16->EGR |= TIM_EGR_BG;    // set
TIM16->EGR &= ~TIM_EGR_BG;   // clear
if (TIM16->EGR & TIM_EGR_BG) { }  // test
```

## Related
- [[TIM16_EGR]]

## My notes


## Sources
- `STM32L412.svd` (STM32CubeIDE device database); RM0394 (STM32L41xxx/42xxx/43xxx/44xxx/45xxx/46xxx reference manual)
- CMSIS device header `stm32l412xx.h` (STMicroelectronics/cmsis_device_l4)
