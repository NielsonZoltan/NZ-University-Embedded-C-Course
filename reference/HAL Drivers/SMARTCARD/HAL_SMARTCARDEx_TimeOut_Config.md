---
tags: [reference, function, hal, module-smartcard]
status: stub
gen: 9e5308cff3c1
---
# HAL_SMARTCARDEx_TimeOut_Config

**Update on the fly the receiver timeout value in RTOR register.**

```c
void HAL_SMARTCARDEx_TimeOut_Config(SMARTCARD_HandleTypeDef *hsmartcard, uint32_t TimeOutValue);
```

## Parameters
- `hsmartcard`: Pointer to a SMARTCARD_HandleTypeDef structure that contains the configuration information for the specified SMARTCARD module.
- `TimeOutValue`: receiver timeout value in number of baud blocks. The timeout value must be less or equal to 0x0FFFFFFFF.

## Returns
None

## Related
- [[HAL SMARTCARD Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_hal_smartcard_ex.c`
