---
tags: [reference, bitfield, stm32l412, tim]
status: stub
gen: 4dd78a3fcdd7
---
# TIM1_DCR.DBA

**DMA base address**

| | |
|---|---|
| Register | [[TIM1_DCR]] |
| Bits | `[4:0]` (5 bits) |
| Access | read-write |
| Reset value | `0` (`0x0`) |
| CMSIS macros | `TIM_DCR_DBA`, `TIM_DCR_DBA_Msk`, `TIM_DCR_DBA_Pos` |

## In C
```c
uint32_t v = (TIM1->DCR & TIM_DCR_DBA_Msk) >> TIM_DCR_DBA_Pos;  // read
TIM1->DCR = (TIM1->DCR & ~TIM_DCR_DBA_Msk) | (new_value << TIM_DCR_DBA_Pos);  // write
```

## Driver functions that use it
[[LL_TIM_ConfigDMABurst]]

## Related
- [[TIM1_DCR]]

## My notes


## Sources
- `STM32L412.svd` (STM32CubeIDE device database); RM0394 (STM32L41xxx/42xxx/43xxx/44xxx/45xxx/46xxx reference manual)
- CMSIS device header `stm32l412xx.h` (STMicroelectronics/cmsis_device_l4)
