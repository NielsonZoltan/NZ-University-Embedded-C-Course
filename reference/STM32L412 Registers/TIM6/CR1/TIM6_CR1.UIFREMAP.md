---
tags: [reference, bitfield, stm32l412, tim]
status: stub
gen: 469be2bb7516
---
# TIM6_CR1.UIFREMAP

**UIF status bit remapping**

| | |
|---|---|
| Register | [[TIM6_CR1]] |
| Bits | `[11]` (1 bit) |
| Access | read-write |
| Reset value | `0` (`0x0`) |
| CMSIS macros | `TIM_CR1_UIFREMAP`, `TIM_CR1_UIFREMAP_Msk`, `TIM_CR1_UIFREMAP_Pos` |

## In C
```c
TIM6->CR1 |= TIM_CR1_UIFREMAP;    // set
TIM6->CR1 &= ~TIM_CR1_UIFREMAP;   // clear
if (TIM6->CR1 & TIM_CR1_UIFREMAP) { }  // test
```

## Related
- [[TIM6_CR1]]

## My notes


## Sources
- `STM32L412.svd` (STM32CubeIDE device database); RM0394 (STM32L41xxx/42xxx/43xxx/44xxx/45xxx/46xxx reference manual)
- CMSIS device header `stm32l412xx.h` (STMicroelectronics/cmsis_device_l4)
