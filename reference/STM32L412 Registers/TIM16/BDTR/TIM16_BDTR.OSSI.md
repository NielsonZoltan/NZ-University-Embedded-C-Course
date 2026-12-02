---
tags: [reference, bitfield, stm32l412, tim]
status: stub
gen: f16c3d07e56d
---
# TIM16_BDTR.OSSI

**Off-state selection for Idle mode**

| | |
|---|---|
| Register | [[TIM16_BDTR]] |
| Bits | `[10]` (1 bit) |
| Access | read-write |
| Reset value | `0` (`0x0`) |
| CMSIS macros | `TIM_BDTR_OSSI`, `TIM_BDTR_OSSI_Msk`, `TIM_BDTR_OSSI_Pos` |

## In C
```c
TIM16->BDTR |= TIM_BDTR_OSSI;    // set
TIM16->BDTR &= ~TIM_BDTR_OSSI;   // clear
if (TIM16->BDTR & TIM_BDTR_OSSI) { }  // test
```

## Related
- [[TIM16_BDTR]]

## My notes


## Sources
- `STM32L412.svd` (STM32CubeIDE device database); RM0394 (STM32L41xxx/42xxx/43xxx/44xxx/45xxx/46xxx reference manual)
- CMSIS device header `stm32l412xx.h` (STMicroelectronics/cmsis_device_l4)
