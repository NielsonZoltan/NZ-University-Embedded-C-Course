---
tags: [reference, function, hal, module-smartcard]
status: stub
gen: 1cfe71d0a416
---
# HAL_SMARTCARDEx_DisableReceiverTimeOut

**Disable the SMARTCARD receiver timeout feature.**

```c
HAL_StatusTypeDef HAL_SMARTCARDEx_DisableReceiverTimeOut(SMARTCARD_HandleTypeDef *hsmartcard);
```

## Parameters
- `hsmartcard`: Pointer to a SMARTCARD_HandleTypeDef structure that contains the configuration information for the specified SMARTCARD module.

## Returns
HAL status

## Related
- [[HAL SMARTCARD Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_hal_smartcard_ex.c`
