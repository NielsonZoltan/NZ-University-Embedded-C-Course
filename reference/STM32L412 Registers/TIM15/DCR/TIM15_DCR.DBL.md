---
tags: [reference, bitfield, stm32l412, tim]
status: stub
gen: 0a779ccb7965
---
# TIM15_DCR.DBL

**DMA burst length**

| | |
|---|---|
| Register | [[TIM15_DCR]] |
| Bits | `[12:8]` (5 bits) |
| Access | read-write |
| Reset value | `0` (`0x0`) |
| CMSIS macros | `TIM_DCR_DBL`, `TIM_DCR_DBL_Msk`, `TIM_DCR_DBL_Pos` |

## In C
```c
uint32_t v = (TIM15->DCR & TIM_DCR_DBL_Msk) >> TIM_DCR_DBL_Pos;  // read
TIM15->DCR = (TIM15->DCR & ~TIM_DCR_DBL_Msk) | (new_value << TIM_DCR_DBL_Pos);  // write
```

## Related
- [[TIM15_DCR]]

## My notes


## Sources
- `STM32L412.svd` (STM32CubeIDE device database); RM0394 (STM32L41xxx/42xxx/43xxx/44xxx/45xxx/46xxx reference manual)
- CMSIS device header `stm32l412xx.h` (STMicroelectronics/cmsis_device_l4)
