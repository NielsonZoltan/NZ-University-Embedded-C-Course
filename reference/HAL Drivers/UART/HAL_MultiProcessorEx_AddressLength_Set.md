---
tags: [reference, function, hal, module-uart]
status: stub
gen: 586ff09067ba
---
# HAL_MultiProcessorEx_AddressLength_Set

**By default in multiprocessor mode, when the wake up method is set to address mark, the UART handles only 4-bit long addresses detection; this API allows to enable longer addresses detection (6-, 7- or 8-bit long).**

```c
HAL_StatusTypeDef HAL_MultiProcessorEx_AddressLength_Set(UART_HandleTypeDef *huart, uint32_t AddressLength);
```

## Parameters
- `huart`: UART handle.
- `AddressLength`: This parameter can be one of the following values: UART_ADDRESS_DETECT_4B 4-bit long address UART_ADDRESS_DETECT_7B 6-, 7- or 8-bit long address

## Returns
HAL status

## Notes from ST
- Addresses detection lengths are: 6-bit address detection in 7-bit data mode, 7-bit address detection in 8-bit data mode, 8-bit address detection in 9-bit data mode.

## Related
- [[HAL UART Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_hal_uart_ex.c`
