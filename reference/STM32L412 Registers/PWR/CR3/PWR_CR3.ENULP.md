---
tags: [reference, bitfield, stm32l412, pwr]
status: stub
gen: 26270a456f3b
---
# PWR_CR3.ENULP

**Enable ULP sampling of BOR and PVD**

| | |
|---|---|
| Register | [[PWR_CR3]] |
| Bits | `[11]` (1 bit) |
| Access | read-write |
| Reset value | `0` (`0x0`) |
| CMSIS macros | `PWR_CR3_ENULP`, `PWR_CR3_ENULP_Msk`, `PWR_CR3_ENULP_Pos` |

## In C
```c
PWR->CR3 |= PWR_CR3_ENULP;    // set
PWR->CR3 &= ~PWR_CR3_ENULP;   // clear
if (PWR->CR3 & PWR_CR3_ENULP) { }  // test
```

## Driver functions that use it
[[LL_PWR_DisableBORPVD_ULP]], [[LL_PWR_EnableBORPVD_ULP]], [[LL_PWR_IsEnabledBORPVD_ULP]]

## Related
- [[PWR_CR3]]

## My notes


## Sources
- `STM32L412.svd` (STM32CubeIDE device database); RM0394 (STM32L41xxx/42xxx/43xxx/44xxx/45xxx/46xxx reference manual)
- CMSIS device header `stm32l412xx.h` (STMicroelectronics/cmsis_device_l4)
