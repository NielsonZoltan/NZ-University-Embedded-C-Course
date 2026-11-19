---
tags: [reference, register, stm32l412, rcc]
status: stub
gen: 8f27e32307e2
---
# RCC_CSR

**CSR**

| | |
|---|---|
| Peripheral | [[STM32L412 RCC|RCC]] |
| Offset | `0x094` |
| Address | RCC: `0x40021094` |
| Reset value | `0x0C000600` |
| In C (CMSIS) | `RCC->CSR` |

## Bit fields
| Bits | Field | Access | Description |
|---|---|---|---|
| [31] | [[RCC_CSR.LPWRSTF|LPWRSTF]] | read-only | Low-power reset flag |
| [30] | [[RCC_CSR.WWDGRSTF|WWDGRSTF]] | read-only | Window watchdog reset flag |
| [29] | [[RCC_CSR.IWDGRSTF|IWDGRSTF]] | read-only | Independent window watchdog reset flag |
| [28] | [[RCC_CSR.SFTRSTF|SFTRSTF]] | read-only | Software reset flag |
| [27] | [[RCC_CSR.BORRSTF|BORRSTF]] | read-only | BOR flag |
| [26] | [[RCC_CSR.PINRSTF|PINRSTF]] | read-only | Pin reset flag |
| [25] | [[RCC_CSR.OBLRSTF|OBLRSTF]] | read-only | Option byte loader reset flag |
| [24] | [[RCC_CSR.FIREWALLRSTF|FIREWALLRSTF]] | read-only | Firewall reset flag |
| [23] | [[RCC_CSR.RMVF|RMVF]] | read-write | Remove reset flag |
| [11:8] | [[RCC_CSR.MSISRANGE|MSISRANGE]] | read-write | SI range after Standby mode |
| [1] | [[RCC_CSR.LSIRDY|LSIRDY]] | read-only | LSI oscillator ready |
| [0] | [[RCC_CSR.LSION|LSION]] | read-write | LSI oscillator enable |

## Driver functions that use it
[[LL_RCC_ClearResetFlags]], [[LL_RCC_IsActiveFlag_BORRST]], [[LL_RCC_IsActiveFlag_FWRST]], [[LL_RCC_IsActiveFlag_IWDGRST]], [[LL_RCC_IsActiveFlag_LPWRRST]], [[LL_RCC_IsActiveFlag_OBLRST]], [[LL_RCC_IsActiveFlag_PINRST]], [[LL_RCC_IsActiveFlag_SFTRST]], [[LL_RCC_IsActiveFlag_WWDGRST]], [[LL_RCC_LSI_Disable]], [[LL_RCC_LSI_Enable]], [[LL_RCC_LSI_GetPrediv]], [[LL_RCC_LSI_IsReady]], [[LL_RCC_LSI_SetPrediv]], [[LL_RCC_MSI_GetRangeAfterStandby]], [[LL_RCC_MSI_SetRangeAfterStandby]]

## Related
- [[STM32L412 RCC]]

## My notes


## Sources
- `STM32L412.svd` (STM32CubeIDE device database); RM0394 (STM32L41xxx/42xxx/43xxx/44xxx/45xxx/46xxx reference manual)
