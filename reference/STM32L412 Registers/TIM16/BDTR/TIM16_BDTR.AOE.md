---
tags: [reference, bitfield, stm32l412, tim]
status: stub
gen: ea52b28bbf32
---
# TIM16_BDTR.AOE

**Automatic output enable**

| | |
|---|---|
| Register | [[TIM16_BDTR]] |
| Bits | `[14]` (1 bit) |
| Access | read-write |
| Reset value | `0` (`0x0`) |
| CMSIS macros | `TIM_BDTR_AOE`, `TIM_BDTR_AOE_Msk`, `TIM_BDTR_AOE_Pos` |

## In C
```c
TIM16->BDTR |= TIM_BDTR_AOE;    // set
TIM16->BDTR &= ~TIM_BDTR_AOE;   // clear
if (TIM16->BDTR & TIM_BDTR_AOE) { }  // test
```

## Related
- [[TIM16_BDTR]]

## My notes


## Sources
- `STM32L412.svd` (STM32CubeIDE device database); RM0394 (STM32L41xxx/42xxx/43xxx/44xxx/45xxx/46xxx reference manual)
- CMSIS device header `stm32l412xx.h` (STMicroelectronics/cmsis_device_l4)
