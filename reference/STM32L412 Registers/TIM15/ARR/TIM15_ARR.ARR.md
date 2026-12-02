---
tags: [reference, bitfield, stm32l412, tim]
status: stub
gen: 9a7abf932e1f
---
# TIM15_ARR.ARR

**Auto-reload value**

| | |
|---|---|
| Register | [[TIM15_ARR]] |
| Bits | `[15:0]` (16 bits) |
| Access | read-write |
| Reset value | `65535` (`0xFFFF`) |
| CMSIS macros | `TIM_ARR_ARR`, `TIM_ARR_ARR_Msk`, `TIM_ARR_ARR_Pos` |

## In C
```c
uint32_t v = (TIM15->ARR & TIM_ARR_ARR_Msk) >> TIM_ARR_ARR_Pos;  // read
TIM15->ARR = (TIM15->ARR & ~TIM_ARR_ARR_Msk) | (new_value << TIM_ARR_ARR_Pos);  // write
```

## Related
- [[TIM15_ARR]]

## My notes


## Sources
- `STM32L412.svd` (STM32CubeIDE device database); RM0394 (STM32L41xxx/42xxx/43xxx/44xxx/45xxx/46xxx reference manual)
- CMSIS device header `stm32l412xx.h` (STMicroelectronics/cmsis_device_l4)
