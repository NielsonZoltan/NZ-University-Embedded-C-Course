---
tags: [reference, bitfield, stm32l412, tim]
status: stub
gen: 2e29c5593e7c
---
# TIM15_CR2.CCDS

**Capture/compare DMA selection**

| | |
|---|---|
| Register | [[TIM15_CR2]] |
| Bits | `[3]` (1 bit) |
| Access | read-write |
| Reset value | `0` (`0x0`) |
| CMSIS macros | `TIM_CR2_CCDS`, `TIM_CR2_CCDS_Msk`, `TIM_CR2_CCDS_Pos` |

## In C
```c
TIM15->CR2 |= TIM_CR2_CCDS;    // set
TIM15->CR2 &= ~TIM_CR2_CCDS;   // clear
if (TIM15->CR2 & TIM_CR2_CCDS) { }  // test
```

## Related
- [[TIM15_CR2]]

## My notes


## Sources
- `STM32L412.svd` (STM32CubeIDE device database); RM0394 (STM32L41xxx/42xxx/43xxx/44xxx/45xxx/46xxx reference manual)
- CMSIS device header `stm32l412xx.h` (STMicroelectronics/cmsis_device_l4)
