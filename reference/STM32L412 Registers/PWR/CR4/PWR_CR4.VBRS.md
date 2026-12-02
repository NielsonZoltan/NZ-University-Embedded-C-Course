---
tags: [reference, bitfield, stm32l412, pwr]
status: stub
gen: 18e6c2d5038f
---
# PWR_CR4.VBRS

**VBAT battery charging resistor selection**

| | |
|---|---|
| Register | [[PWR_CR4]] |
| Bits | `[9]` (1 bit) |
| Access | read-write |
| Reset value | `0` (`0x0`) |
| CMSIS macros | `PWR_CR4_VBRS`, `PWR_CR4_VBRS_Msk`, `PWR_CR4_VBRS_Pos` |

## In C
```c
PWR->CR4 |= PWR_CR4_VBRS;    // set
PWR->CR4 &= ~PWR_CR4_VBRS;   // clear
if (PWR->CR4 & PWR_CR4_VBRS) { }  // test
```

## Driver functions that use it
[[LL_PWR_GetBattChargResistor]], [[LL_PWR_SetBattChargResistor]]

## Related
- [[PWR_CR4]]

## My notes


## Sources
- `STM32L412.svd` (STM32CubeIDE device database); RM0394 (STM32L41xxx/42xxx/43xxx/44xxx/45xxx/46xxx reference manual)
- CMSIS device header `stm32l412xx.h` (STMicroelectronics/cmsis_device_l4)
