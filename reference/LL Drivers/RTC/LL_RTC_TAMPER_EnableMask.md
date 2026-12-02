---
tags: [reference, function, ll, module-rtc]
status: stub
gen: 9dcdad4a1c7b
---
# LL_RTC_TAMPER_EnableMask

**Enable Tamper mask flag**

```c
void LL_RTC_TAMPER_EnableMask(TAMP_TypeDef *TAMPx, uint32_t Mask);
```

## Parameters
- `TAMPx`: TAMP Instance
- `Mask`: This parameter can be a combination of the following values: LL_RTC_TAMPER_MASK_TAMPER1 LL_RTC_TAMPER_MASK_TAMPER2

## Returns
None

## Notes from ST
- Associated Tamper IT must not enabled when tamper mask is set.

## Registers it touches
- `TAMP_CR2` `TAMP2MF`

## Related
- [[LL RTC Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_ll_rtc.h`
