---
tags: [reference, bitfield, stm32l412, tim]
status: stub
gen: 31f580b2ca53
---
# TIM1_CR2.CCPC

**Capture/compare preloaded control**

| | |
|---|---|
| Register | [[TIM1_CR2]] |
| Bits | `[0]` (1 bit) |
| Access | read-write |
| Reset value | `0` (`0x0`) |
| CMSIS macros | `TIM_CR2_CCPC`, `TIM_CR2_CCPC_Msk`, `TIM_CR2_CCPC_Pos` |

## In C
```c
TIM1->CR2 |= TIM_CR2_CCPC;    // set
TIM1->CR2 &= ~TIM_CR2_CCPC;   // clear
if (TIM1->CR2 & TIM_CR2_CCPC) { }  // test
```

## Driver functions that use it
[[LL_TIM_CC_DisablePreload]], [[LL_TIM_CC_EnablePreload]], [[LL_TIM_CC_IsEnabledPreload]]

## Related
- [[TIM1_CR2]]

## My notes


## Sources
- `STM32L412.svd` (STM32CubeIDE device database); RM0394 (STM32L41xxx/42xxx/43xxx/44xxx/45xxx/46xxx reference manual)
- CMSIS device header `stm32l412xx.h` (STMicroelectronics/cmsis_device_l4)
