---
tags: [reference, bitfield, stm32l412, pwr]
status: stub
gen: 36eb85fc0cbd
---
# PWR_SR1.WUF3

**Wakeup flag 3**

| | |
|---|---|
| Register | [[PWR_SR1]] |
| Bits | `[2]` (1 bit) |
| Access | read-only |
| Reset value | `0` (`0x0`) |
| CMSIS macros | `PWR_SR1_WUF3`, `PWR_SR1_WUF3_Msk`, `PWR_SR1_WUF3_Pos` |

## In C
```c
PWR->SR1 |= PWR_SR1_WUF3;    // set
PWR->SR1 &= ~PWR_SR1_WUF3;   // clear
if (PWR->SR1 & PWR_SR1_WUF3) { }  // test
```

## Driver functions that use it
[[LL_PWR_IsActiveFlag_WU3]]

## Related
- [[PWR_SR1]]

## My notes


## Sources
- `STM32L412.svd` (STM32CubeIDE device database); RM0394 (STM32L41xxx/42xxx/43xxx/44xxx/45xxx/46xxx reference manual)
- CMSIS device header `stm32l412xx.h` (STMicroelectronics/cmsis_device_l4)
