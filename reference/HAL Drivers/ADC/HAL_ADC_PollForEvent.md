---
tags: [reference, function, hal, module-adc]
status: stub
gen: 1693ffb65b51
---
# HAL_ADC_PollForEvent

**Poll for ADC event.**

```c
HAL_StatusTypeDef HAL_ADC_PollForEvent(ADC_HandleTypeDef *hadc, uint32_t EventType, uint32_t Timeout);
```

## Parameters
- `hadc`: ADC handle
- `EventType`: the ADC event type. This parameter can be one of the following values: ADC_EOSMP_EVENT ADC End of Sampling event ADC_AWD1_EVENT ADC Analog watchdog 1 event (main analog watchdog, present on all STM32 series) ADC_AWD2_EVENT ADC Analog watchdog 2 event (additional analog watchdog, not present on all STM32 series) ADC_AWD3_EVENT ADC Analog watchdog 3 event (additional analog watchdog, not present on all STM32 series) ADC_OVR_EVENT ADC Overrun event ADC_JQOVF_EVENT ADC Injected context queue overflow event
- `Timeout`: Timeout value in millisecond.

## Returns
HAL status

## Notes from ST
- The relevant flag is cleared if found to be set, except for ADC_FLAG_OVR. Indeed, the latter is reset only if hadc->Init.Overrun field is set to ADC_OVR_DATA_OVERWRITTEN. Otherwise, data register may be potentially overwritten by a new converted data as soon as OVR is cleared. To reset OVR flag once the preserved data is retrieved, the user can resort to macro __HAL_ADC_CLEAR_FLAG(hadc, ADC_FLAG_OVR);

## Related
- [[HAL ADC Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_hal_adc.c`
