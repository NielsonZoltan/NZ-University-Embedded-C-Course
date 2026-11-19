---
tags: [reference, bitfield, stm32l412, pwr]
status: stub
gen: 0d9f6042a421
---
# PWR_SR2.PVDO

**Power voltage detector output**

| | |
|---|---|
| Register | [[PWR_SR2]] |
| Bits | `[11]` (1 bit) |
| Access | read-only |
| Reset value | `0` (`0x0`) |
| CMSIS macros | `PWR_SR2_PVDO`, `PWR_SR2_PVDO_Msk`, `PWR_SR2_PVDO_Pos` |

## In C
```c
PWR->SR2 |= PWR_SR2_PVDO;    // set
PWR->SR2 &= ~PWR_SR2_PVDO;   // clear
if (PWR->SR2 & PWR_SR2_PVDO) { }  // test
```

## Driver functions that use it
[[LL_PWR_IsActiveFlag_PVDO]]

## Related
- [[PWR_SR2]]

## My notes


## Sources
- `STM32L412.svd` (STM32CubeIDE device database); RM0394 (STM32L41xxx/42xxx/43xxx/44xxx/45xxx/46xxx reference manual)
- CMSIS device header `stm32l412xx.h` (STMicroelectronics/cmsis_device_l4)
