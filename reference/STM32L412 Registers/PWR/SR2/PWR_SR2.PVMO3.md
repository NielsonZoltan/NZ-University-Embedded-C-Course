---
tags: [reference, bitfield, stm32l412, pwr]
status: stub
gen: d53cd85132c8
---
# PWR_SR2.PVMO3

**Peripheral voltage monitoring output: VDDA vs. 1.62 V**

| | |
|---|---|
| Register | [[PWR_SR2]] |
| Bits | `[14]` (1 bit) |
| Access | read-only |
| Reset value | `0` (`0x0`) |
| CMSIS macros | `PWR_SR2_PVMO3`, `PWR_SR2_PVMO3_Msk`, `PWR_SR2_PVMO3_Pos` |

## In C
```c
PWR->SR2 |= PWR_SR2_PVMO3;    // set
PWR->SR2 &= ~PWR_SR2_PVMO3;   // clear
if (PWR->SR2 & PWR_SR2_PVMO3) { }  // test
```

## Driver functions that use it
[[LL_PWR_IsActiveFlag_PVMO3]]

## Related
- [[PWR_SR2]]

## My notes


## Sources
- `STM32L412.svd` (STM32CubeIDE device database); RM0394 (STM32L41xxx/42xxx/43xxx/44xxx/45xxx/46xxx reference manual)
- CMSIS device header `stm32l412xx.h` (STMicroelectronics/cmsis_device_l4)
