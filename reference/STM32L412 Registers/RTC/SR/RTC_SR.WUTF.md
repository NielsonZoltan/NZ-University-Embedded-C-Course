---
tags: [reference, bitfield, stm32l412, rtc]
status: stub
gen: 4fbbb939ce61
---
# RTC_SR.WUTF

**Wakeup timer flag**

| | |
|---|---|
| Register | [[RTC_SR]] |
| Bits | `[2]` (1 bit) |
| Access | read-only |
| Reset value | `0` (`0x0`) |
| CMSIS macros | `RTC_SR_WUTF`, `RTC_SR_WUTF_Msk`, `RTC_SR_WUTF_Pos` |

## In C
```c
RTC->SR |= RTC_SR_WUTF;    // set
RTC->SR &= ~RTC_SR_WUTF;   // clear
if (RTC->SR & RTC_SR_WUTF) { }  // test
```

## Related
- [[RTC_SR]]

## My notes


## Sources
- `STM32L412.svd` (STM32CubeIDE device database); RM0394 (STM32L41xxx/42xxx/43xxx/44xxx/45xxx/46xxx reference manual)
- CMSIS device header `stm32l412xx.h` (STMicroelectronics/cmsis_device_l4)
