---
tags: [reference, bitfield, stm32l412, tim]
status: stub
gen: d94d8ce3e84d
---
# TIM15_CR1.CKD

**Clock division**

| | |
|---|---|
| Register | [[TIM15_CR1]] |
| Bits | `[9:8]` (2 bits) |
| Access | read-write |
| Reset value | `0` (`0x0`) |
| CMSIS macros | `TIM_CR1_CKD`, `TIM_CR1_CKD_Msk`, `TIM_CR1_CKD_Pos` |

## In C
```c
uint32_t v = (TIM15->CR1 & TIM_CR1_CKD_Msk) >> TIM_CR1_CKD_Pos;  // read
TIM15->CR1 = (TIM15->CR1 & ~TIM_CR1_CKD_Msk) | (new_value << TIM_CR1_CKD_Pos);  // write
```

## Related
- [[TIM15_CR1]]

## My notes


## Sources
- `STM32L412.svd` (STM32CubeIDE device database); RM0394 (STM32L41xxx/42xxx/43xxx/44xxx/45xxx/46xxx reference manual)
- CMSIS device header `stm32l412xx.h` (STMicroelectronics/cmsis_device_l4)
