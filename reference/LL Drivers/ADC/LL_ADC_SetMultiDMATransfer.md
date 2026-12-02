---
tags: [reference, function, ll, module-adc]
status: stub
gen: a957dda050a7
---
# LL_ADC_SetMultiDMATransfer

**Set ADC multimode conversion data transfer: no transfer or transfer by DMA.**

```c
void LL_ADC_SetMultiDMATransfer(ADC_Common_TypeDef *ADCxy_COMMON, uint32_t MultiDMATransfer);
```

## Parameters
- `ADCxy_COMMON`: ADC common instance (can be set directly from CMSIS definition or by using helper macro @ref __LL_ADC_COMMON_INSTANCE() )
- `MultiDMATransfer`: This parameter can be one of the following values: LL_ADC_MULTI_REG_DMA_EACH_ADC LL_ADC_MULTI_REG_DMA_LIMIT_RES12_10B LL_ADC_MULTI_REG_DMA_LIMIT_RES8_6B LL_ADC_MULTI_REG_DMA_UNLMT_RES12_10B LL_ADC_MULTI_REG_DMA_UNLMT_RES8_6B

## Returns
None

## Notes from ST
- If ADC multimode transfer by DMA is not selected: each ADC uses its own DMA channel, with its individual DMA transfer settings. If ADC multimode transfer by DMA is selected: One DMA channel is used for both ADC (DMA of ADC master) Specifies the DMA requests mode: - Limited mode (One shot mode): DMA transfer requests are stopped when number of DMA data transfers (number of ADC conversions) is reached. This ADC mode is intended to be used with DMA mode non-circular. - Unlimited mode: DMA transfer requests are unlimited, whatever number of DMA data transfers (number of ADC conversions). This ADC mode is intended to be used with DMA mode circular.
- If ADC DMA requests mode is set to unlimited and DMA is set to mode non-circular: when DMA transfers size will be reached, DMA will stop transfers of ADC conversions data ADC will raise an overrun error (overrun flag and interruption if enabled).
- How to retrieve multimode conversion data: Whatever multimode transfer by DMA setting: using function
- On this STM32 series, setting of this feature is conditioned to ADC state: All ADC instances of the ADC common group must be disabled or enabled without conversion on going on group regular.

## Registers it touches
- `CCR` `DMACFG`

## Related
- [[LL ADC Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_ll_adc.h`
