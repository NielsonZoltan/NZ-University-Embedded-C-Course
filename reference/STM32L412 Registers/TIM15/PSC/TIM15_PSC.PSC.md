---
tags: [reference, bitfield, stm32l412, tim]
status: stub
gen: f8e5725f534f
---
# TIM15_PSC.PSC

**Prescaler value**

| | |
|---|---|
| Register | [[TIM15_PSC]] |
| Bits | `[15:0]` (16 bits) |
| Access | read-write |
| Reset value | `0` (`0x0`) |
| CMSIS macros | `TIM_PSC_PSC`, `TIM_PSC_PSC_Msk`, `TIM_PSC_PSC_Pos` |

## In C
```c
uint32_t v = (TIM15->PSC & TIM_PSC_PSC_Msk) >> TIM_PSC_PSC_Pos;  // read
TIM15->PSC = (TIM15->PSC & ~TIM_PSC_PSC_Msk) | (new_value << TIM_PSC_PSC_Pos);  // write
```

## Related
- [[TIM15_PSC]]

## My notes


## Sources
- `STM32L412.svd` (STM32CubeIDE device database); RM0394 (STM32L41xxx/42xxx/43xxx/44xxx/45xxx/46xxx reference manual)
- CMSIS device header `stm32l412xx.h` (STMicroelectronics/cmsis_device_l4)
