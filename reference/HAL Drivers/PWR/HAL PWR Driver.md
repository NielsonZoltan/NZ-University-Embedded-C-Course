---
tags: [reference, index, hal, module-pwr]
status: stub
gen: 978fdb87b598
---
# HAL PWR Driver

ST's high-level **HAL** driver for PWR. Source files: `stm32l4xx_hal_pwr*.c/.h`.

| Function | What it does |
|---|---|
| [[HAL_PWREx_ConfigPVM]] | Configure the Peripheral Voltage Monitoring (PVM). |
| [[HAL_PWREx_ControlVoltageScaling]] | Configure the main internal regulator output voltage. |
| [[HAL_PWREx_DisableBORPVD_ULP]] | Disable Ultra Low Power BORL, BORH and PVD for STOP2 and Standby modes. |
| [[HAL_PWREx_DisableBatteryCharging]] | Disable battery charging. |
| [[HAL_PWREx_DisableDSIPinsPDActivation]] | Disable pull-down activation on DSI pins. |
| [[HAL_PWREx_DisableExtSMPS_0V95]] | Disable the CFLDO working @ 0.95V |
| [[HAL_PWREx_DisableGPIOPullDown]] | Disable GPIO pull-down state in Standby and Shutdown modes. |
| [[HAL_PWREx_DisableGPIOPullUp]] | Disable GPIO pull-up state in Standby mode and Shutdown modes. |
| [[HAL_PWREx_DisableInternalWakeUpLine]] | Disable Internal Wake-up Line. |
| [[HAL_PWREx_DisableLowPowerRunMode]] | Exit Low-power Run mode. |
| [[HAL_PWREx_DisablePVM1]] | Disable the Power Voltage Monitoring 1: VDDUSB versus 1.2V. |
| [[HAL_PWREx_DisablePVM2]] | Disable the Power Voltage Monitoring 2: VDDIO2 versus 0.9V. |
| [[HAL_PWREx_DisablePVM3]] | Disable the Power Voltage Monitoring 3: VDDA versus 1.62V. |
| [[HAL_PWREx_DisablePVM4]] | Disable the Power Voltage Monitoring 4: VDDA versus 2.2V. |
| [[HAL_PWREx_DisablePullUpPullDownConfig]] | Disable pull-up and pull-down configuration. |
| [[HAL_PWREx_DisableSRAM2ContentRetention]] | Disable SRAM2 content retention in Standby mode. |
| [[HAL_PWREx_DisableSRAM3ContentRetention]] | Disable SRAM3 content retention in Stop 2 mode. |
| [[HAL_PWREx_DisableVddIO2]] | Disable VDDIO2 supply. |
| [[HAL_PWREx_DisableVddUSB]] | Disable VDDUSB supply. |
| [[HAL_PWREx_EnableBORPVD_ULP]] | Enable Ultra Low Power BORL, BORH and PVD for STOP2 and Standby modes. |
| [[HAL_PWREx_EnableBatteryCharging]] | Enable battery charging. When VDD is present, charge the external battery on VBAT through an internal resistor. |
| [[HAL_PWREx_EnableDSIPinsPDActivation]] | Enable pull-down activation on DSI pins. |
| [[HAL_PWREx_EnableExtSMPS_0V95]] | Enable the CFLDO working @ 0.95V. |
| [[HAL_PWREx_EnableGPIOPullDown]] | Enable GPIO pull-down state in Standby and Shutdown modes. |
| [[HAL_PWREx_EnableGPIOPullUp]] | Enable GPIO pull-up state in Standby and Shutdown modes. |
| [[HAL_PWREx_EnableInternalWakeUpLine]] | Enable Internal Wake-up Line. |
| [[HAL_PWREx_EnableLowPowerRunMode]] | Enter Low-power Run mode |
| [[HAL_PWREx_EnablePVM1]] | Enable the Power Voltage Monitoring 1: VDDUSB versus 1.2V. |
| [[HAL_PWREx_EnablePVM2]] | Enable the Power Voltage Monitoring 2: VDDIO2 versus 0.9V. |
| [[HAL_PWREx_EnablePVM3]] | Enable the Power Voltage Monitoring 3: VDDA versus 1.62V. |
| [[HAL_PWREx_EnablePVM4]] | Enable the Power Voltage Monitoring 4: VDDA versus 2.2V. |
| [[HAL_PWREx_EnablePullUpPullDownConfig]] | Enable pull-up and pull-down configuration. |
| [[HAL_PWREx_EnableSRAM2ContentRetention]] | Enable Full SRAM2 content retention in Standby mode. |
| [[HAL_PWREx_EnableSRAM3ContentRetention]] | Enable SRAM3 content retention in Stop 2 mode. |
| [[HAL_PWREx_EnableVddIO2]] | Enable VDDIO2 supply. |
| [[HAL_PWREx_EnableVddUSB]] | Enable VDDUSB supply. |
| [[HAL_PWREx_EnterSHUTDOWNMode]] | Enter Shutdown mode. |
| [[HAL_PWREx_EnterSTOP0Mode]] | Enter Stop 0 mode. |
| [[HAL_PWREx_EnterSTOP1Mode]] | Enter Stop 1 mode. |
| [[HAL_PWREx_EnterSTOP2Mode]] | Enter Stop 2 mode. |
| [[HAL_PWREx_GetVoltageRange]] | Return Voltage Scaling Range. |
| [[HAL_PWREx_PVD_PVM_IRQHandler]] | This function handles the PWR PVD/PVMx interrupt request. |
| [[HAL_PWREx_PVM1Callback]] | PWR PVM1 interrupt callback |
| [[HAL_PWREx_PVM2Callback]] | PWR PVM2 interrupt callback |
| [[HAL_PWREx_PVM3Callback]] | PWR PVM3 interrupt callback |
| [[HAL_PWREx_PVM4Callback]] | PWR PVM4 interrupt callback |
| [[HAL_PWREx_SetSRAM2ContentRetention]] | Enable SRAM2 content retention in Standby mode. |
| [[HAL_PWR_ConfigPVD]] | Configure the voltage threshold detected by the Power Voltage Detector (PVD). |
| [[HAL_PWR_DeInit]] | Deinitialize the HAL PWR peripheral registers to their default reset values. |
| [[HAL_PWR_DisableBkUpAccess]] | Disable access to the backup domain (RTC registers, RTC backup data registers). |
| [[HAL_PWR_DisablePVD]] | Disable the Power Voltage Detector (PVD). |
| [[HAL_PWR_DisableSEVOnPend]] | Disable CORTEX M4 SEVONPEND bit. |
| [[HAL_PWR_DisableSleepOnExit]] | Disable Sleep-On-Exit feature when returning from Handler mode to Thread mode. |
| [[HAL_PWR_DisableWakeUpPin]] | Disable the WakeUp PINx functionality. |
| [[HAL_PWR_EnableBkUpAccess]] | Enable access to the backup domain (RTC registers, RTC backup data registers). |
| [[HAL_PWR_EnablePVD]] | Enable the Power Voltage Detector (PVD). |
| [[HAL_PWR_EnableSEVOnPend]] | Enable CORTEX M4 SEVONPEND bit. |
| [[HAL_PWR_EnableSleepOnExit]] | Indicate Sleep-On-Exit when returning from Handler mode to Thread mode. |
| [[HAL_PWR_EnableWakeUpPin]] | Enable the WakeUp PINx functionality. |
| [[HAL_PWR_EnterSLEEPMode]] | Enter Sleep or Low-power Sleep mode. |
| [[HAL_PWR_EnterSTANDBYMode]] | Enter Standby mode. |
| [[HAL_PWR_EnterSTOPMode]] | Enter Stop mode |
| [[HAL_PWR_PVDCallback]] | PWR PVD interrupt callback |

## Related
- [[Power Control (PWR)]]
- [[HAL vs LL vs CMSIS]]
- [[HAL Drivers Index]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual)
