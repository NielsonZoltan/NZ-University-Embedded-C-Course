---
tags: [reference, bitfield, stm32l412, tim]
status: stub
gen: 42919afa45ef
---
# TIM15_CR2.OIS2

**Output idle state 2 (OC2 output)**

| | |
|---|---|
| Register | [[TIM15_CR2]] |
| Bits | `[10]` (1 bit) |
| Access | read-write |
| Reset value | `0` (`0x0`) |
| CMSIS macros | `TIM_CR2_OIS2`, `TIM_CR2_OIS2_Msk`, `TIM_CR2_OIS2_Pos` |

## In C
```c
TIM15->CR2 |= TIM_CR2_OIS2;    // set
TIM15->CR2 &= ~TIM_CR2_OIS2;   // clear
if (TIM15->CR2 & TIM_CR2_OIS2) { }  // test
```

## Related
- [[TIM15_CR2]]

## My notes


## Sources
- `STM32L412.svd` (STM32CubeIDE device database); RM0394 (STM32L41xxx/42xxx/43xxx/44xxx/45xxx/46xxx reference manual)
- CMSIS device header `stm32l412xx.h` (STMicroelectronics/cmsis_device_l4)
