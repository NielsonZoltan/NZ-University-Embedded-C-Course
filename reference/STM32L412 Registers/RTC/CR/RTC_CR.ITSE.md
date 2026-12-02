---
tags: [reference, bitfield, stm32l412, rtc]
status: stub
gen: a5647b26462d
---
# RTC_CR.ITSE

**timestamp on internal event enable**

| | |
|---|---|
| Register | [[RTC_CR]] |
| Bits | `[24]` (1 bit) |
| Access | read-write |
| Reset value | `0` (`0x0`) |
| CMSIS macros | `RTC_CR_ITSE`, `RTC_CR_ITSE_Msk`, `RTC_CR_ITSE_Pos` |

## In C
```c
RTC->CR |= RTC_CR_ITSE;    // set
RTC->CR &= ~RTC_CR_ITSE;   // clear
if (RTC->CR & RTC_CR_ITSE) { }  // test
```

## Related
- [[RTC_CR]]

## My notes


## Sources
- `STM32L412.svd` (STM32CubeIDE device database); RM0394 (STM32L41xxx/42xxx/43xxx/44xxx/45xxx/46xxx reference manual)
- CMSIS device header `stm32l412xx.h` (STMicroelectronics/cmsis_device_l4)
