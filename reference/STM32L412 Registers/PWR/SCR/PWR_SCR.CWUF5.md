---
tags: [reference, bitfield, stm32l412, pwr]
status: stub
gen: 683092314963
---
# PWR_SCR.CWUF5

**Clear wakeup flag 5**

| | |
|---|---|
| Register | [[PWR_SCR]] |
| Bits | `[4]` (1 bit) |
| Access | write-only |
| Reset value | `0` (`0x0`) |
| CMSIS macros | `PWR_SCR_CWUF5`, `PWR_SCR_CWUF5_Msk`, `PWR_SCR_CWUF5_Pos` |

## In C
```c
PWR->SCR |= PWR_SCR_CWUF5;    // set
PWR->SCR &= ~PWR_SCR_CWUF5;   // clear
if (PWR->SCR & PWR_SCR_CWUF5) { }  // test
```

## Driver functions that use it
[[LL_PWR_ClearFlag_WU5]]

## Related
- [[PWR_SCR]]

## My notes


## Sources
- `STM32L412.svd` (STM32CubeIDE device database); RM0394 (STM32L41xxx/42xxx/43xxx/44xxx/45xxx/46xxx reference manual)
- CMSIS device header `stm32l412xx.h` (STMicroelectronics/cmsis_device_l4)
