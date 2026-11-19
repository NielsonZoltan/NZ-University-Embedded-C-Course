---
tags: [reference, index, ll, module-crs]
status: stub
gen: 798f164d7dfa
---
# LL CRS Driver

ST's thin, register-level **LL** (low-layer) driver for CRS. Source files: `stm32l4xx_ll_crs*.c/.h`.

| Function | What it does |
|---|---|
| [[LL_CRS_ClearFlag_ERR]] | Clear TRIMOVF, SYNCMISS and SYNCERR bits and consequently also the ERR flag |
| [[LL_CRS_ClearFlag_ESYNC]] | Clear Expected SYNC flag |
| [[LL_CRS_ClearFlag_SYNCOK]] | Clear the SYNC event OK flag |
| [[LL_CRS_ClearFlag_SYNCWARN]] | Clear the SYNC warning flag |
| [[LL_CRS_ConfigSynchronization]] | Configure CRS for the synchronization |
| [[LL_CRS_DeInit]] | De-Initializes CRS peripheral registers to their default reset values. |
| [[LL_CRS_DisableAutoTrimming]] | Disable Automatic trimming counter |
| [[LL_CRS_DisableFreqErrorCounter]] | Disable Frequency error counter |
| [[LL_CRS_DisableIT_ERR]] | Disable Synchronization or trimming error interrupt |
| [[LL_CRS_DisableIT_ESYNC]] | Disable Expected SYNC interrupt |
| [[LL_CRS_DisableIT_SYNCOK]] | Disable SYNC event OK interrupt |
| [[LL_CRS_DisableIT_SYNCWARN]] | Disable SYNC warning interrupt |
| [[LL_CRS_EnableAutoTrimming]] | Enable Automatic trimming counter |
| [[LL_CRS_EnableFreqErrorCounter]] | Enable Frequency error counter |
| [[LL_CRS_EnableIT_ERR]] | Enable Synchronization or trimming error interrupt |
| [[LL_CRS_EnableIT_ESYNC]] | Enable Expected SYNC interrupt |
| [[LL_CRS_EnableIT_SYNCOK]] | Enable SYNC event OK interrupt |
| [[LL_CRS_EnableIT_SYNCWARN]] | Enable SYNC warning interrupt |
| [[LL_CRS_GenerateEvent_SWSYNC]] | Generate software SYNC event |
| [[LL_CRS_GetFreqErrorCapture]] | Get the frequency error counter value latched in the time of the last SYNC event |
| [[LL_CRS_GetFreqErrorDirection]] | Get the frequency error direction latched in the time of the last SYNC event |
| [[LL_CRS_GetFreqErrorLimit]] | Get frequency error limit |
| [[LL_CRS_GetHSI48SmoothTrimming]] | Get HSI48 oscillator smooth trimming |
| [[LL_CRS_GetReloadCounter]] | Get counter reload value |
| [[LL_CRS_GetSyncDivider]] | Get division factor for SYNC signal |
| [[LL_CRS_GetSyncPolarity]] | Get input polarity for the SYNC signal source |
| [[LL_CRS_GetSyncSignalSource]] | Get SYNC signal source |
| [[LL_CRS_IsActiveFlag_ERR]] | Check if Synchronization or trimming error signal occurred or not |
| [[LL_CRS_IsActiveFlag_ESYNC]] | Check if Expected SYNC signal occurred or not |
| [[LL_CRS_IsActiveFlag_SYNCERR]] | Check if SYNC error signal occurred or not |
| [[LL_CRS_IsActiveFlag_SYNCMISS]] | Check if SYNC missed error signal occurred or not |
| [[LL_CRS_IsActiveFlag_SYNCOK]] | Check if SYNC event OK signal occurred or not |
| [[LL_CRS_IsActiveFlag_SYNCWARN]] | Check if SYNC warning signal occurred or not |
| [[LL_CRS_IsActiveFlag_TRIMOVF]] | Check if Trimming overflow or underflow occurred or not |
| [[LL_CRS_IsEnabledAutoTrimming]] | Check if Automatic trimming is enabled or not |
| [[LL_CRS_IsEnabledFreqErrorCounter]] | Check if Frequency error counter is enabled or not |
| [[LL_CRS_IsEnabledIT_ERR]] | Check if Synchronization or trimming error interrupt is enabled or not |
| [[LL_CRS_IsEnabledIT_ESYNC]] | Check if Expected SYNC interrupt is enabled or not |
| [[LL_CRS_IsEnabledIT_SYNCOK]] | Check if SYNC event OK interrupt is enabled or not |
| [[LL_CRS_IsEnabledIT_SYNCWARN]] | Check if SYNC warning interrupt is enabled or not |
| [[LL_CRS_SetFreqErrorLimit]] | Set frequency error limit |
| [[LL_CRS_SetHSI48SmoothTrimming]] | Set HSI48 oscillator smooth trimming |
| [[LL_CRS_SetReloadCounter]] | Set counter reload value |
| [[LL_CRS_SetSyncDivider]] | Set division factor for SYNC signal |
| [[LL_CRS_SetSyncPolarity]] | Set input polarity for the SYNC signal source |
| [[LL_CRS_SetSyncSignalSource]] | Set SYNC signal source |

## Related
- [[Clock Recovery System]]
- [[HAL vs LL vs CMSIS]]
- [[LL Drivers Index]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual)
