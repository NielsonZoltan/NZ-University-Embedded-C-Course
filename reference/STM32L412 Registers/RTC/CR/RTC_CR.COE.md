---
tags: [reference, bitfield, stm32l412, rtc]
status: stub
gen: 2bf74f70c85c
---
# RTC_CR.COE

**Calibration output enable**

| | |
|---|---|
| Register | [[RTC_CR]] |
| Bits | `[23]` (1 bit) |
| Access | read-write |
| Reset value | `0` (`0x0`) |
| CMSIS macros | `RTC_CR_COE`, `RTC_CR_COE_Msk`, `RTC_CR_COE_Pos` |

## In C
```c
RTC->CR |= RTC_CR_COE;    // set
RTC->CR &= ~RTC_CR_COE;   // clear
if (RTC->CR & RTC_CR_COE) { }  // test
```

## Related
- [[RTC_CR]]

## My notes


## Sources
- `STM32L412.svd` (STM32CubeIDE device database); RM0394 (STM32L41xxx/42xxx/43xxx/44xxx/45xxx/46xxx reference manual)
- CMSIS device header `stm32l412xx.h` (STMicroelectronics/cmsis_device_l4)
