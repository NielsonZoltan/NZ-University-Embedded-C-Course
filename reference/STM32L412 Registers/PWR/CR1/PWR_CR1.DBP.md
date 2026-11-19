---
tags: [reference, bitfield, stm32l412, pwr]
status: stub
gen: c4c6329ecab0
---
# PWR_CR1.DBP

**Disable backup domain write protection**

| | |
|---|---|
| Register | [[PWR_CR1]] |
| Bits | `[8]` (1 bit) |
| Access | read-write |
| Reset value | `0` (`0x0`) |
| CMSIS macros | `PWR_CR1_DBP`, `PWR_CR1_DBP_Msk`, `PWR_CR1_DBP_Pos` |

## In C
```c
PWR->CR1 |= PWR_CR1_DBP;    // set
PWR->CR1 &= ~PWR_CR1_DBP;   // clear
if (PWR->CR1 & PWR_CR1_DBP) { }  // test
```

## Driver functions that use it
[[LL_PWR_DisableBkUpAccess]], [[LL_PWR_EnableBkUpAccess]], [[LL_PWR_IsEnabledBkUpAccess]]

## Related
- [[PWR_CR1]]

## My notes


## Sources
- `STM32L412.svd` (STM32CubeIDE device database); RM0394 (STM32L41xxx/42xxx/43xxx/44xxx/45xxx/46xxx reference manual)
- CMSIS device header `stm32l412xx.h` (STMicroelectronics/cmsis_device_l4)
