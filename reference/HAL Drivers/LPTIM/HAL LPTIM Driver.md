---
tags: [reference, index, hal, module-lptim]
status: stub
gen: 4bae8f343581
---
# HAL LPTIM Driver

ST's high-level **HAL** driver for LPTIM. Source files: `stm32l4xx_hal_lptim*.c/.h`.

| Function | What it does |
|---|---|
| [[HAL_LPTIM_AutoReloadMatchCallback]] | Autoreload match callback in non-blocking mode. |
| [[HAL_LPTIM_AutoReloadWriteCallback]] | Autoreload write callback in non-blocking mode. |
| [[HAL_LPTIM_CompareMatchCallback]] | Compare match callback in non-blocking mode. |
| [[HAL_LPTIM_CompareWriteCallback]] | Compare write callback in non-blocking mode. |
| [[HAL_LPTIM_Counter_Start]] | Start the Counter mode. |
| [[HAL_LPTIM_Counter_Start_IT]] | Start the Counter mode in interrupt mode. |
| [[HAL_LPTIM_Counter_Stop]] | Stop the Counter mode. |
| [[HAL_LPTIM_Counter_Stop_IT]] | Stop the Counter mode in interrupt mode. |
| [[HAL_LPTIM_DeInit]] | DeInitialize the LPTIM peripheral. |
| [[HAL_LPTIM_DirectionDownCallback]] | Direction counter changed from Up to Down callback in non-blocking mode. |
| [[HAL_LPTIM_DirectionUpCallback]] | Direction counter changed from Down to Up callback in non-blocking mode. |
| [[HAL_LPTIM_Encoder_Start]] | Start the Encoder interface. |
| [[HAL_LPTIM_Encoder_Start_IT]] | Start the Encoder interface in interrupt mode. |
| [[HAL_LPTIM_Encoder_Stop]] | Stop the Encoder interface. |
| [[HAL_LPTIM_Encoder_Stop_IT]] | Stop the Encoder interface in interrupt mode. |
| [[HAL_LPTIM_GetState]] | Return the LPTIM handle state. |
| [[HAL_LPTIM_IRQHandler]] | Handle LPTIM interrupt request. |
| [[HAL_LPTIM_Init]] | Initialize the LPTIM according to the specified parameters in the LPTIM_InitTypeDef and initialize the associated handle. |
| [[HAL_LPTIM_MspDeInit]] | DeInitialize LPTIM MSP. |
| [[HAL_LPTIM_MspInit]] | Initialize the LPTIM MSP. |
| [[HAL_LPTIM_OnePulse_Start]] | Start the LPTIM One pulse generation. |
| [[HAL_LPTIM_OnePulse_Start_IT]] | Start the LPTIM One pulse generation in interrupt mode. |
| [[HAL_LPTIM_OnePulse_Stop]] | Stop the LPTIM One pulse generation. |
| [[HAL_LPTIM_OnePulse_Stop_IT]] | Stop the LPTIM One pulse generation in interrupt mode. |
| [[HAL_LPTIM_PWM_Start]] | Start the LPTIM PWM generation. |
| [[HAL_LPTIM_PWM_Start_IT]] | Start the LPTIM PWM generation in interrupt mode. |
| [[HAL_LPTIM_PWM_Stop]] | Stop the LPTIM PWM generation. |
| [[HAL_LPTIM_PWM_Stop_IT]] | Stop the LPTIM PWM generation in interrupt mode. |
| [[HAL_LPTIM_ReadAutoReload]] | Return the current Autoreload (Period) value. |
| [[HAL_LPTIM_ReadCompare]] | Return the current Compare (Pulse) value. |
| [[HAL_LPTIM_ReadCounter]] | Return the current counter value. |
| [[HAL_LPTIM_RegisterCallback]] | Register a User LPTIM callback to be used instead of the weak predefined callback |
| [[HAL_LPTIM_RepCounterWriteCallback]] | Successful APB bus write to repetition counter register callback in non-blocking mode. |
| [[HAL_LPTIM_SetOnce_Start]] | Start the LPTIM in Set once mode. |
| [[HAL_LPTIM_SetOnce_Start_IT]] | Start the LPTIM Set once mode in interrupt mode. |
| [[HAL_LPTIM_SetOnce_Stop]] | Stop the LPTIM Set once mode. |
| [[HAL_LPTIM_SetOnce_Stop_IT]] | Stop the LPTIM Set once mode in interrupt mode. |
| [[HAL_LPTIM_TimeOut_Start]] | Start the Timeout function. |
| [[HAL_LPTIM_TimeOut_Start_IT]] | Start the Timeout function in interrupt mode. |
| [[HAL_LPTIM_TimeOut_Stop]] | Stop the Timeout function. |
| [[HAL_LPTIM_TimeOut_Stop_IT]] | Stop the Timeout function in interrupt mode. |
| [[HAL_LPTIM_TriggerCallback]] | Trigger detected callback in non-blocking mode. |
| [[HAL_LPTIM_UnRegisterCallback]] | Unregister a LPTIM callback LLPTIM callback is redirected to the weak predefined callback |
| [[HAL_LPTIM_UpdateEventCallback]] | Repetition counter underflowed (or contains zero) and LPTIM counter overflowed callback in non-blocking mode. |

## Related
- [[Low-Power Timer]]
- [[HAL vs LL vs CMSIS]]
- [[HAL Drivers Index]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual)
