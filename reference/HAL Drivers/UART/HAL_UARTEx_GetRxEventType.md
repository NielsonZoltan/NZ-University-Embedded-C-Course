---
tags: [reference, function, hal, module-uart]
status: stub
gen: 57396cc318d2
---
# HAL_UARTEx_GetRxEventType

**Provide Rx Event type that has lead to RxEvent callback execution.**

```c
HAL_UART_RxEventTypeTypeDef HAL_UARTEx_GetRxEventType(const UART_HandleTypeDef *huart);
```

## Parameters
- `huart`: UART handle.

## Returns
Rx Event Type (return vale will be a value of @ref UART_RxEvent_Type_Values)

## Notes from ST
- When HAL_UARTEx_ReceiveToIdle_IT() or HAL_UARTEx_ReceiveToIdle_DMA() API are called, progress of reception process is provided to application through calls of Rx Event callback (either default one HAL_UARTEx_RxEventCallback() or user registered one). As several types of events could occur (IDLE event, Half Transfer, or Transfer Complete), this function allows to retrieve the Rx Event type that has lead to Rx Event callback execution.
- This function is expected to be called within the user implementation of Rx Event Callback, in order to provide the accurate value.
- In Interrupt Mode: - HAL_UART_RXEVENT_TC : when Reception has been completed (expected nb of data has been received). - HAL_UART_RXEVENT_IDLE : when Idle event occurred prior reception has been completed.
- In DMA Mode: - HAL_UART_RXEVENT_TC : when Reception has been completed (expected nb of data has been received). - HAL_UART_RXEVENT_HT : when half of expected nb of data has been received. - HAL_UART_RXEVENT_IDLE : when Idle event occurred prior reception has been completed.
- In DMA mode, RxEvent callback could be called several times; When DMA is configured in Normal Mode, HT event does not stop Reception process; When DMA is configured in Circular Mode, HT, TC or IDLE events don't stop Reception process;

## Related
- [[HAL UART Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_hal_uart_ex.c`
