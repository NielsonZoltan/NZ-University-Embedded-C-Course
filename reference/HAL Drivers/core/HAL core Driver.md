---
tags: [reference, index, hal, module-core]
status: stub
gen: bf5eef3997f7
---
# HAL core Driver

ST's high-level **HAL** driver for the HAL core. Source files: `stm32l4xx_hal_*.c/.h`.

| Function | What it does |
|---|---|
| [[HAL_DBGMCU_DisableDBGSleepMode]] | Disable the Debug Module during SLEEP mode. |
| [[HAL_DBGMCU_DisableDBGStandbyMode]] | Disable the Debug Module during STANDBY mode. |
| [[HAL_DBGMCU_DisableDBGStopMode]] | Disable the Debug Module during STOP0/STOP1/STOP2 modes. |
| [[HAL_DBGMCU_EnableDBGSleepMode]] | Enable the Debug Module during SLEEP mode. |
| [[HAL_DBGMCU_EnableDBGStandbyMode]] | Enable the Debug Module during STANDBY mode. |
| [[HAL_DBGMCU_EnableDBGStopMode]] | Enable the Debug Module during STOP0/STOP1/STOP2 modes. |
| [[HAL_DeInit]] | De-initialize common part of the HAL and stop the source of time base. |
| [[HAL_Delay]] | This function provides minimum delay (in milliseconds) based on variable incremented. |
| [[HAL_GetDEVID]] | Return the device identifier. |
| [[HAL_GetHalVersion]] | Return the HAL revision. |
| [[HAL_GetREVID]] | Return the device revision identifier. |
| [[HAL_GetTick]] | Provide a tick value in millisecond. |
| [[HAL_GetTickFreq]] | Return tick frequency. |
| [[HAL_GetTickPrio]] | This function returns a tick priority. |
| [[HAL_GetUIDw0]] | Return the first word of the unique device identifier (UID based on 96 bits) |
| [[HAL_GetUIDw1]] | Return the second word of the unique device identifier (UID based on 96 bits) |
| [[HAL_GetUIDw2]] | Return the third word of the unique device identifier (UID based on 96 bits) |
| [[HAL_IncTick]] | This function is called to increment a global variable "uwTick" used as application time base. |
| [[HAL_Init]] | Configure the Flash prefetch, the Instruction and Data caches, the time base source, NVIC and any required global low level hardware by calling the HAL_MspInit() callback function to be optionally defined in user file stm32l4xx_hal_msp.c. |
| [[HAL_InitTick]] | This function configures the source of the time base: The time source is configured to have 1ms time base with a dedicated Tick interrupt priority. |
| [[HAL_MspDeInit]] | DeInitialize the MSP. |
| [[HAL_MspInit]] | Initialize the MSP. |
| [[HAL_ResumeTick]] | Resume Tick increment. |
| [[HAL_SYSCFG_DisableIOAnalogSwitchBooster]] | Disable the I/O analog switch voltage booster |
| [[HAL_SYSCFG_DisableMemorySwappingBank]] | Disable the Internal FLASH Bank Swapping. |
| [[HAL_SYSCFG_DisableVREFBUF]] | Disable the Internal Voltage Reference buffer (VREFBUF). |
| [[HAL_SYSCFG_EnableIOAnalogSwitchBooster]] | Enable the I/O analog switch voltage booster |
| [[HAL_SYSCFG_EnableMemorySwappingBank]] | Enable the Internal FLASH Bank Swapping. |
| [[HAL_SYSCFG_EnableVREFBUF]] | Enable the Internal Voltage Reference buffer (VREFBUF). |
| [[HAL_SYSCFG_SRAM2Erase]] | Start a hardware SRAM2 erase operation. |
| [[HAL_SYSCFG_VREFBUF_HighImpedanceConfig]] | Configure the internal voltage reference buffer high impedance mode. |
| [[HAL_SYSCFG_VREFBUF_TrimmingConfig]] | Tune the Internal Voltage Reference buffer (VREFBUF). |
| [[HAL_SYSCFG_VREFBUF_VoltageScalingConfig]] | Configure the internal voltage reference buffer voltage scale. |
| [[HAL_SetTickFreq]] | Set new tick Freq. |
| [[HAL_SuspendTick]] | Suspend Tick increment. |

## Related
- [[HAL (Hardware Abstraction Layer)]]
- [[HAL vs LL vs CMSIS]]
- [[HAL Drivers Index]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual)
