---
tags: [reference, function, ll, module-rtc]
status: stub
gen: 68809d24d4ba
---
# LL_RTC_TAMPER_DisableEraseBKP

**Disable backup register erase after Tamper event detection**

```c
void LL_RTC_TAMPER_DisableEraseBKP(TAMP_TypeDef *TAMPx, uint32_t Tamper);
```

## Parameters
- `TAMPx`: TAMP Instance
- `Tamper`: This parameter can be a combination of the following values: LL_RTC_TAMPER_NOERASE_TAMPER1 LL_RTC_TAMPER_NOERASE_TAMPER2

## Returns
None

## Registers it touches
- `TAMP_CR2` `TAMP2NOERASE`

## Related
- [[LL RTC Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_ll_rtc.h`
