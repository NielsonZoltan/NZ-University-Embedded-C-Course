---
tags: [reference, function, ll, module-adc]
status: stub
gen: 1822d2cbb45a
---
# LL_ADC_REG_GetDMATransfer

**Get ADC group regular conversion data transfer: no transfer or transfer by DMA, and DMA requests mode.**

```c
uint32_t LL_ADC_REG_GetDMATransfer(const ADC_TypeDef *ADCx);
```

## Parameters
- `ADCx`: ADC instance

## Returns
Returned value can be one of the following values:

## Notes from ST
- If transfer by DMA selected, specifies the DMA requests mode: - Limited mode (One shot mode): DMA transfer requests are stopped when number of DMA data transfers (number of ADC conversions) is reached. This ADC mode is intended to be used with DMA mode non-circular. - Unlimited mode: DMA transfer requests are unlimited, whatever number of DMA data transfers (number of ADC conversions). This ADC mode is intended to be used with DMA mode circular.
- If ADC DMA requests mode is set to unlimited and DMA is set to mode non-circular: when DMA transfers size will be reached, DMA will stop transfers of ADC conversions data ADC will raise an overrun error (overrun flag and interruption if enabled).
- For devices with several ADC instances: ADC multimode DMA settings are available using function @ref LL_ADC_GetMultiDMATransfer().
- To configure DMA source address (peripheral address), use function @ref LL_ADC_DMA_GetRegAddr().

## Registers it touches
- `CFGR` `DMACFG`

## Related
- [[LL ADC Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_ll_adc.h`
