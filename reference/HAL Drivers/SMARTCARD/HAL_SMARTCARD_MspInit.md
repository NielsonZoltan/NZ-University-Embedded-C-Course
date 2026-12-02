---
tags: [reference, function, hal, module-smartcard]
status: stub
gen: 53eb3ec1c70f
---
# HAL_SMARTCARD_MspInit

**Initialize the SMARTCARD MSP.**

```c
void HAL_SMARTCARD_MspInit(SMARTCARD_HandleTypeDef *hsmartcard);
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
