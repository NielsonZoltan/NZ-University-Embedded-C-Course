---
tags: [reference, function, ll, module-adc]
status: stub
gen: a975ab344782
---
# LL_ADC_INJ_SetTrigAuto

**Set ADC group injected conversion trigger: independent or from ADC group regular.**

```c
void LL_ADC_INJ_SetTrigAuto(ADC_TypeDef *ADCx, uint32_t TrigAuto);
```

## Parameters
- `ADCx`: ADC instance
- `TrigAuto`: This parameter can be one of the following values: LL_ADC_INJ_TRIG_INDEPENDENT LL_ADC_INJ_TRIG_FROM_GRP_REGULAR

## Returns
None

## Notes from ST
- This mode can be used to extend number of data registers updated after one ADC conversion trigger and with data permanently kept (not erased by successive conversions of scan of ADC sequencer ranks), up to 5 data registers: 1 data register on ADC group regular, 4 data registers on ADC group injected.
- If ADC group injected injected trigger source is set to an external trigger, this feature must be must be set to independent trigger. ADC group injected automatic trigger is compliant only with group injected trigger source set to SW start, without any further action on ADC group injected conversion start or stop: in this case, ADC group injected is controlled only from ADC group regular.
- It is not possible to enable both ADC group injected auto-injected mode and sequencer discontinuous mode.
- On this STM32 series, setting of this feature is conditioned to ADC state: ADC must be disabled or enabled without conversion on going on either groups regular or injected.

## Registers it touches
- `CFGR` `JAUTO`

## Related
- [[LL ADC Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_ll_adc.h`
