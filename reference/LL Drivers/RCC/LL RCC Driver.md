---
tags: [reference, index, ll, module-rcc]
status: stub
gen: a7052e25e8f1
---
# LL RCC Driver

ST's thin, register-level **LL** (low-layer) driver for RCC. Source files: `stm32l4xx_ll_rcc*.c/.h`.

| Function | What it does |
|---|---|
| [[LL_RCC_ClearFlag_HSECSS]] | Clear Clock security system interrupt flag |
| [[LL_RCC_ClearFlag_HSERDY]] | Clear HSE ready interrupt flag |
| [[LL_RCC_ClearFlag_HSI48RDY]] | Clear HSI48 ready interrupt flag |
| [[LL_RCC_ClearFlag_HSIRDY]] | Clear HSI ready interrupt flag |
| [[LL_RCC_ClearFlag_LSECSS]] | Clear LSE Clock security system interrupt flag |
| [[LL_RCC_ClearFlag_LSERDY]] | Clear LSE ready interrupt flag |
| [[LL_RCC_ClearFlag_LSIRDY]] | Clear LSI ready interrupt flag |
| [[LL_RCC_ClearFlag_MSIRDY]] | Clear MSI ready interrupt flag |
| [[LL_RCC_ClearFlag_PLLRDY]] | Clear PLL ready interrupt flag |
| [[LL_RCC_ClearFlag_PLLSAI1RDY]] | Clear PLLSAI1 ready interrupt flag |
| [[LL_RCC_ClearFlag_PLLSAI2RDY]] | Clear PLLSAI1 ready interrupt flag |
| [[LL_RCC_ClearResetFlags]] | Set RMVF bit to clear the reset flags. |
| [[LL_RCC_ConfigMCO]] | Configure MCOx |
| [[LL_RCC_DeInit]] | Reset the RCC clock configuration to the default reset state. |
| [[LL_RCC_DisableIT_HSERDY]] | Disable HSE ready interrupt |
| [[LL_RCC_DisableIT_HSI48RDY]] | Disable HSI48 ready interrupt |
| [[LL_RCC_DisableIT_HSIRDY]] | Disable HSI ready interrupt |
| [[LL_RCC_DisableIT_LSECSS]] | Disable LSE clock security system interrupt |
| [[LL_RCC_DisableIT_LSERDY]] | Disable LSE ready interrupt |
| [[LL_RCC_DisableIT_LSIRDY]] | Disable LSI ready interrupt |
| [[LL_RCC_DisableIT_MSIRDY]] | Disable MSI ready interrupt |
| [[LL_RCC_DisableIT_PLLRDY]] | Disable PLL ready interrupt |
| [[LL_RCC_DisableIT_PLLSAI1RDY]] | Disable PLLSAI1 ready interrupt |
| [[LL_RCC_DisableIT_PLLSAI2RDY]] | Disable PLLSAI2 ready interrupt |
| [[LL_RCC_DisableRTC]] | Disable RTC |
| [[LL_RCC_EnableIT_HSERDY]] | Enable HSE ready interrupt |
| [[LL_RCC_EnableIT_HSI48RDY]] | Enable HSI48 ready interrupt |
| [[LL_RCC_EnableIT_HSIRDY]] | Enable HSI ready interrupt |
| [[LL_RCC_EnableIT_LSECSS]] | Enable LSE clock security system interrupt |
| [[LL_RCC_EnableIT_LSERDY]] | Enable LSE ready interrupt |
| [[LL_RCC_EnableIT_LSIRDY]] | Enable LSI ready interrupt |
| [[LL_RCC_EnableIT_MSIRDY]] | Enable MSI ready interrupt |
| [[LL_RCC_EnableIT_PLLRDY]] | Enable PLL ready interrupt |
| [[LL_RCC_EnableIT_PLLSAI1RDY]] | Enable PLLSAI1 ready interrupt |
| [[LL_RCC_EnableIT_PLLSAI2RDY]] | Enable PLLSAI2 ready interrupt |
| [[LL_RCC_EnableRTC]] | Enable RTC |
| [[LL_RCC_ForceBackupDomainReset]] | Force the Backup domain reset |
| [[LL_RCC_GetADCClockFreq]] | Return ADCx clock frequency |
| [[LL_RCC_GetADCClockSource]] | Get ADCx clock source |
| [[LL_RCC_GetAHBPrescaler]] | Get AHB prescaler |
| [[LL_RCC_GetAPB1Prescaler]] | Get APB1 prescaler |
| [[LL_RCC_GetAPB2Prescaler]] | Get APB2 prescaler |
| [[LL_RCC_GetClkAfterWakeFromStop]] | Get Clock After Wake-Up From Stop mode |
| [[LL_RCC_GetDFSDMAudioClockFreq]] | Return DFSDMx Audio clock frequency |
| [[LL_RCC_GetDFSDMAudioClockSource]] | Get DFSDM Audio Clock Source |
| [[LL_RCC_GetDFSDMClockFreq]] | Return DFSDMx clock frequency |
| [[LL_RCC_GetDFSDMClockSource]] | Get DFSDMx Kernel clock source |
| [[LL_RCC_GetDSIClockFreq]] | Return DSI clock frequency |
| [[LL_RCC_GetDSIClockSource]] | Get DSI Clock Source |
| [[LL_RCC_GetI2CClockFreq]] | Return I2Cx clock frequency |
| [[LL_RCC_GetI2CClockSource]] | Get I2Cx clock source |
| [[LL_RCC_GetLPTIMClockFreq]] | Return LPTIMx clock frequency |
| [[LL_RCC_GetLPTIMClockSource]] | Get LPTIMx clock source |
| [[LL_RCC_GetLPUARTClockFreq]] | Return LPUARTx clock frequency |
| [[LL_RCC_GetLPUARTClockSource]] | Get LPUARTx clock source |
| [[LL_RCC_GetLTDCClockFreq]] | Return LTDC clock frequency |
| [[LL_RCC_GetLTDCClockSource]] | Get LTDC Clock Source |
| [[LL_RCC_GetOCTOSPIClockFreq]] | Return OCTOSPI clock frequency |
| [[LL_RCC_GetOCTOSPIClockSource]] | Get OCTOSPI clock source |
| [[LL_RCC_GetRNGClockFreq]] | Return RNGx clock frequency |
| [[LL_RCC_GetRNGClockSource]] | Get RNGx clock source |
| [[LL_RCC_GetRTCClockSource]] | Get RTC Clock Source |
| [[LL_RCC_GetSAIClockFreq]] | Return SAIx clock frequency |
| [[LL_RCC_GetSAIClockSource]] | Get SAIx clock source |
| [[LL_RCC_GetSDMMCClockFreq]] | Return SDMMCx clock frequency |
| [[LL_RCC_GetSDMMCClockSource]] | Get SDMMCx clock source |
| [[LL_RCC_GetSDMMCKernelClockFreq]] | Return SDMMCx kernel clock frequency |
| [[LL_RCC_GetSDMMCKernelClockSource]] | Get SDMMCx kernel clock source |
| [[LL_RCC_GetSWPMIClockFreq]] | Return SWPMIx clock frequency |
| [[LL_RCC_GetSWPMIClockSource]] | Get SWPMIx clock source |
| [[LL_RCC_GetSysClkSource]] | Get the system clock source |
| [[LL_RCC_GetSystemClocksFreq]] | Return the frequencies of different on chip clocks; System, AHB, APB1 and APB2 buses clocks |
| [[LL_RCC_GetUARTClockFreq]] | Return UARTx clock frequency |
| [[LL_RCC_GetUARTClockSource]] | Get UARTx clock source |
| [[LL_RCC_GetUSARTClockFreq]] | Return USARTx clock frequency |
| [[LL_RCC_GetUSARTClockSource]] | Get USARTx clock source |
| [[LL_RCC_GetUSBClockFreq]] | Return USBx clock frequency |
| [[LL_RCC_GetUSBClockSource]] | Get USBx clock source |
| [[LL_RCC_HSE_Disable]] | Disable HSE crystal oscillator (HSE ON) |
| [[LL_RCC_HSE_DisableBypass]] | Disable HSE external oscillator (HSE Bypass) |
| [[LL_RCC_HSE_Enable]] | Enable HSE crystal oscillator (HSE ON) |
| [[LL_RCC_HSE_EnableBypass]] | Enable HSE external oscillator (HSE Bypass) |
| [[LL_RCC_HSE_EnableCSS]] | Enable the Clock Security System. |
| [[LL_RCC_HSE_IsReady]] | Check if HSE oscillator Ready |
| [[LL_RCC_HSI48_Disable]] | Disable HSI48 |
| [[LL_RCC_HSI48_Enable]] | Enable HSI48 |
| [[LL_RCC_HSI48_GetCalibration]] | Get HSI48 Calibration value |
| [[LL_RCC_HSI48_IsReady]] | Check if HSI48 oscillator Ready |
| [[LL_RCC_HSI_Disable]] | Disable HSI oscillator |
| [[LL_RCC_HSI_DisableAutoFromStop]] | Disable HSI Automatic from stop mode |
| [[LL_RCC_HSI_DisableInStopMode]] | Disable HSI in stop mode |
| [[LL_RCC_HSI_Enable]] | Enable HSI oscillator |
| [[LL_RCC_HSI_EnableAutoFromStop]] | Enable HSI Automatic from stop mode |
| [[LL_RCC_HSI_EnableInStopMode]] | Enable HSI even in stop mode |
| [[LL_RCC_HSI_GetCalibTrimming]] | Get HSI Calibration trimming |
| [[LL_RCC_HSI_GetCalibration]] | Get HSI Calibration value |
| [[LL_RCC_HSI_IsEnabledInStopMode]] | Check if HSI is enabled in stop mode |
| [[LL_RCC_HSI_IsReady]] | Check if HSI clock is ready |
| [[LL_RCC_HSI_SetCalibTrimming]] | Set HSI Calibration trimming |
| [[LL_RCC_IsActiveFlag_BORRST]] | Check if RCC flag BOR reset is set or not. |
| [[LL_RCC_IsActiveFlag_FWRST]] | Check if RCC flag FW reset is set or not. |
| [[LL_RCC_IsActiveFlag_HSECSS]] | Check if Clock security system interrupt occurred or not |
| [[LL_RCC_IsActiveFlag_HSERDY]] | Check if HSE ready interrupt occurred or not |
| [[LL_RCC_IsActiveFlag_HSI48RDY]] | Check if HSI48 ready interrupt occurred or not |
| [[LL_RCC_IsActiveFlag_HSIRDY]] | Check if HSI ready interrupt occurred or not |
| [[LL_RCC_IsActiveFlag_IWDGRST]] | Check if RCC flag Independent Watchdog reset is set or not. |
| [[LL_RCC_IsActiveFlag_LPWRRST]] | Check if RCC flag Low Power reset is set or not. |
| [[LL_RCC_IsActiveFlag_LSECSS]] | Check if LSE Clock security system interrupt occurred or not |
| [[LL_RCC_IsActiveFlag_LSERDY]] | Check if LSE ready interrupt occurred or not |
| [[LL_RCC_IsActiveFlag_LSIRDY]] | Check if LSI ready interrupt occurred or not |
| [[LL_RCC_IsActiveFlag_MSIRDY]] | Check if MSI ready interrupt occurred or not |
| [[LL_RCC_IsActiveFlag_OBLRST]] | Check if RCC flag is set or not. |
| [[LL_RCC_IsActiveFlag_PINRST]] | Check if RCC flag Pin reset is set or not. |
| [[LL_RCC_IsActiveFlag_PLLRDY]] | Check if PLL ready interrupt occurred or not |
| [[LL_RCC_IsActiveFlag_PLLSAI1RDY]] | Check if PLLSAI1 ready interrupt occurred or not |
| [[LL_RCC_IsActiveFlag_PLLSAI2RDY]] | Check if PLLSAI1 ready interrupt occurred or not |
| [[LL_RCC_IsActiveFlag_SFTRST]] | Check if RCC flag Software reset is set or not. |
| [[LL_RCC_IsActiveFlag_WWDGRST]] | Check if RCC flag Window Watchdog reset is set or not. |
| [[LL_RCC_IsEnabledIT_HSERDY]] | Checks if HSE ready interrupt source is enabled or disabled. |
| [[LL_RCC_IsEnabledIT_HSI48RDY]] | Checks if HSI48 ready interrupt source is enabled or disabled. |
| [[LL_RCC_IsEnabledIT_HSIRDY]] | Checks if HSI ready interrupt source is enabled or disabled. |
| [[LL_RCC_IsEnabledIT_LSECSS]] | Checks if LSECSS interrupt source is enabled or disabled. |
| [[LL_RCC_IsEnabledIT_LSERDY]] | Checks if LSE ready interrupt source is enabled or disabled. |
| [[LL_RCC_IsEnabledIT_LSIRDY]] | Checks if LSI ready interrupt source is enabled or disabled. |
| [[LL_RCC_IsEnabledIT_MSIRDY]] | Checks if MSI ready interrupt source is enabled or disabled. |
| [[LL_RCC_IsEnabledIT_PLLRDY]] | Checks if PLL ready interrupt source is enabled or disabled. |
| [[LL_RCC_IsEnabledIT_PLLSAI1RDY]] | Checks if PLLSAI1 ready interrupt source is enabled or disabled. |
| [[LL_RCC_IsEnabledIT_PLLSAI2RDY]] | Checks if PLLSAI2 ready interrupt source is enabled or disabled. |
| [[LL_RCC_IsEnabledRTC]] | Check if RTC has been enabled or not |
| [[LL_RCC_LSCO_Disable]] | Disable Low speed clock |
| [[LL_RCC_LSCO_Enable]] | Enable Low speed clock |
| [[LL_RCC_LSCO_GetSource]] | Get Low speed clock selection |
| [[LL_RCC_LSCO_SetSource]] | Configure Low speed clock selection |
| [[LL_RCC_LSE_Disable]] | Disable Low Speed External (LSE) crystal. |
| [[LL_RCC_LSE_DisableBypass]] | Disable external clock source (LSE bypass). |
| [[LL_RCC_LSE_DisableCSS]] | Disable Clock security system on LSE. |
| [[LL_RCC_LSE_DisablePropagation]] | Disable LSE oscillator propagation |
| [[LL_RCC_LSE_Enable]] | Enable Low Speed External (LSE) crystal. |
| [[LL_RCC_LSE_EnableBypass]] | Enable external clock source (LSE bypass). |
| [[LL_RCC_LSE_EnableCSS]] | Enable Clock security system on LSE. |
| [[LL_RCC_LSE_EnablePropagation]] | Enable LSE oscillator propagation |
| [[LL_RCC_LSE_GetDriveCapability]] | Get LSE oscillator drive capability |
| [[LL_RCC_LSE_IsCSSDetected]] | Check if CSS on LSE failure Detection |
| [[LL_RCC_LSE_IsPropagationEnabled]] | Check if LSE oscillator propagation is enabled |
| [[LL_RCC_LSE_IsReady]] | Check if LSE oscillator Ready |
| [[LL_RCC_LSE_SetDriveCapability]] | Set LSE oscillator drive capability |
| [[LL_RCC_LSI_Disable]] | Disable LSI Oscillator |
| [[LL_RCC_LSI_Enable]] | Enable LSI Oscillator |
| [[LL_RCC_LSI_GetPrediv]] | Get LSI division factor |
| [[LL_RCC_LSI_IsReady]] | Check if LSI is Ready |
| [[LL_RCC_LSI_SetPrediv]] | Set LSI division factor |
| [[LL_RCC_MSI_Disable]] | Disable MSI oscillator |
| [[LL_RCC_MSI_DisablePLLMode]] | Disable MSI-PLL mode |
| [[LL_RCC_MSI_Enable]] | Enable MSI oscillator |
| [[LL_RCC_MSI_EnablePLLMode]] | Enable MSI PLL-mode (Hardware auto calibration with LSE) |
| [[LL_RCC_MSI_EnableRangeSelection]] | Enable MSI clock range selection with MSIRANGE register |
| [[LL_RCC_MSI_GetCalibTrimming]] | Get MSI Calibration trimming |
| [[LL_RCC_MSI_GetCalibration]] | Get MSI Calibration value |
| [[LL_RCC_MSI_GetRange]] | Get the Internal Multi Speed oscillator (MSI) clock range in run mode. |
| [[LL_RCC_MSI_GetRangeAfterStandby]] | Get MSI range used after standby |
| [[LL_RCC_MSI_IsEnabledRangeSelect]] | Check if MSI clock range is selected with MSIRANGE register |
| [[LL_RCC_MSI_IsReady]] | Check if MSI oscillator Ready |
| [[LL_RCC_MSI_SetCalibTrimming]] | Set MSI Calibration trimming |
| [[LL_RCC_MSI_SetRange]] | Configure the Internal Multi Speed oscillator (MSI) clock range in run mode. |
| [[LL_RCC_MSI_SetRangeAfterStandby]] | Configure MSI range used after standby |
| [[LL_RCC_OCTOSPI1_DelayConfig]] | Configure OCTOSPI1 DQS delay |
| [[LL_RCC_OCTOSPI2_DelayConfig]] | Configure OCTOSPI2 DQS delay |
| [[LL_RCC_PLLSAI1_ConfigDomain_48M]] | Configure PLLSAI1 used for 48Mhz domain clock |
| [[LL_RCC_PLLSAI1_ConfigDomain_ADC]] | Configure PLLSAI1 used for ADC domain clock |
| [[LL_RCC_PLLSAI1_ConfigDomain_SAI]] | Configure PLLSAI1 used for SAI domain clock |
| [[LL_RCC_PLLSAI1_Disable]] | Disable PLLSAI1 |
| [[LL_RCC_PLLSAI1_DisableDomain_48M]] | Disable PLLSAI1 output mapped on 48MHz domain clock |
| [[LL_RCC_PLLSAI1_DisableDomain_ADC]] | Disable PLLSAI1 output mapped on ADC domain clock |
| [[LL_RCC_PLLSAI1_DisableDomain_SAI]] | Disable PLLSAI1 output mapped on SAI domain clock |
| [[LL_RCC_PLLSAI1_Enable]] | Enable PLLSAI1 |
| [[LL_RCC_PLLSAI1_EnableDomain_48M]] | Enable PLLSAI1 output mapped on 48MHz domain clock |
| [[LL_RCC_PLLSAI1_EnableDomain_ADC]] | Enable PLLSAI1 output mapped on ADC domain clock |
| [[LL_RCC_PLLSAI1_EnableDomain_SAI]] | Enable PLLSAI1 output mapped on SAI domain clock |
| [[LL_RCC_PLLSAI1_GetDivider]] | Get Division factor for the PLLSAI1 |
| [[LL_RCC_PLLSAI1_GetN]] | Get SAI1PLL multiplication factor for VCO |
| [[LL_RCC_PLLSAI1_GetP]] | Get SAI1PLL division factor for PLLSAI1P |
| [[LL_RCC_PLLSAI1_GetQ]] | Get SAI1PLL division factor for PLLSAI1Q |
| [[LL_RCC_PLLSAI1_GetR]] | Get PLLSAI1 division factor for PLLSAIR |
| [[LL_RCC_PLLSAI1_IsEnabledDomain_48M]] | Check if PLLSAI1 output mapped on SAI domain clock is enabled |
| [[LL_RCC_PLLSAI1_IsEnabledDomain_ADC]] | Check if PLLSAI1 output mapped on ADC domain clock is enabled |
| [[LL_RCC_PLLSAI1_IsEnabledDomain_SAI]] | Check if PLLSAI1 output mapped on SAI domain clock is enabled |
| [[LL_RCC_PLLSAI1_IsReady]] | Check if PLLSAI1 Ready |
| [[LL_RCC_PLLSAI2_ConfigDomain_ADC]] | Configure PLLSAI2 used for ADC domain clock |
| [[LL_RCC_PLLSAI2_ConfigDomain_DSI]] | Configure PLLSAI2 used for DSI domain clock |
| [[LL_RCC_PLLSAI2_ConfigDomain_LTDC]] | Configure PLLSAI2 used for LTDC domain clock |
| [[LL_RCC_PLLSAI2_ConfigDomain_SAI]] | Configure PLLSAI2 used for SAI domain clock |
| [[LL_RCC_PLLSAI2_Disable]] | Disable PLLSAI2 |
| [[LL_RCC_PLLSAI2_DisableDomain_ADC]] | Disable PLLSAI2 output mapped on ADC domain clock |
| [[LL_RCC_PLLSAI2_DisableDomain_DSI]] | Disable PLLSAI2 output mapped on DSI domain clock |
| [[LL_RCC_PLLSAI2_DisableDomain_LTDC]] | Disable PLLSAI2 output mapped on LTDC domain clock |
| [[LL_RCC_PLLSAI2_DisableDomain_SAI]] | Disable PLLSAI2 output mapped on SAI domain clock |
| [[LL_RCC_PLLSAI2_Enable]] | Enable PLLSAI2 |
| [[LL_RCC_PLLSAI2_EnableDomain_ADC]] | Enable PLLSAI2 output mapped on ADC domain clock |
| [[LL_RCC_PLLSAI2_EnableDomain_DSI]] | Enable PLLSAI2 output mapped on DSI domain clock |
| [[LL_RCC_PLLSAI2_EnableDomain_LTDC]] | Enable PLLSAI2 output mapped on LTDC domain clock |
| [[LL_RCC_PLLSAI2_EnableDomain_SAI]] | Enable PLLSAI2 output mapped on SAI domain clock |
| [[LL_RCC_PLLSAI2_GetDIVR]] | Get PLLSAI2 division factor for PLLSAI2DIVR |
| [[LL_RCC_PLLSAI2_GetDivider]] | Get Division factor for the PLLSAI2 |
| [[LL_RCC_PLLSAI2_GetN]] | Get SAI2PLL multiplication factor for VCO |
| [[LL_RCC_PLLSAI2_GetP]] | Get SAI2PLL division factor for PLLSAI2P |
| [[LL_RCC_PLLSAI2_GetQ]] | Get division factor for PLLSAI2Q |
| [[LL_RCC_PLLSAI2_GetR]] | Get SAI2PLL division factor for PLLSAI2R |
| [[LL_RCC_PLLSAI2_IsEnabledDomain_ADC]] | Check if PLLSAI2 output mapped on ADC domain clock is enabled |
| [[LL_RCC_PLLSAI2_IsEnabledDomain_DSI]] | Check if PLLSAI2 output mapped on DSI domain clock is enabled |
| [[LL_RCC_PLLSAI2_IsEnabledDomain_LTDC]] | Check if PLLSAI2 output mapped on LTDC domain clock is enabled |
| [[LL_RCC_PLLSAI2_IsEnabledDomain_SAI]] | Check if PLLSAI2 output mapped on SAI domain clock is enabled |
| [[LL_RCC_PLLSAI2_IsReady]] | Check if PLLSAI2 Ready |
| [[LL_RCC_PLL_ConfigDomain_48M]] | Configure PLL used for 48Mhz domain clock |
| [[LL_RCC_PLL_ConfigDomain_SYS]] | Configure PLL used for SYSCLK Domain |
| [[LL_RCC_PLL_Disable]] | Disable PLL |
| [[LL_RCC_PLL_DisableDomain_48M]] | Disable PLL output mapped on 48MHz domain clock |
| [[LL_RCC_PLL_DisableDomain_SAI]] | Disable PLL output mapped on SAI domain clock |
| [[LL_RCC_PLL_DisableDomain_SYS]] | Disable PLL output mapped on SYSCLK domain |
| [[LL_RCC_PLL_Enable]] | Enable PLL |
| [[LL_RCC_PLL_EnableDomain_48M]] | Enable PLL output mapped on 48MHz domain clock |
| [[LL_RCC_PLL_EnableDomain_SAI]] | Enable PLL output mapped on SAI domain clock |
| [[LL_RCC_PLL_EnableDomain_SYS]] | Enable PLL output mapped on SYSCLK domain |
| [[LL_RCC_PLL_GetDivider]] | Get Division factor for the main PLL and other PLL |
| [[LL_RCC_PLL_GetMainSource]] | Get the oscillator used as PLL clock source. |
| [[LL_RCC_PLL_GetN]] | Get Main PLL multiplication factor for VCO |
| [[LL_RCC_PLL_GetP]] | Get Main PLL division factor for PLLP |
| [[LL_RCC_PLL_GetQ]] | Get Main PLL division factor for PLLQ |
| [[LL_RCC_PLL_GetR]] | Get Main PLL division factor for PLLR |
| [[LL_RCC_PLL_IsEnabledDomain_48M]] | Check if PLL output mapped on 48MHz domain clock is enabled |
| [[LL_RCC_PLL_IsEnabledDomain_SAI]] | Check if PLL output mapped on SAI domain clock is enabled |
| [[LL_RCC_PLL_IsEnabledDomain_SYS]] | Check if PLL output mapped on SYSCLK domain clock is enabled |
| [[LL_RCC_PLL_IsReady]] | Check if PLL Ready |
| [[LL_RCC_PLL_SetMainSource]] | Configure PLL clock source |
| [[LL_RCC_ReleaseBackupDomainReset]] | Release the Backup domain reset |
| [[LL_RCC_SetADCClockSource]] | Configure ADC clock source |
| [[LL_RCC_SetAHBPrescaler]] | Set AHB prescaler |
| [[LL_RCC_SetAPB1Prescaler]] | Set APB1 prescaler |
| [[LL_RCC_SetAPB2Prescaler]] | Set APB2 prescaler |
| [[LL_RCC_SetClkAfterWakeFromStop]] | Set Clock After Wake-Up From Stop mode |
| [[LL_RCC_SetDFSDMAudioClockSource]] | Configure DFSDM Audio clock source |
| [[LL_RCC_SetDFSDMClockSource]] | Configure DFSDM Kernel clock source |
| [[LL_RCC_SetDSIClockSource]] | Configure DSI clock source |
| [[LL_RCC_SetI2CClockSource]] | Configure I2Cx clock source |
| [[LL_RCC_SetLPTIMClockSource]] | Configure LPTIMx clock source |
| [[LL_RCC_SetLPUARTClockSource]] | Configure LPUART1x clock source |
| [[LL_RCC_SetLTDCClockSource]] | Configure LTDC Clock Source |
| [[LL_RCC_SetOCTOSPIClockSource]] | Configure OCTOSPI clock source |
| [[LL_RCC_SetRNGClockSource]] | Configure RNG clock source |
| [[LL_RCC_SetRTCClockSource]] | Set RTC Clock Source |
| [[LL_RCC_SetSAIClockSource]] | Configure SAIx clock source |
| [[LL_RCC_SetSDMMCClockSource]] | Configure SDMMC1 clock source |
| [[LL_RCC_SetSDMMCKernelClockSource]] | Configure SDMMC1 kernel clock source |
| [[LL_RCC_SetSWPMIClockSource]] | Configure SWPMI clock source |
| [[LL_RCC_SetSysClkSource]] | Configure the system clock source |
| [[LL_RCC_SetUARTClockSource]] | Configure UARTx clock source |
| [[LL_RCC_SetUSARTClockSource]] | Configure USARTx clock source |
| [[LL_RCC_SetUSBClockSource]] | Configure USB clock source |

## Related
- [[Reset and Clock Control]]
- [[HAL vs LL vs CMSIS]]
- [[LL Drivers Index]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual)
