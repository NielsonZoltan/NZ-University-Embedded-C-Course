---
tags: [reference, bitfield, stm32l412, rtc]
status: stub
gen: bd10a23bc3e5
---
# RTC_SHIFTR.ADD1S

**Add one second**

| | |
|---|---|
| Register | [[RTC_SHIFTR]] |
| Bits | `[31]` (1 bit) |
| Access | write-only |
| Reset value | `0` (`0x0`) |
| CMSIS macros | `RTC_SHIFTR_ADD1S`, `RTC_SHIFTR_ADD1S_Msk`, `RTC_SHIFTR_ADD1S_Pos` |

## In C
```c
RTC->SHIFTR |= RTC_SHIFTR_ADD1S;    // set
RTC->SHIFTR &= ~RTC_SHIFTR_ADD1S;   // clear
if (RTC->SHIFTR & RTC_SHIFTR_ADD1S) { }  // test
```

## Related
- [[RTC_SHIFTR]]

## My notes


## Sources
- `STM32L412.svd` (STM32CubeIDE device database); RM0394 (STM32L41xxx/42xxx/43xxx/44xxx/45xxx/46xxx reference manual)
- CMSIS device header `stm32l412xx.h` (STMicroelectronics/cmsis_device_l4)
