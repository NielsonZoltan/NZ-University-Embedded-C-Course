---
tags: [reference, index, hal, module-rng]
status: stub
gen: 628dab2bc0c0
---
# HAL RNG Driver

ST's high-level **HAL** driver for RNG. Source files: `stm32l4xx_hal_rng*.c/.h`.

| Function | What it does |
|---|---|
| [[HAL_RNGEx_GetConfig]] | Get the RNG Configuration and fill parameters in the RNG_ConfigTypeDef. |
| [[HAL_RNGEx_LockConfig]] | RNG current configuration lock. |
| [[HAL_RNGEx_RecoverSeedError]] | RNG sequence to recover from a seed error |
| [[HAL_RNGEx_SetConfig]] | Configure the RNG with the specified parameters in the RNG_ConfigTypeDef. |
| [[HAL_RNG_DeInit]] | DeInitializes the RNG peripheral. |
| [[HAL_RNG_ErrorCallback]] | RNG error callbacks. |
| [[HAL_RNG_GenerateRandomNumber]] | Generates a 32-bit random number. |
| [[HAL_RNG_GenerateRandomNumber_IT]] | Generates a 32-bit random number in interrupt mode. |
| [[HAL_RNG_GetError]] | Return the RNG handle error code. |
| [[HAL_RNG_GetRandomNumber]] | Returns generated random number in polling mode (Obsolete) Use HAL_RNG_GenerateRandomNumber() API instead. |
| [[HAL_RNG_GetRandomNumber_IT]] | Returns a 32-bit random number with interrupt enabled (Obsolete), Use HAL_RNG_GenerateRandomNumber_IT() API instead. |
| [[HAL_RNG_GetState]] | Returns the RNG state. |
| [[HAL_RNG_IRQHandler]] | Handles RNG interrupt request. |
| [[HAL_RNG_Init]] | Initializes the RNG peripheral and creates the associated handle. |
| [[HAL_RNG_MspDeInit]] | DeInitializes the RNG MSP. |
| [[HAL_RNG_MspInit]] | Initializes the RNG MSP. |
| [[HAL_RNG_ReadLastRandomNumber]] | Read latest generated random number. |
| [[HAL_RNG_ReadyDataCallback]] | Data Ready callback in non-blocking mode. |
| [[HAL_RNG_RegisterCallback]] | Register a User RNG Callback To be used instead of the weak predefined callback |
| [[HAL_RNG_RegisterReadyDataCallback]] | Register Data Ready RNG Callback To be used instead of the weak HAL_RNG_ReadyDataCallback() predefined callback |
| [[HAL_RNG_UnRegisterCallback]] | Unregister an RNG Callback RNG callback is redirected to the weak predefined callback |
| [[HAL_RNG_UnRegisterReadyDataCallback]] | UnRegister the Data Ready RNG Callback Data Ready RNG Callback is redirected to the weak HAL_RNG_ReadyDataCallback() predefined callback |

## Related
- [[Random Number Generator]]
- [[HAL vs LL vs CMSIS]]
- [[HAL Drivers Index]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual)
