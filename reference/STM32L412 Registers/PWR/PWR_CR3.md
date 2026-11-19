---
tags: [reference, register, stm32l412, pwr]
status: stub
gen: 6593592cf36b
---
# PWR_CR3

**Power control register 3**

| | |
|---|---|
| Peripheral | [[STM32L412 PWR|PWR]] |
| Offset | `0x008` |
| Address | PWR: `0x40007008` |
| Reset value | `0x00008000` |
| Access | read-write |
| In C (CMSIS) | `PWR->CR3` |

## Bit fields
| Bits | Field | Access | Description |
|---|---|---|---|
| [15] | [[PWR_CR3.EIWUL|EIWUL]] | read-write | Enable internal wakeup line |
| [11] | [[PWR_CR3.ENULP|ENULP]] | read-write | Enable ULP sampling of BOR and PVD |
| [10] | [[PWR_CR3.APC|APC]] | read-write | Apply pull-up and pull-down configuration |
| [8] | [[PWR_CR3.RRS|RRS]] | read-write | SRAM2 retention in Standby mode |
| [4] | [[PWR_CR3.EWUP5|EWUP5]] | read-write | Enable Wakeup pin WKUP5 |
| [3] | [[PWR_CR3.EWUP4|EWUP4]] | read-write | Enable Wakeup pin WKUP4 |
| [2] | [[PWR_CR3.EWUP3|EWUP3]] | read-write | Enable Wakeup pin WKUP3 |
| [1] | [[PWR_CR3.EWUP2|EWUP2]] | read-write | Enable Wakeup pin WKUP2 |
| [0] | [[PWR_CR3.EWUP1|EWUP1]] | read-write | Enable Wakeup pin WKUP1 |

## Driver functions that use it
[[LL_PWR_DisableBORPVD_ULP]], [[LL_PWR_DisableDSIPinsPDActivation]], [[LL_PWR_DisableDSIPullDown]], [[LL_PWR_DisableInternWU]], [[LL_PWR_DisablePUPDCfg]], [[LL_PWR_DisableSRAM2Retention]], [[LL_PWR_EnableBORPVD_ULP]], [[LL_PWR_EnableDSIPinsPDActivation]], [[LL_PWR_EnableDSIPullDown]], [[LL_PWR_EnableInternWU]], [[LL_PWR_EnablePUPDCfg]], [[LL_PWR_EnableSRAM2Retention]], [[LL_PWR_GetSRAM2ContentRetention]], [[LL_PWR_IsEnabledBORPVD_ULP]], [[LL_PWR_IsEnabledDSIPinsPDActivation]], [[LL_PWR_IsEnabledDSIPullDown]], [[LL_PWR_IsEnabledInternWU]], [[LL_PWR_IsEnabledPUPDCfg]], [[LL_PWR_IsEnabledSRAM2Retention]], [[LL_PWR_SetSRAM2ContentRetention]]

## Related
- [[STM32L412 PWR]]

## My notes


## Sources
- `STM32L412.svd` (STM32CubeIDE device database); RM0394 (STM32L41xxx/42xxx/43xxx/44xxx/45xxx/46xxx reference manual)
