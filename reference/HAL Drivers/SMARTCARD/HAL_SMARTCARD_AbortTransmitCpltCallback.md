---
tags: [reference, function, hal, module-smartcard]
status: stub
gen: e3b916f0201e
---
# HAL_SMARTCARD_AbortTransmitCpltCallback

**SMARTCARD Abort Complete callback.**

```c
void HAL_SMARTCARD_AbortTransmitCpltCallback(SMARTCARD_HandleTypeDef *hsmartcard);
```

## Parameters
- `hsmartcard`: Pointer to a SMARTCARD_HandleTypeDef structure that contains the configuration information for the specified SMARTCARD module.

## Returns
None

## Related
- [[HAL SMARTCARD Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_hal_smartcard.c`
