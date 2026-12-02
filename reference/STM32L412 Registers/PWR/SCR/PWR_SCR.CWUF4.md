---
tags: [reference, bitfield, stm32l412, pwr]
status: stub
gen: d3e7e7617f19
---
# PWR_SCR.CWUF4

**Clear wakeup flag 4**

| | |
|---|---|
| Register | [[PWR_SCR]] |
| Bits | `[3]` (1 bit) |
| Access | write-only |
| Reset value | `0` (`0x0`) |
| CMSIS macros | `PWR_SCR_CWUF4`, `PWR_SCR_CWUF4_Msk`, `PWR_SCR_CWUF4_Pos` |

## In C
```c
PWR->SCR |= PWR_SCR_CWUF4;    // set
PWR->SCR &= ~PWR_SCR_CWUF4;   // clear
if (PWR->SCR & PWR_SCR_CWUF4) { }  // test
```

## Driver functions that use it
[[LL_PWR_ClearFlag_WU4]]

## Related
- [[PWR_SCR]]

## My notes


## Sources
- `STM32L412.svd` (STM32CubeIDE device database); RM0394 (STM32L41xxx/42xxx/43xxx/44xxx/45xxx/46xxx reference manual)
- CMSIS device header `stm32l412xx.h` (STMicroelectronics/cmsis_device_l4)
