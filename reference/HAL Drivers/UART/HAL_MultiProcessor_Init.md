---
tags: [reference, function, hal, module-uart]
status: stub
gen: b331bbc9445c
---
# HAL_MultiProcessor_Init

**Initialize the multiprocessor mode according to the specified parameters in the UART_InitTypeDef and initialize the associated handle.**

```c
HAL_StatusTypeDef HAL_MultiProcessor_Init(UART_HandleTypeDef *huart, uint8_t Address, uint32_t WakeUpMethod);
```

## Parameters
- `huart`: UART handle.
- `Address`: UART node address (4-, 6-, 7- or 8-bit long).
- `WakeUpMethod`: Specifies the UART wakeup method. This parameter can be one of the following values: UART_WAKEUPMETHOD_IDLELINE WakeUp by an idle line detection UART_WAKEUPMETHOD_ADDRESSMARK WakeUp by an address mark

## Returns
HAL status

## Notes from ST
- If the user resorts to idle line detection wake up, the Address parameter is useless and ignored by the initialization function.
- If the user resorts to address mark wake up, the address length detection is configured by default to 4 bits only. For the UART to be able to manage 6-, 7- or 8-bit long addresses detection, the API HAL_MultiProcessorEx_AddressLength_Set() must be called after HAL_MultiProcessor_Init().

## Related
- [[HAL UART Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_hal_uart.c`
