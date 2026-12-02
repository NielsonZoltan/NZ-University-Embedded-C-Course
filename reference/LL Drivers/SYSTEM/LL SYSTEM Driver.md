---
tags: [reference, index, ll, module-system]
status: stub
gen: 1425d5389a76
---
# LL SYSTEM Driver

ST's thin, register-level **LL** (low-layer) driver for SYSTEM. Source files: `stm32l4xx_ll_system*.c/.h`.

| Function | What it does |
|---|---|
| [[LL_DBGMCU_APB1_GRP1_FreezePeriph]] | Freeze APB1 peripherals (group1 peripherals) |
| [[LL_DBGMCU_APB1_GRP1_UnFreezePeriph]] | Unfreeze APB1 peripherals (group1 peripherals) |
| [[LL_DBGMCU_APB1_GRP2_FreezePeriph]] | Freeze APB1 peripherals (group2 peripherals) |
| [[LL_DBGMCU_APB1_GRP2_UnFreezePeriph]] | Unfreeze APB1 peripherals (group2 peripherals) |
| [[LL_DBGMCU_APB2_GRP1_FreezePeriph]] | Freeze APB2 peripherals |
| [[LL_DBGMCU_APB2_GRP1_UnFreezePeriph]] | Unfreeze APB2 peripherals |
| [[LL_DBGMCU_DisableDBGSleepMode]] | Disable the Debug Module during SLEEP mode |
| [[LL_DBGMCU_DisableDBGStandbyMode]] | Disable the Debug Module during STANDBY mode |
| [[LL_DBGMCU_DisableDBGStopMode]] | Disable the Debug Module during STOP mode |
| [[LL_DBGMCU_EnableDBGSleepMode]] | Enable the Debug Module during SLEEP mode |
| [[LL_DBGMCU_EnableDBGStandbyMode]] | Enable the Debug Module during STANDBY mode |
| [[LL_DBGMCU_EnableDBGStopMode]] | Enable the Debug Module during STOP mode |
| [[LL_DBGMCU_GetDeviceID]] | Return the device identifier |
| [[LL_DBGMCU_GetRevisionID]] | Return the device revision identifier |
| [[LL_DBGMCU_GetTracePinAssignment]] | Get Trace pin assignment control |
| [[LL_DBGMCU_SetTracePinAssignment]] | Set Trace pin assignment control |
| [[LL_FLASH_DisableDataCache]] | Disable Data cache |
| [[LL_FLASH_DisableDataCacheReset]] | Disable Data cache reset |
| [[LL_FLASH_DisableInstCache]] | Disable Instruction cache |
| [[LL_FLASH_DisableInstCacheReset]] | Disable Instruction cache reset |
| [[LL_FLASH_DisablePrefetch]] | Disable Prefetch |
| [[LL_FLASH_DisableRunPowerDown]] | Disable Flash Power-down mode during run mode or Low-power run mode |
| [[LL_FLASH_DisableSleepPowerDown]] | Disable Flash Power-down mode during Sleep or Low-power sleep mode |
| [[LL_FLASH_EnableDataCache]] | Enable Data cache |
| [[LL_FLASH_EnableDataCacheReset]] | Enable Data cache reset |
| [[LL_FLASH_EnableInstCache]] | Enable Instruction cache |
| [[LL_FLASH_EnableInstCacheReset]] | Enable Instruction cache reset |
| [[LL_FLASH_EnablePrefetch]] | Enable Prefetch |
| [[LL_FLASH_EnableRunPowerDown]] | Enable Flash Power-down mode during run mode or Low-power run mode |
| [[LL_FLASH_EnableSleepPowerDown]] | Enable Flash Power-down mode during Sleep or Low-power sleep mode |
| [[LL_FLASH_GetLatency]] | Get FLASH Latency |
| [[LL_FLASH_IsPrefetchEnabled]] | Check if Prefetch buffer is enabled |
| [[LL_FLASH_SetLatency]] | Set FLASH Latency |
| [[LL_SYSCFG_ClearFlag_SP]] | Clear SRAM2 parity error flag |
| [[LL_SYSCFG_DisableAnalogBooster]] | Disable I/O analog switch voltage booster. |
| [[LL_SYSCFG_DisableFastModePlus]] | Disable the I2C fast mode plus driving capability. |
| [[LL_SYSCFG_DisableIT_FPU_DZC]] | Disable Floating Point Unit Divide-by-zero Interrupt |
| [[LL_SYSCFG_DisableIT_FPU_IDC]] | Disable Floating Point Unit Input denormal Interrupt |
| [[LL_SYSCFG_DisableIT_FPU_IOC]] | Disable Floating Point Unit Invalid operation Interrupt |
| [[LL_SYSCFG_DisableIT_FPU_IXC]] | Disable Floating Point Unit Inexact Interrupt |
| [[LL_SYSCFG_DisableIT_FPU_OFC]] | Disable Floating Point Unit Overflow Interrupt |
| [[LL_SYSCFG_DisableIT_FPU_UFC]] | Disable Floating Point Unit Underflow Interrupt |
| [[LL_SYSCFG_EnableAnalogBooster]] | Enable I/O analog switch voltage booster. |
| [[LL_SYSCFG_EnableFastModePlus]] | Enable the I2C fast mode plus driving capability. |
| [[LL_SYSCFG_EnableFirewall]] | Firewall protection enabled |
| [[LL_SYSCFG_EnableIT_FPU_DZC]] | Enable Floating Point Unit Divide-by-zero Interrupt |
| [[LL_SYSCFG_EnableIT_FPU_IDC]] | Enable Floating Point Unit Input denormal Interrupt |
| [[LL_SYSCFG_EnableIT_FPU_IOC]] | Enable Floating Point Unit Invalid operation Interrupt |
| [[LL_SYSCFG_EnableIT_FPU_IXC]] | Enable Floating Point Unit Inexact Interrupt |
| [[LL_SYSCFG_EnableIT_FPU_OFC]] | Enable Floating Point Unit Overflow Interrupt |
| [[LL_SYSCFG_EnableIT_FPU_UFC]] | Enable Floating Point Unit Underflow Interrupt |
| [[LL_SYSCFG_EnableSRAM2Erase]] | Enable SRAM2 Erase (starts a hardware SRAM2 erase operation. This bit is automatically cleared at the end of the SRAM2 erase operation.) |
| [[LL_SYSCFG_EnableSRAM2PageWRP_32_63]] | Enable SRAM2 page write protection for Pages in range 32 to 63 |
| [[LL_SYSCFG_GetEXTISource]] | Get the configured defined for specific EXTI Line |
| [[LL_SYSCFG_GetFlashBankMode]] | Get Flash bank mode (Bank flashed at 0x08000000) |
| [[LL_SYSCFG_GetRemapMemory]] | Get memory mapping at address 0x00000000 |
| [[LL_SYSCFG_GetTIMBreakInputs]] | Get connections to TIM1/8/15/16/17 Break inputs |
| [[LL_SYSCFG_IsActiveFlag_SP]] | Check if SRAM2 parity error detected |
| [[LL_SYSCFG_IsEnabledFirewall]] | Check if Firewall protection is enabled or not |
| [[LL_SYSCFG_IsEnabledIT_FPU_DZC]] | Check if Floating Point Unit Divide-by-zero Interrupt source is enabled or disabled. |
| [[LL_SYSCFG_IsEnabledIT_FPU_IDC]] | Check if Floating Point Unit Input denormal Interrupt source is enabled or disabled. |
| [[LL_SYSCFG_IsEnabledIT_FPU_IOC]] | Check if Floating Point Unit Invalid operation Interrupt source is enabled or disabled. |
| [[LL_SYSCFG_IsEnabledIT_FPU_IXC]] | Check if Floating Point Unit Inexact Interrupt source is enabled or disabled. |
| [[LL_SYSCFG_IsEnabledIT_FPU_OFC]] | Check if Floating Point Unit Overflow Interrupt source is enabled or disabled. |
| [[LL_SYSCFG_IsEnabledIT_FPU_UFC]] | Check if Floating Point Unit Underflow Interrupt source is enabled or disabled. |
| [[LL_SYSCFG_IsSRAM2EraseOngoing]] | Check if SRAM2 erase operation is on going |
| [[LL_SYSCFG_LockSRAM2WRP]] | SRAM2 page write protection lock prior to erase |
| [[LL_SYSCFG_SetEXTISource]] | Configure source input for the EXTI external interrupt. |
| [[LL_SYSCFG_SetFlashBankMode]] | Select Flash bank mode (Bank flashed at 0x08000000) |
| [[LL_SYSCFG_SetRemapMemory]] | Set memory mapping at address 0x00000000 |
| [[LL_SYSCFG_SetTIMBreakInputs]] | Set connections to TIM1/8/15/16/17 Break inputs |
| [[LL_SYSCFG_UnlockSRAM2WRP]] | SRAM2 page write protection unlock prior to erase |
| [[LL_VREFBUF_Disable]] | Disable Internal voltage reference |
| [[LL_VREFBUF_DisableHIZ]] | Disable high impedance (VREF+pin is internally connected to the voltage reference buffer output) |
| [[LL_VREFBUF_Enable]] | Enable Internal voltage reference |
| [[LL_VREFBUF_EnableHIZ]] | Enable high impedance (VREF+pin is high impedance) |
| [[LL_VREFBUF_GetTrimming]] | Get the trimming code for VREFBUF calibration |
| [[LL_VREFBUF_GetVoltageScaling]] | Get the Voltage reference scale |
| [[LL_VREFBUF_IsVREFReady]] | Check if Voltage reference buffer is ready |
| [[LL_VREFBUF_SetTrimming]] | Set the trimming code for VREFBUF calibration (Tune the internal reference buffer voltage) |
| [[LL_VREFBUF_SetVoltageScaling]] | Set the Voltage reference scale |

## Related
- [[System Configuration Controller]]
- [[HAL vs LL vs CMSIS]]
- [[LL Drivers Index]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual)
