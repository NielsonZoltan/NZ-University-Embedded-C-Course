---
tags: [reference, bitfield, stm32l412, tim]
status: stub
gen: 12bf549a7190
---
# TIM1_BDTR.AOE

**Automatic output enable**

| | |
|---|---|
| Register | [[TIM1_BDTR]] |
| Bits | `[14]` (1 bit) |
| Access | read-write |
| Reset value | `0` (`0x0`) |
| CMSIS macros | `TIM_BDTR_AOE`, `TIM_BDTR_AOE_Msk`, `TIM_BDTR_AOE_Pos` |

## In C
```c
TIM1->BDTR |= TIM_BDTR_AOE;    // set
TIM1->BDTR &= ~TIM_BDTR_AOE;   // clear
if (TIM1->BDTR & TIM_BDTR_AOE) { }  // test
```

## Driver functions that use it
[[LL_TIM_DisableAutomaticOutput]], [[LL_TIM_EnableAutomaticOutput]], [[LL_TIM_IsEnabledAutomaticOutput]]

## Related
- [[TIM1_BDTR]]

## My notes


## Sources
- `STM32L412.svd` (STM32CubeIDE device database); RM0394 (STM32L41xxx/42xxx/43xxx/44xxx/45xxx/46xxx reference manual)
- CMSIS device header `stm32l412xx.h` (STMicroelectronics/cmsis_device_l4)
