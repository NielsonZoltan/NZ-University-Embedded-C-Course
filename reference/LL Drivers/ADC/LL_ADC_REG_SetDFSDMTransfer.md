---
tags: [reference, function, ll, module-adc]
status: stub
gen: afaef2f1e67d
---
# LL_ADC_REG_SetDFSDMTransfer

**Set ADC group regular conversion data transfer to DFSDM.**

```c
void LL_ADC_REG_SetDFSDMTransfer(ADC_TypeDef *ADCx, uint32_t DFSDMTransfer);
```

## Parameters
- `ADCx`: ADC instance
- `DFSDMTransfer`: This parameter can be one of the following values: LL_ADC_REG_DFSDM_TRANSFER_NONE LL_ADC_REG_DFSDM_TRANSFER_ENABLE

## Returns
None

## Notes from ST
- DFSDM transfer cannot be used if DMA transfer is enabled.
- To configure DFSDM source address (peripheral address), use the same function as for DMA transfer: function @ref LL_ADC_DMA_GetRegAddr().
- On this STM32 series, setting of this feature is conditioned to ADC state: ADC must be disabled or enabled without conversion on going on either groups regular or injected.

## Related
- [[LL ADC Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_ll_adc.h`
