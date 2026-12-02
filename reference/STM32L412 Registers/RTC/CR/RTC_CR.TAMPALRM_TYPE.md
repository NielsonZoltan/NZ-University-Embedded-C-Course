---
tags: [reference, bitfield, stm32l412, rtc]
status: stub
gen: 6786619e653e
---
# RTC_CR.TAMPALRM_TYPE

**TAMPALRM output type**

| | |
|---|---|
| Register | [[RTC_CR]] |
| Bits | `[30]` (1 bit) |
| Access | read-write |
| Reset value | `0` (`0x0`) |
| CMSIS macros | `RTC_CR_TAMPALRM_TYPE`, `RTC_CR_TAMPALRM_TYPE_Msk`, `RTC_CR_TAMPALRM_TYPE_Pos` |

## In C
```c
RTC->CR |= RTC_CR_TAMPALRM_TYPE;    // set
RTC->CR &= ~RTC_CR_TAMPALRM_TYPE;   // clear
if (RTC->CR & RTC_CR_TAMPALRM_TYPE) { }  // test
```

## Related
- [[RTC_CR]]

## My notes


## Sources
- `STM32L412.svd` (STM32CubeIDE device database); RM0394 (STM32L41xxx/42xxx/43xxx/44xxx/45xxx/46xxx reference manual)
- CMSIS device header `stm32l412xx.h` (STMicroelectronics/cmsis_device_l4)
