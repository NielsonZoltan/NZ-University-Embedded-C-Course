---
tags: [reference, bitfield, stm32l412, pwr]
status: stub
gen: ae5e52968b62
---
# PWR_SR1.WUF1

**Wakeup flag 1**

| | |
|---|---|
| Register | [[PWR_SR1]] |
| Bits | `[0]` (1 bit) |
| Access | read-only |
| Reset value | `0` (`0x0`) |
| CMSIS macros | `PWR_SR1_WUF1`, `PWR_SR1_WUF1_Msk`, `PWR_SR1_WUF1_Pos` |

## In C
```c
PWR->SR1 |= PWR_SR1_WUF1;    // set
PWR->SR1 &= ~PWR_SR1_WUF1;   // clear
if (PWR->SR1 & PWR_SR1_WUF1) { }  // test
```

## Driver functions that use it
[[LL_PWR_IsActiveFlag_WU1]]

## Related
- [[PWR_SR1]]

## My notes


## Sources
- `STM32L412.svd` (STM32CubeIDE device database); RM0394 (STM32L41xxx/42xxx/43xxx/44xxx/45xxx/46xxx reference manual)
- CMSIS device header `stm32l412xx.h` (STMicroelectronics/cmsis_device_l4)
