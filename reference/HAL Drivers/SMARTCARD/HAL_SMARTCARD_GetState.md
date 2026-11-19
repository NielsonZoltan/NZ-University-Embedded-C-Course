---
tags: [reference, function, hal, module-smartcard]
status: stub
gen: 2e01ed1da15c
---
# HAL_SMARTCARD_GetState

**Return the SMARTCARD handle state.**

```c
HAL_SMARTCARD_StateTypeDef HAL_SMARTCARD_GetState(const SMARTCARD_HandleTypeDef *hsmartcard);
```

## Parameters
- `hsmartcard`: Pointer to a SMARTCARD_HandleTypeDef structure that contains the configuration information for the specified SMARTCARD module.

## Returns
SMARTCARD handle state

## Related
- [[HAL SMARTCARD Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_hal_smartcard.c`
