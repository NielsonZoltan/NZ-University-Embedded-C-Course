---
tags: [reference, bitfield, stm32l412, pwr]
status: stub
gen: 4c79968eaa3b
---
# PWR_SR1.WUF5

**Wakeup flag 5**

| | |
|---|---|
| Register | [[PWR_SR1]] |
| Bits | `[4]` (1 bit) |
| Access | read-only |
| Reset value | `0` (`0x0`) |
| CMSIS macros | `PWR_SR1_WUF5`, `PWR_SR1_WUF5_Msk`, `PWR_SR1_WUF5_Pos` |

## In C
```c
PWR->SR1 |= PWR_SR1_WUF5;    // set
PWR->SR1 &= ~PWR_SR1_WUF5;   // clear
if (PWR->SR1 & PWR_SR1_WUF5) { }  // test
```

## Driver functions that use it
[[LL_PWR_IsActiveFlag_WU5]]

## Related
- [[PWR_SR1]]

## My notes


## Sources
- `STM32L412.svd` (STM32CubeIDE device database); RM0394 (STM32L41xxx/42xxx/43xxx/44xxx/45xxx/46xxx reference manual)
- CMSIS device header `stm32l412xx.h` (STMicroelectronics/cmsis_device_l4)
