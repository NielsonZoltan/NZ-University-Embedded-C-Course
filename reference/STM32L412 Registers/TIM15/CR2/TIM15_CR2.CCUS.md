---
tags: [reference, bitfield, stm32l412, tim]
status: stub
gen: f8aa2df18349
---
# TIM15_CR2.CCUS

**Capture/compare control update selection**

| | |
|---|---|
| Register | [[TIM15_CR2]] |
| Bits | `[2]` (1 bit) |
| Access | read-write |
| Reset value | `0` (`0x0`) |
| CMSIS macros | `TIM_CR2_CCUS`, `TIM_CR2_CCUS_Msk`, `TIM_CR2_CCUS_Pos` |

## In C
```c
TIM15->CR2 |= TIM_CR2_CCUS;    // set
TIM15->CR2 &= ~TIM_CR2_CCUS;   // clear
if (TIM15->CR2 & TIM_CR2_CCUS) { }  // test
```

## Related
- [[TIM15_CR2]]

## My notes


## Sources
- `STM32L412.svd` (STM32CubeIDE device database); RM0394 (STM32L41xxx/42xxx/43xxx/44xxx/45xxx/46xxx reference manual)
- CMSIS device header `stm32l412xx.h` (STMicroelectronics/cmsis_device_l4)
