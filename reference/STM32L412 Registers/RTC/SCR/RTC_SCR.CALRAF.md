---
tags: [reference, bitfield, stm32l412, rtc]
status: stub
gen: 72631deb987d
---
# RTC_SCR.CALRAF

**Clear alarm A flag**

| | |
|---|---|
| Register | [[RTC_SCR]] |
| Bits | `[0]` (1 bit) |
| Access | write-only |
| Reset value | `0` (`0x0`) |
| CMSIS macros | `RTC_SCR_CALRAF`, `RTC_SCR_CALRAF_Msk`, `RTC_SCR_CALRAF_Pos` |

## In C
```c
RTC->SCR |= RTC_SCR_CALRAF;    // set
RTC->SCR &= ~RTC_SCR_CALRAF;   // clear
if (RTC->SCR & RTC_SCR_CALRAF) { }  // test
```

## Related
- [[RTC_SCR]]

## My notes


## Sources
- `STM32L412.svd` (STM32CubeIDE device database); RM0394 (STM32L41xxx/42xxx/43xxx/44xxx/45xxx/46xxx reference manual)
- CMSIS device header `stm32l412xx.h` (STMicroelectronics/cmsis_device_l4)
