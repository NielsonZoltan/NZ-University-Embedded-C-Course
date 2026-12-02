---
tags: [reference, bitfield, stm32l412, pwr]
status: stub
gen: baf5fda6111d
---
# PWR_CR4.WP5

**Wakeup pin WKUP5 polarity**

| | |
|---|---|
| Register | [[PWR_CR4]] |
| Bits | `[4]` (1 bit) |
| Access | read-write |
| Reset value | `0` (`0x0`) |
| CMSIS macros | `PWR_CR4_WP5`, `PWR_CR4_WP5_Msk`, `PWR_CR4_WP5_Pos` |

## In C
```c
PWR->CR4 |= PWR_CR4_WP5;    // set
PWR->CR4 &= ~PWR_CR4_WP5;   // clear
if (PWR->CR4 & PWR_CR4_WP5) { }  // test
```

## Driver functions that use it
[[LL_PWR_IsWakeUpPinPolarityLow]], [[LL_PWR_SetWakeUpPinPolarityHigh]], [[LL_PWR_SetWakeUpPinPolarityLow]]

## Related
- [[PWR_CR4]]

## My notes


## Sources
- `STM32L412.svd` (STM32CubeIDE device database); RM0394 (STM32L41xxx/42xxx/43xxx/44xxx/45xxx/46xxx reference manual)
- CMSIS device header `stm32l412xx.h` (STMicroelectronics/cmsis_device_l4)
