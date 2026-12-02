---
tags: [reference, bitfield, stm32l412, rtc]
status: stub
gen: b1cef92312f6
---
# RTC_DR.MT

**Month tens in BCD format**

| | |
|---|---|
| Register | [[RTC_DR]] |
| Bits | `[12]` (1 bit) |
| Access | read-write |
| Reset value | `0` (`0x0`) |
| CMSIS macros | `RTC_DR_MT`, `RTC_DR_MT_Msk`, `RTC_DR_MT_Pos` |

## In C
```c
RTC->DR |= RTC_DR_MT;    // set
RTC->DR &= ~RTC_DR_MT;   // clear
if (RTC->DR & RTC_DR_MT) { }  // test
```

## Related
- [[RTC_DR]]

## My notes


## Sources
- `STM32L412.svd` (STM32CubeIDE device database); RM0394 (STM32L41xxx/42xxx/43xxx/44xxx/45xxx/46xxx reference manual)
- CMSIS device header `stm32l412xx.h` (STMicroelectronics/cmsis_device_l4)
