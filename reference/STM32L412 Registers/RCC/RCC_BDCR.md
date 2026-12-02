---
tags: [reference, register, stm32l412, rcc]
status: stub
gen: 784aa472d107
---
# RCC_BDCR

**BDCR**

| | |
|---|---|
| Peripheral | [[STM32L412 RCC|RCC]] |
| Offset | `0x090` |
| Address | RCC: `0x40021090` |
| Reset value | `0x00000000` |
| In C (CMSIS) | `RCC->BDCR` |

## Bit fields
| Bits | Field | Access | Description |
|---|---|---|---|
| [25] | [[RCC_BDCR.LSCOSEL|LSCOSEL]] | read-write | Low speed clock output selection |
| [24] | [[RCC_BDCR.LSCOEN|LSCOEN]] | read-write | Low speed clock output enable |
| [16] | [[RCC_BDCR.BDRST|BDRST]] | read-write | Backup domain software reset |
| [15] | [[RCC_BDCR.RTCEN|RTCEN]] | read-write | RTC clock enable |
| [9:8] | [[RCC_BDCR.RTCSEL|RTCSEL]] | read-write | RTC clock source selection |
| [6] | [[RCC_BDCR.LSECSSD|LSECSSD]] | read-only | LSECSSD |
| [5] | [[RCC_BDCR.LSECSSON|LSECSSON]] | read-write | LSECSSON |
| [4:3] | [[RCC_BDCR.LSEDRV|LSEDRV]] | read-write | SE oscillator drive capability |
| [2] | [[RCC_BDCR.LSEBYP|LSEBYP]] | read-write | LSE oscillator bypass |
| [1] | [[RCC_BDCR.LSERDY|LSERDY]] | read-only | LSE oscillator ready |
| [0] | [[RCC_BDCR.LSEON|LSEON]] | read-write | LSE oscillator enable |

## Driver functions that use it
[[LL_RCC_DisableRTC]], [[LL_RCC_EnableRTC]], [[LL_RCC_ForceBackupDomainReset]], [[LL_RCC_GetRTCClockSource]], [[LL_RCC_IsEnabledRTC]], [[LL_RCC_LSCO_Disable]], [[LL_RCC_LSCO_Enable]], [[LL_RCC_LSCO_GetSource]], [[LL_RCC_LSCO_SetSource]], [[LL_RCC_LSE_Disable]], [[LL_RCC_LSE_DisableBypass]], [[LL_RCC_LSE_DisableCSS]], [[LL_RCC_LSE_DisablePropagation]], [[LL_RCC_LSE_Enable]], [[LL_RCC_LSE_EnableBypass]], [[LL_RCC_LSE_EnableCSS]], [[LL_RCC_LSE_EnablePropagation]], [[LL_RCC_LSE_GetDriveCapability]], [[LL_RCC_LSE_IsCSSDetected]], [[LL_RCC_LSE_IsPropagationEnabled]], [[LL_RCC_LSE_IsReady]], [[LL_RCC_LSE_SetDriveCapability]], [[LL_RCC_ReleaseBackupDomainReset]], [[LL_RCC_SetRTCClockSource]]

## Related
- [[STM32L412 RCC]]

## My notes


## Sources
- `STM32L412.svd` (STM32CubeIDE device database); RM0394 (STM32L41xxx/42xxx/43xxx/44xxx/45xxx/46xxx reference manual)
