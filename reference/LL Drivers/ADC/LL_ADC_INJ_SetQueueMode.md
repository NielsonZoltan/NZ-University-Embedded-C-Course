---
tags: [reference, function, ll, module-adc]
status: stub
gen: bbf30af17608
---
# LL_ADC_INJ_SetQueueMode

**Set ADC group injected contexts queue mode.**

```c
void LL_ADC_INJ_SetQueueMode(ADC_TypeDef *ADCx, uint32_t QueueMode);
```

## Parameters
- `ADCx`: ADC instance
- `QueueMode`: This parameter can be one of the following values: LL_ADC_INJ_QUEUE_DISABLE LL_ADC_INJ_QUEUE_2CONTEXTS_LAST_ACTIVE LL_ADC_INJ_QUEUE_2CONTEXTS_END_EMPTY

## Returns
None

## Notes from ST
- A context is a setting of group injected sequencer: - group injected trigger - sequencer length - sequencer ranks If contexts queue is disabled: - only 1 sequence can be configured and is active perpetually. If contexts queue is enabled: - up to 2 contexts can be queued and are checked in and out as a FIFO stack (first-in, first-out). - If a new context is set when queues is full, error is triggered by interruption "Injected Queue Overflow". - Two behaviors are possible when all contexts have been processed: the contexts queue can maintain the last context active perpetually or can be empty and injected group triggers are disabled. - Triggers can be only external (not internal SW start) - Caution: The sequence must be fully configured in one time (one write of register JSQR makes a check-in of a new context into the queue). Therefore functions to set separately injected trigger and sequencer channels cannot be used, register JSQR must be set using function @ref LL_ADC_INJ_ConfigQueueContext().
- This parameter can be modified only when no conversion is on going on either groups regular or injected.
- A modification of the context mode (bit JQDIS) causes the contexts queue to be flushed and the register JSQR is cleared.
- On this STM32 series, setting of this feature is conditioned to ADC state: ADC must be disabled or enabled without conversion on going on either groups regular or injected.

## Registers it touches
- `CFGR` `JQDIS`

## Related
- [[LL ADC Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_ll_adc.h`
