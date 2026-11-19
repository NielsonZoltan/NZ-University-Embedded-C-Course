---
tags: [reference, bitfield, stm32l412, tim]
status: stub
gen: c35ea9fd554d
---
# TIM1_OR1.ETR_ADC1_RMP

**External trigger remap on ADC1 analog watchdog**

| | |
|---|---|
| Register | [[TIM1_OR1]] |
| Bits | `[1:0]` (2 bits) |
| Access | read-write |
| Reset value | `0` (`0x0`) |
| CMSIS macros | `TIM1_OR1_ETR_ADC1_RMP`, `TIM1_OR1_ETR_ADC1_RMP_Msk`, `TIM1_OR1_ETR_ADC1_RMP_Pos` |

## In C
```c
uint32_t v = (TIM1->OR1 & TIM1_OR1_ETR_ADC1_RMP_Msk) >> TIM1_OR1_ETR_ADC1_RMP_Pos;  // read
TIM1->OR1 = (TIM1->OR1 & ~TIM1_OR1_ETR_ADC1_RMP_Msk) | (new_value << TIM1_OR1_ETR_ADC1_RMP_Pos);  // write
```

## Related
- [[TIM1_OR1]]

## My notes


## Sources
- `STM32L412.svd` (STM32CubeIDE device database); RM0394 (STM32L41xxx/42xxx/43xxx/44xxx/45xxx/46xxx reference manual)
- CMSIS device header `stm32l412xx.h` (STMicroelectronics/cmsis_device_l4)
