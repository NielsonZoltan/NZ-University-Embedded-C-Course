---
tags: [reference, bitfield, stm32l412, rtc]
status: stub
gen: 554d6e976a39
---
# RTC_SR.ITSF

**Internal timestamp flag**

| | |
|---|---|
| Register | [[RTC_SR]] |
| Bits | `[5]` (1 bit) |
| Access | read-only |
| Reset value | `0` (`0x0`) |
| CMSIS macros | `RTC_SR_ITSF`, `RTC_SR_ITSF_Msk`, `RTC_SR_ITSF_Pos` |

## In C
```c
RTC->SR |= RTC_SR_ITSF;    // set
RTC->SR &= ~RTC_SR_ITSF;   // clear
if (RTC->SR & RTC_SR_ITSF) { }  // test
```

## Related
- [[RTC_SR]]

## My notes


## Sources
- `STM32L412.svd` (STM32CubeIDE device database); RM0394 (STM32L41xxx/42xxx/43xxx/44xxx/45xxx/46xxx reference manual)
- CMSIS device header `stm32l412xx.h` (STMicroelectronics/cmsis_device_l4)
