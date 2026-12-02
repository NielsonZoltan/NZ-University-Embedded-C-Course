---
tags: [reference, bitfield, stm32l412, tim]
status: stub
gen: cec8758deac8
---
# TIM1_SMCR.ETP

**External trigger polarity**

| | |
|---|---|
| Register | [[TIM1_SMCR]] |
| Bits | `[15]` (1 bit) |
| Access | read-write |
| Reset value | `0` (`0x0`) |
| CMSIS macros | `TIM_SMCR_ETP`, `TIM_SMCR_ETP_Msk`, `TIM_SMCR_ETP_Pos` |

## In C
```c
TIM1->SMCR |= TIM_SMCR_ETP;    // set
TIM1->SMCR &= ~TIM_SMCR_ETP;   // clear
if (TIM1->SMCR & TIM_SMCR_ETP) { }  // test
```

## Related
- [[TIM1_SMCR]]

## My notes


## Sources
- `STM32L412.svd` (STM32CubeIDE device database); RM0394 (STM32L41xxx/42xxx/43xxx/44xxx/45xxx/46xxx reference manual)
- CMSIS device header `stm32l412xx.h` (STMicroelectronics/cmsis_device_l4)
