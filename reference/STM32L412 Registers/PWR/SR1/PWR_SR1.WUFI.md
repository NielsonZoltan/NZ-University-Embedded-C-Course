---
tags: [reference, bitfield, stm32l412, pwr]
status: stub
gen: ad9847e3cc14
---
# PWR_SR1.WUFI

**Wakeup flag internal**

| | |
|---|---|
| Register | [[PWR_SR1]] |
| Bits | `[15]` (1 bit) |
| Access | read-only |
| Reset value | `0` (`0x0`) |
| CMSIS macros | `PWR_SR1_WUFI`, `PWR_SR1_WUFI_Msk`, `PWR_SR1_WUFI_Pos` |

## In C
```c
PWR->SR1 |= PWR_SR1_WUFI;    // set
PWR->SR1 &= ~PWR_SR1_WUFI;   // clear
if (PWR->SR1 & PWR_SR1_WUFI) { }  // test
```

## Driver functions that use it
[[LL_PWR_IsActiveFlag_InternWU]]

## Related
- [[PWR_SR1]]

## My notes


## Sources
- `STM32L412.svd` (STM32CubeIDE device database); RM0394 (STM32L41xxx/42xxx/43xxx/44xxx/45xxx/46xxx reference manual)
- CMSIS device header `stm32l412xx.h` (STMicroelectronics/cmsis_device_l4)
