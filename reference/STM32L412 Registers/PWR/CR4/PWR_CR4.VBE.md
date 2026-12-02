---
tags: [reference, bitfield, stm32l412, pwr]
status: stub
gen: ad3c59682fe1
---
# PWR_CR4.VBE

**VBAT battery charging enable**

| | |
|---|---|
| Register | [[PWR_CR4]] |
| Bits | `[8]` (1 bit) |
| Access | read-write |
| Reset value | `0` (`0x0`) |
| CMSIS macros | `PWR_CR4_VBE`, `PWR_CR4_VBE_Msk`, `PWR_CR4_VBE_Pos` |

## In C
```c
PWR->CR4 |= PWR_CR4_VBE;    // set
PWR->CR4 &= ~PWR_CR4_VBE;   // clear
if (PWR->CR4 & PWR_CR4_VBE) { }  // test
```

## Driver functions that use it
[[LL_PWR_DisableBatteryCharging]], [[LL_PWR_EnableBatteryCharging]], [[LL_PWR_IsEnabledBatteryCharging]]

## Related
- [[PWR_CR4]]

## My notes


## Sources
- `STM32L412.svd` (STM32CubeIDE device database); RM0394 (STM32L41xxx/42xxx/43xxx/44xxx/45xxx/46xxx reference manual)
- CMSIS device header `stm32l412xx.h` (STMicroelectronics/cmsis_device_l4)
