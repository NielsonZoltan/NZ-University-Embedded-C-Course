---
tags: [reference, bitfield, stm32l412, rtc]
status: stub
gen: 3392759fbbfa
---
# RTC_SR.TSF

**Timestamp flag**

| | |
|---|---|
| Register | [[RTC_SR]] |
| Bits | `[3]` (1 bit) |
| Access | read-only |
| Reset value | `0` (`0x0`) |
| CMSIS macros | `RTC_SR_TSF`, `RTC_SR_TSF_Msk`, `RTC_SR_TSF_Pos` |

## In C
```c
RTC->SR |= RTC_SR_TSF;    // set
RTC->SR &= ~RTC_SR_TSF;   // clear
if (RTC->SR & RTC_SR_TSF) { }  // test
```

## Related
- [[RTC_SR]]

## My notes


## Sources
- `STM32L412.svd` (STM32CubeIDE device database); RM0394 (STM32L41xxx/42xxx/43xxx/44xxx/45xxx/46xxx reference manual)
- CMSIS device header `stm32l412xx.h` (STMicroelectronics/cmsis_device_l4)
