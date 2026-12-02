---
tags: [reference, bitfield, stm32l412, rtc]
status: stub
gen: 987ce7472432
---
# RTC_CR.TAMPTS

**Activate timestamp on tamper detection event**

| | |
|---|---|
| Register | [[RTC_CR]] |
| Bits | `[25]` (1 bit) |
| Access | read-write |
| Reset value | `0` (`0x0`) |
| CMSIS macros | `RTC_CR_TAMPTS`, `RTC_CR_TAMPTS_Msk`, `RTC_CR_TAMPTS_Pos` |

## In C
```c
RTC->CR |= RTC_CR_TAMPTS;    // set
RTC->CR &= ~RTC_CR_TAMPTS;   // clear
if (RTC->CR & RTC_CR_TAMPTS) { }  // test
```

## Related
- [[RTC_CR]]

## My notes


## Sources
- `STM32L412.svd` (STM32CubeIDE device database); RM0394 (STM32L41xxx/42xxx/43xxx/44xxx/45xxx/46xxx reference manual)
- CMSIS device header `stm32l412xx.h` (STMicroelectronics/cmsis_device_l4)
