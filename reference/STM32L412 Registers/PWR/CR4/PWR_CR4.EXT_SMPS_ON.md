---
tags: [reference, bitfield, stm32l412, pwr]
status: stub
gen: 61c773951451
---
# PWR_CR4.EXT_SMPS_ON

**External SMPS On**

| | |
|---|---|
| Register | [[PWR_CR4]] |
| Bits | `[13]` (1 bit) |
| Access | read-write |
| Reset value | `0` (`0x0`) |
| CMSIS macros | `PWR_CR4_EXT_SMPS_ON`, `PWR_CR4_EXT_SMPS_ON_Msk`, `PWR_CR4_EXT_SMPS_ON_Pos` |

## In C
```c
PWR->CR4 |= PWR_CR4_EXT_SMPS_ON;    // set
PWR->CR4 &= ~PWR_CR4_EXT_SMPS_ON;   // clear
if (PWR->CR4 & PWR_CR4_EXT_SMPS_ON) { }  // test
```

## Driver functions that use it
[[LL_PWR_DisableExtSMPS_0V95]], [[LL_PWR_EnableExtSMPS_0V95]], [[LL_PWR_IsEnabledExtSMPS_0V95]]

## Related
- [[PWR_CR4]]

## My notes


## Sources
- `STM32L412.svd` (STM32CubeIDE device database); RM0394 (STM32L41xxx/42xxx/43xxx/44xxx/45xxx/46xxx reference manual)
- CMSIS device header `stm32l412xx.h` (STMicroelectronics/cmsis_device_l4)
