---
tags: [reference, bitfield, stm32l412, pwr]
status: stub
gen: 9a791a4caf8a
---
# PWR_CR1.VOS

**Voltage scaling range selection**

| | |
|---|---|
| Register | [[PWR_CR1]] |
| Bits | `[10:9]` (2 bits) |
| Access | read-write |
| Reset value | `1` (`0x1`) |
| CMSIS macros | `PWR_CR1_VOS`, `PWR_CR1_VOS_Msk`, `PWR_CR1_VOS_Pos` |

## In C
```c
uint32_t v = (PWR->CR1 & PWR_CR1_VOS_Msk) >> PWR_CR1_VOS_Pos;  // read
PWR->CR1 = (PWR->CR1 & ~PWR_CR1_VOS_Msk) | (new_value << PWR_CR1_VOS_Pos);  // write
```

## Driver functions that use it
[[LL_PWR_GetRegulVoltageScaling]], [[LL_PWR_SetRegulVoltageScaling]]

## Related
- [[PWR_CR1]]

## My notes


## Sources
- `STM32L412.svd` (STM32CubeIDE device database); RM0394 (STM32L41xxx/42xxx/43xxx/44xxx/45xxx/46xxx reference manual)
- CMSIS device header `stm32l412xx.h` (STMicroelectronics/cmsis_device_l4)
