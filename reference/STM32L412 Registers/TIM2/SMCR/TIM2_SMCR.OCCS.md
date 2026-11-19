---
tags: [reference, bitfield, stm32l412, tim]
status: stub
gen: 5ab9b33b6788
---
# TIM2_SMCR.OCCS

**OCREF clear selection**

| | |
|---|---|
| Register | [[TIM2_SMCR]] |
| Bits | `[3]` (1 bit) |
| Access | read-write |
| Reset value | `0` (`0x0`) |
| CMSIS macros | `TIM_SMCR_OCCS`, `TIM_SMCR_OCCS_Msk`, `TIM_SMCR_OCCS_Pos` |

## In C
```c
TIM2->SMCR |= TIM_SMCR_OCCS;    // set
TIM2->SMCR &= ~TIM_SMCR_OCCS;   // clear
if (TIM2->SMCR & TIM_SMCR_OCCS) { }  // test
```

## Related
- [[TIM2_SMCR]]

## My notes


## Sources
- `STM32L412.svd` (STM32CubeIDE device database); RM0394 (STM32L41xxx/42xxx/43xxx/44xxx/45xxx/46xxx reference manual)
- CMSIS device header `stm32l412xx.h` (STMicroelectronics/cmsis_device_l4)
