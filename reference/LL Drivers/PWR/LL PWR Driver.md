---
tags: [reference, index, ll, module-pwr]
status: stub
gen: 2c99121cccdf
---
# LL PWR Driver

ST's thin, register-level **LL** (low-layer) driver for PWR. Source files: `stm32l4xx_ll_pwr*.c/.h`.

| Function | What it does |
|---|---|
| [[LL_PWR_ClearFlag_SB]] | Clear Stand-By Flag |
| [[LL_PWR_ClearFlag_WU]] | Clear Wake-up Flags |
| [[LL_PWR_ClearFlag_WU1]] | Clear Wake-up Flag 1 |
| [[LL_PWR_ClearFlag_WU2]] | Clear Wake-up Flag 2 |
| [[LL_PWR_ClearFlag_WU3]] | Clear Wake-up Flag 3 |
| [[LL_PWR_ClearFlag_WU4]] | Clear Wake-up Flag 4 |
| [[LL_PWR_ClearFlag_WU5]] | Clear Wake-up Flag 5 |
| [[LL_PWR_DeInit]] | De-initialize the PWR registers to their default reset values. |
| [[LL_PWR_DisableBORPVD_ULP]] | Disable Ultra Low Power BORL, BORH and PVD for STOP2 and Standby modes |
| [[LL_PWR_DisableBatteryCharging]] | Disable battery charging |
| [[LL_PWR_DisableBkUpAccess]] | Disable access to the backup domain |
| [[LL_PWR_DisableDSIPinsPDActivation]] | Disable pull-down activation on DSI pins |
| [[LL_PWR_DisableDSIPullDown]] | Disable pull-down activation on DSI pins |
| [[LL_PWR_DisableExtSMPS_0V95]] | Disable the CFLDO working @ 0.95V |
| [[LL_PWR_DisableGPIOPullDown]] | Disable GPIO pull-down state in Standby and Shutdown modes |
| [[LL_PWR_DisableGPIOPullUp]] | Disable GPIO pull-up state in Standby and Shutdown modes |
| [[LL_PWR_DisableInternWU]] | Disable Internal Wake-up line |
| [[LL_PWR_DisableLowPowerRunMode]] | Switch the regulator from low-power mode to main mode |
| [[LL_PWR_DisablePUPDCfg]] | Disable pull-up and pull-down configuration |
| [[LL_PWR_DisablePVD]] | Disable Power Voltage Detector |
| [[LL_PWR_DisablePVM]] | Disable the Power Voltage Monitoring on a peripheral |
| [[LL_PWR_DisableRange1BoostMode]] | Disable main regulator voltage range 1 boost mode |
| [[LL_PWR_DisableSRAM2Retention]] | Disable SRAM2 content retention in Standby mode |
| [[LL_PWR_DisableSRAM3Retention]] | Disable SRAM3 content retention in Stop mode |
| [[LL_PWR_DisableVddIO2]] | Disable VDDIO2 supply |
| [[LL_PWR_DisableVddUSB]] | Disable VDDUSB supply |
| [[LL_PWR_DisableWakeUpPin]] | Disable the WakeUp PINx functionality |
| [[LL_PWR_EnableBORPVD_ULP]] | Enable Ultra Low Power BORL, BORH and PVD for STOP2 and Standby modes |
| [[LL_PWR_EnableBatteryCharging]] | Enable battery charging |
| [[LL_PWR_EnableBkUpAccess]] | Enable access to the backup domain |
| [[LL_PWR_EnableDSIPinsPDActivation]] | Enable pull-down activation on DSI pins |
| [[LL_PWR_EnableDSIPullDown]] | Enable pull-down activation on DSI pins |
| [[LL_PWR_EnableExtSMPS_0V95]] | Enable the CFLDO working @ 0.95V |
| [[LL_PWR_EnableGPIOPullDown]] | Enable GPIO pull-down state in Standby and Shutdown modes |
| [[LL_PWR_EnableGPIOPullUp]] | Enable GPIO pull-up state in Standby and Shutdown modes |
| [[LL_PWR_EnableInternWU]] | Enable Internal Wake-up line |
| [[LL_PWR_EnableLowPowerRunMode]] | Switch the regulator from main mode to low-power mode |
| [[LL_PWR_EnablePUPDCfg]] | Enable pull-up and pull-down configuration |
| [[LL_PWR_EnablePVD]] | Enable Power Voltage Detector |
| [[LL_PWR_EnablePVM]] | Enable the Power Voltage Monitoring on a peripheral |
| [[LL_PWR_EnableRange1BoostMode]] | Enable main regulator voltage range 1 boost mode |
| [[LL_PWR_EnableSRAM2Retention]] | Enable SRAM2 full content retention in Standby mode |
| [[LL_PWR_EnableSRAM3Retention]] | Enable SRAM3 content retention in Stop mode |
| [[LL_PWR_EnableVddIO2]] | Enable VDDIO2 supply |
| [[LL_PWR_EnableVddUSB]] | Enable VDDUSB supply |
| [[LL_PWR_EnableWakeUpPin]] | Enable the WakeUp PINx functionality |
| [[LL_PWR_EnterLowPowerRunMode]] | Switch from run main mode to run low-power mode. |
| [[LL_PWR_ExitLowPowerRunMode]] | Switch from run main mode to low-power mode. |
| [[LL_PWR_GetBattChargResistor]] | Get the resistor impedance |
| [[LL_PWR_GetPVDLevel]] | Get the voltage threshold detection |
| [[LL_PWR_GetPowerMode]] | Get Low-Power mode |
| [[LL_PWR_GetRegulVoltageScaling]] | Get the main internal regulator output voltage |
| [[LL_PWR_GetSRAM2ContentRetention]] | Get SRAM2 content retention in Standby mode |
| [[LL_PWR_IsActiveFlag_ExtSMPSReady]] | Get Ready Flag for switching to external SMPS |
| [[LL_PWR_IsActiveFlag_InternWU]] | Get Internal Wake-up line Flag |
| [[LL_PWR_IsActiveFlag_PVDO]] | Indicate whether VDD voltage is below or above the selected PVD threshold |
| [[LL_PWR_IsActiveFlag_PVMO1]] | Indicate whether VDDUSB voltage is below or above PVM1 threshold |
| [[LL_PWR_IsActiveFlag_PVMO2]] | Indicate whether VDDIO2 voltage is below or above PVM2 threshold |
| [[LL_PWR_IsActiveFlag_PVMO3]] | Indicate whether VDDA voltage is below or above PVM3 threshold |
| [[LL_PWR_IsActiveFlag_PVMO4]] | Indicate whether VDDA voltage is below or above PVM4 threshold |
| [[LL_PWR_IsActiveFlag_REGLPF]] | Indicate whether the regulator is ready in main mode or is in low-power mode |
| [[LL_PWR_IsActiveFlag_REGLPS]] | Indicate whether or not the low-power regulator is ready |
| [[LL_PWR_IsActiveFlag_SB]] | Get Stand-By Flag |
| [[LL_PWR_IsActiveFlag_VOS]] | Indicate whether the regulator is ready in the selected voltage range or if its output voltage is still changing to the required voltage level |
| [[LL_PWR_IsActiveFlag_WU1]] | Get Wake-up Flag 1 |
| [[LL_PWR_IsActiveFlag_WU2]] | Get Wake-up Flag 2 |
| [[LL_PWR_IsActiveFlag_WU3]] | Get Wake-up Flag 3 |
| [[LL_PWR_IsActiveFlag_WU4]] | Get Wake-up Flag 4 |
| [[LL_PWR_IsActiveFlag_WU5]] | Get Wake-up Flag 5 |
| [[LL_PWR_IsEnabledBORPVD_ULP]] | Check if Ultra Low Power BORL, BORH and PVD for STOP2 and Standby modes is enabled |
| [[LL_PWR_IsEnabledBatteryCharging]] | Check if battery charging is enabled |
| [[LL_PWR_IsEnabledBkUpAccess]] | Check if the backup domain is enabled |
| [[LL_PWR_IsEnabledDSIPinsPDActivation]] | Check if pull-down activation on DSI pins is enabled |
| [[LL_PWR_IsEnabledDSIPullDown]] | Check if pull-down activation on DSI pins is enabled |
| [[LL_PWR_IsEnabledExtSMPS_0V95]] | Check if CFLDO is working @ 0.95V |
| [[LL_PWR_IsEnabledGPIOPullDown]] | Check if GPIO pull-down state is enabled |
| [[LL_PWR_IsEnabledGPIOPullUp]] | Check if GPIO pull-up state is enabled |
| [[LL_PWR_IsEnabledInternWU]] | Check if Internal Wake-up line is enabled |
| [[LL_PWR_IsEnabledLowPowerRunMode]] | Check if the regulator is in low-power mode |
| [[LL_PWR_IsEnabledPUPDCfg]] | Check if pull-up and pull-down configuration is enabled |
| [[LL_PWR_IsEnabledPVD]] | Check if Power Voltage Detector is enabled |
| [[LL_PWR_IsEnabledPVM]] | Check if Power Voltage Monitoring is enabled on a peripheral |
| [[LL_PWR_IsEnabledRange1BoostMode]] | Check if the main regulator voltage range 1 boost mode is enabled |
| [[LL_PWR_IsEnabledSRAM2Retention]] | Check if SRAM2 full content retention in Standby mode is enabled |
| [[LL_PWR_IsEnabledSRAM3Retention]] | Check if SRAM3 content retention in Stop mode is enabled |
| [[LL_PWR_IsEnabledVddIO2]] | Check if VDDIO2 supply is enabled |
| [[LL_PWR_IsEnabledVddUSB]] | Check if VDDUSB supply is enabled |
| [[LL_PWR_IsEnabledWakeUpPin]] | Check if the WakeUp PINx functionality is enabled |
| [[LL_PWR_IsWakeUpPinPolarityLow]] | Get the Wake-Up pin polarity for the event detection |
| [[LL_PWR_SetBattChargResistor]] | Set the resistor impedance |
| [[LL_PWR_SetPVDLevel]] | Configure the voltage threshold detected by the Power Voltage Detector |
| [[LL_PWR_SetPowerMode]] | Set Low-Power mode |
| [[LL_PWR_SetRegulVoltageScaling]] | Set the main internal regulator output voltage |
| [[LL_PWR_SetSRAM2ContentRetention]] | Set SRAM2 content retention in Standby mode |
| [[LL_PWR_SetWakeUpPinPolarityHigh]] | Set the Wake-Up pin polarity high for the event detection |
| [[LL_PWR_SetWakeUpPinPolarityLow]] | Set the Wake-Up pin polarity low for the event detection |

## Related
- [[Power Control (PWR)]]
- [[HAL vs LL vs CMSIS]]
- [[LL Drivers Index]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual)
