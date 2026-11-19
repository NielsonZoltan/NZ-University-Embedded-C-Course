---
tags: [reference, bitfield, stm32l412, tim]
status: stub
gen: 228904c1f895
---
# TIM2_CCER.CC3E

**Capture/Compare 3 output enable**

| | |
|---|---|
| Register | [[TIM2_CCER]] |
| Bits | `[8]` (1 bit) |
| Access | read-write |
| Reset value | `0` (`0x0`) |
| CMSIS macros | `TIM_CCER_CC3E`, `TIM_CCER_CC3E_Msk`, `TIM_CCER_CC3E_Pos` |

## In C
```c
TIM2->CCER |= TIM_CCER_CC3E;    // set
TIM2->CCER &= ~TIM_CCER_CC3E;   // clear
if (TIM2->CCER & TIM_CCER_CC3E) { }  // test
```

## Related
- [[TIM2_CCER]]

## My notes


## Sources
- `STM32L412.svd` (STM32CubeIDE device database); RM0394 (STM32L41xxx/42xxx/43xxx/44xxx/45xxx/46xxx reference manual)
- CMSIS device header `stm32l412xx.h` (STMicroelectronics/cmsis_device_l4)
