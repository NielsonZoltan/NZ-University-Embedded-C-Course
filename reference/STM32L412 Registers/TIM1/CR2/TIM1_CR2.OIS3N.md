---
tags: [reference, bitfield, stm32l412, tim]
status: stub
gen: 3ea2454baefe
---
# TIM1_CR2.OIS3N

**Output Idle state 3**

| | |
|---|---|
| Register | [[TIM1_CR2]] |
| Bits | `[13]` (1 bit) |
| Access | read-write |
| Reset value | `0` (`0x0`) |
| CMSIS macros | `TIM_CR2_OIS3N`, `TIM_CR2_OIS3N_Msk`, `TIM_CR2_OIS3N_Pos` |

## In C
```c
TIM1->CR2 |= TIM_CR2_OIS3N;    // set
TIM1->CR2 &= ~TIM_CR2_OIS3N;   // clear
if (TIM1->CR2 & TIM_CR2_OIS3N) { }  // test
```

## Related
- [[TIM1_CR2]]

## My notes


## Sources
- `STM32L412.svd` (STM32CubeIDE device database); RM0394 (STM32L41xxx/42xxx/43xxx/44xxx/45xxx/46xxx reference manual)
- CMSIS device header `stm32l412xx.h` (STMicroelectronics/cmsis_device_l4)
