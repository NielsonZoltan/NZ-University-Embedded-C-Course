---
tags: [reference, bitfield, stm32l412, tim]
status: stub
gen: c71abb529e71
---
# TIM2_SMCR.ECE

**External clock enable**

| | |
|---|---|
| Register | [[TIM2_SMCR]] |
| Bits | `[14]` (1 bit) |
| Access | read-write |
| Reset value | `0` (`0x0`) |
| CMSIS macros | `TIM_SMCR_ECE`, `TIM_SMCR_ECE_Msk`, `TIM_SMCR_ECE_Pos` |

## In C
```c
TIM2->SMCR |= TIM_SMCR_ECE;    // set
TIM2->SMCR &= ~TIM_SMCR_ECE;   // clear
if (TIM2->SMCR & TIM_SMCR_ECE) { }  // test
```

## Related
- [[TIM2_SMCR]]

## My notes


## Sources
- `STM32L412.svd` (STM32CubeIDE device database); RM0394 (STM32L41xxx/42xxx/43xxx/44xxx/45xxx/46xxx reference manual)
- CMSIS device header `stm32l412xx.h` (STMicroelectronics/cmsis_device_l4)
