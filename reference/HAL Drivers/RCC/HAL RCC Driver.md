---
tags: [reference, index, hal, module-rcc]
status: stub
gen: 99c6c900f3e6
---
# HAL RCC Driver

ST's high-level **HAL** driver for RCC. Source files: `stm32l4xx_hal_rcc*.c/.h`.

| Function | What it does |
|---|---|
| [[HAL_RCCEx_CRSConfig]] | Start automatic synchronization for polling mode |
| [[HAL_RCCEx_CRSGetSynchronizationInfo]] | Return synchronization info |
| [[HAL_RCCEx_CRSSoftwareSynchronizationGenerate]] | Generate the software synchronization event |
| [[HAL_RCCEx_CRSWaitSynchronization]] | Wait for CRS Synchronization status. |
| [[HAL_RCCEx_CRS_ErrorCallback]] | RCCEx Clock Recovery System Error interrupt callback. |
| [[HAL_RCCEx_CRS_ExpectedSyncCallback]] | RCCEx Clock Recovery System Expected SYNC interrupt callback. |
| [[HAL_RCCEx_CRS_IRQHandler]] | Handle the Clock Recovery System interrupt request. |
| [[HAL_RCCEx_CRS_SyncOkCallback]] | RCCEx Clock Recovery System SYNCOK interrupt callback. |
| [[HAL_RCCEx_CRS_SyncWarnCallback]] | RCCEx Clock Recovery System SYNCWARN interrupt callback. |
| [[HAL_RCCEx_DisableLSCO]] | Disable the Low Speed clock output. |
| [[HAL_RCCEx_DisableLSECSS]] | Disable the LSE Clock Security System. |
| [[HAL_RCCEx_DisableMSIPLLMode]] | Disable the PLL-mode of the MSI. |
| [[HAL_RCCEx_DisablePLLSAI1]] | Disable PLLSAI1. |
| [[HAL_RCCEx_DisablePLLSAI2]] | Disable PLLISAI2. |
| [[HAL_RCCEx_EnableLSCO]] | Select the Low Speed clock source to output on LSCO pin (PA2). |
| [[HAL_RCCEx_EnableLSECSS]] | Enable the LSE Clock Security System. |
| [[HAL_RCCEx_EnableLSECSS_IT]] | Enable the LSE Clock Security System Interrupt & corresponding EXTI line. |
| [[HAL_RCCEx_EnableMSIPLLMode]] | Enable the PLL-mode of the MSI. |
| [[HAL_RCCEx_EnablePLLSAI1]] | Enable PLLSAI1. |
| [[HAL_RCCEx_EnablePLLSAI2]] | Enable PLLSAI2. |
| [[HAL_RCCEx_GetPeriphCLKConfig]] | Get the RCC_ClkInitStruct according to the internal RCC configuration registers. |
| [[HAL_RCCEx_GetPeriphCLKFreq]] | Return the peripheral clock frequency for peripherals with clock source from PLLSAIs |
| [[HAL_RCCEx_LSECSS_Callback]] | RCCEx LSE Clock Security System interrupt callback. |
| [[HAL_RCCEx_LSECSS_IRQHandler]] | Handle the RCC LSE Clock Security System interrupt request. |
| [[HAL_RCCEx_OCTOSPIDelayConfig]] | Configure OCTOSPI instances DQS delays. |
| [[HAL_RCCEx_PeriphCLKConfig]] | Initialize the RCC extended peripherals clocks according to the specified parameters in the RCC_PeriphCLKInitTypeDef. |
| [[HAL_RCCEx_StandbyMSIRangeConfig]] | Configure the MSI range after standby mode. |
| [[HAL_RCCEx_WakeUpStopCLKConfig]] | Configure the oscillator clock source for wakeup from Stop and CSS backup clock. |
| [[HAL_RCC_CSSCallback]] | RCC Clock Security System interrupt callback. |
| [[HAL_RCC_ClockConfig]] | Initialize the CPU, AHB and APB busses clocks according to the specified parameters in the RCC_ClkInitStruct. |
| [[HAL_RCC_DeInit]] | Reset the RCC clock configuration to the default reset state. |
| [[HAL_RCC_EnableCSS]] | Enable the Clock Security System. |
| [[HAL_RCC_GetClockConfig]] | Configure the RCC_ClkInitStruct according to the internal RCC configuration registers. |
| [[HAL_RCC_GetHCLKFreq]] | Return the HCLK frequency. |
| [[HAL_RCC_GetOscConfig]] | Configure the RCC_OscInitStruct according to the internal RCC configuration registers. |
| [[HAL_RCC_GetPCLK1Freq]] | Return the PCLK1 frequency. |
| [[HAL_RCC_GetPCLK2Freq]] | Return the PCLK2 frequency. |
| [[HAL_RCC_GetResetSource]] | Get and clear reset flags |
| [[HAL_RCC_GetSysClockFreq]] | Return the SYSCLK frequency. |
| [[HAL_RCC_MCOConfig]] | Select the clock source to output on MCO pin(PA8). |
| [[HAL_RCC_NMI_IRQHandler]] | Handle the RCC Clock Security System interrupt request. |
| [[HAL_RCC_OscConfig]] | Initialize the RCC Oscillators according to the specified parameters in the RCC_OscInitTypeDef. |

## Related
- [[Reset and Clock Control]]
- [[HAL vs LL vs CMSIS]]
- [[HAL Drivers Index]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual)
