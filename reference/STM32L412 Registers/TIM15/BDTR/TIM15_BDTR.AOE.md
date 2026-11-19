---
tags: [reference, bitfield, stm32l412, tim]
status: stub
gen: 55d2f2c610b6
---
# TIM15_BDTR.AOE

**Automatic output enable**

| | |
|---|---|
| Register | [[TIM15_BDTR]] |
| Bits | `[14]` (1 bit) |
| Access | read-write |
| Reset value | `0` (`0x0`) |
| CMSIS macros | `TIM_BDTR_AOE`, `TIM_BDTR_AOE_Msk`, `TIM_BDTR_AOE_Pos` |

## In C
```c
TIM15->BDTR |= TIM_BDTR_AOE;    // set
TIM15->BDTR &= ~TIM_BDTR_AOE;   // clear
if (TIM15->BDTR & TIM_BDTR_AOE) { }  // test
```

## Related
- [[TIM15_BDTR]]

## My notes


## Sources
- `STM32L412.svd` (STM32CubeIDE device database); RM0394 (STM32L41xxx/42xxx/43xxx/44xxx/45xxx/46xxx reference manual)
- CMSIS device header `stm32l412xx.h` (STMicroelectronics/cmsis_device_l4)
