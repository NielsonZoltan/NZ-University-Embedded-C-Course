---
tags: [reference, bitfield, stm32l412, tim]
status: stub
gen: 30acc714188e
---
# TIM16_BDTR.OSSR

**Off-state selection for Run mode**

| | |
|---|---|
| Register | [[TIM16_BDTR]] |
| Bits | `[11]` (1 bit) |
| Access | read-write |
| Reset value | `0` (`0x0`) |
| CMSIS macros | `TIM_BDTR_OSSR`, `TIM_BDTR_OSSR_Msk`, `TIM_BDTR_OSSR_Pos` |

## In C
```c
TIM16->BDTR |= TIM_BDTR_OSSR;    // set
TIM16->BDTR &= ~TIM_BDTR_OSSR;   // clear
if (TIM16->BDTR & TIM_BDTR_OSSR) { }  // test
```

## Related
- [[TIM16_BDTR]]

## My notes


## Sources
- `STM32L412.svd` (STM32CubeIDE device database); RM0394 (STM32L41xxx/42xxx/43xxx/44xxx/45xxx/46xxx reference manual)
- CMSIS device header `stm32l412xx.h` (STMicroelectronics/cmsis_device_l4)
