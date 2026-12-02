---
tags: [reference, bitfield, stm32l412, tim]
status: stub
gen: 5ff94eb37643
---
# TIM1_CCER.CC6E

**Capture/Compare 6 output enable**

| | |
|---|---|
| Register | [[TIM1_CCER]] |
| Bits | `[20]` (1 bit) |
| Access | read-write |
| Reset value | `0` (`0x0`) |
| CMSIS macros | `TIM_CCER_CC6E`, `TIM_CCER_CC6E_Msk`, `TIM_CCER_CC6E_Pos` |

## In C
```c
TIM1->CCER |= TIM_CCER_CC6E;    // set
TIM1->CCER &= ~TIM_CCER_CC6E;   // clear
if (TIM1->CCER & TIM_CCER_CC6E) { }  // test
```

## Driver functions that use it
[[LL_TIM_CC_DisableChannel]], [[LL_TIM_CC_EnableChannel]], [[LL_TIM_CC_IsEnabledChannel]]

## Related
- [[TIM1_CCER]]

## My notes


## Sources
- `STM32L412.svd` (STM32CubeIDE device database); RM0394 (STM32L41xxx/42xxx/43xxx/44xxx/45xxx/46xxx reference manual)
- CMSIS device header `stm32l412xx.h` (STMicroelectronics/cmsis_device_l4)
