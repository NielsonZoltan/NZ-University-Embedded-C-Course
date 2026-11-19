---
tags: [reference, bitfield, stm32l412, rtc]
status: stub
gen: c07141786bc8
---
# RTC_CR.TAMPALRM_PU

**TAMPALRM pull-up enable**

| | |
|---|---|
| Register | [[RTC_CR]] |
| Bits | `[29]` (1 bit) |
| Access | read-write |
| Reset value | `0` (`0x0`) |
| CMSIS macros | `RTC_CR_TAMPALRM_PU`, `RTC_CR_TAMPALRM_PU_Msk`, `RTC_CR_TAMPALRM_PU_Pos` |

## In C
```c
RTC->CR |= RTC_CR_TAMPALRM_PU;    // set
RTC->CR &= ~RTC_CR_TAMPALRM_PU;   // clear
if (RTC->CR & RTC_CR_TAMPALRM_PU) { }  // test
```

## Related
- [[RTC_CR]]

## My notes


## Sources
- `STM32L412.svd` (STM32CubeIDE device database); RM0394 (STM32L41xxx/42xxx/43xxx/44xxx/45xxx/46xxx reference manual)
- CMSIS device header `stm32l412xx.h` (STMicroelectronics/cmsis_device_l4)
