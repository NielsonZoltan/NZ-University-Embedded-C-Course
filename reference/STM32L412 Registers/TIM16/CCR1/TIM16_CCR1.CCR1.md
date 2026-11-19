---
tags: [reference, bitfield, stm32l412, tim]
status: stub
gen: eb2f7a7bab78
---
# TIM16_CCR1.CCR1

**Capture/Compare 1 value**

| | |
|---|---|
| Register | [[TIM16_CCR1]] |
| Bits | `[15:0]` (16 bits) |
| Access | read-write |
| Reset value | `0` (`0x0`) |
| CMSIS macros | `TIM_CCR1_CCR1`, `TIM_CCR1_CCR1_Msk`, `TIM_CCR1_CCR1_Pos` |

## In C
```c
uint32_t v = (TIM16->CCR1 & TIM_CCR1_CCR1_Msk) >> TIM_CCR1_CCR1_Pos;  // read
TIM16->CCR1 = (TIM16->CCR1 & ~TIM_CCR1_CCR1_Msk) | (new_value << TIM_CCR1_CCR1_Pos);  // write
```

## Related
- [[TIM16_CCR1]]

## My notes


## Sources
- `STM32L412.svd` (STM32CubeIDE device database); RM0394 (STM32L41xxx/42xxx/43xxx/44xxx/45xxx/46xxx reference manual)
- CMSIS device header `stm32l412xx.h` (STMicroelectronics/cmsis_device_l4)
