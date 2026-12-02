---
tags: [reference, register, stm32l412, pwr]
status: stub
gen: 3a4cd4fdcbd0
---
# PWR_CR2

**Power control register 2**

| | |
|---|---|
| Peripheral | [[STM32L412 PWR|PWR]] |
| Offset | `0x004` |
| Address | PWR: `0x40007004` |
| Reset value | `0x00000000` |
| Access | read-write |
| In C (CMSIS) | `PWR->CR2` |

## Bit fields
| Bits | Field | Access | Description |
|---|---|---|---|
| [10] | [[PWR_CR2.USV|USV]] | read-write | VDDUSB USB supply valid |
| [7] | [[PWR_CR2.PVME4|PVME4]] | read-write | Peripheral voltage monitoring 4 enable: VDDA vs. 2.2V |
| [6] | [[PWR_CR2.PVME3|PVME3]] | read-write | Peripheral voltage monitoring 3 enable: VDDA vs. 1.62V |
| [4] | [[PWR_CR2.PVME1|PVME1]] | read-write | Peripheral voltage monitoring 1 enable: VDDUSB vs. 1.2V |
| [3:1] | [[PWR_CR2.PLS|PLS]] | read-write | Power voltage detector level selection |
| [0] | [[PWR_CR2.PVDE|PVDE]] | read-write | Power voltage detector enable |

## Driver functions that use it
[[LL_PWR_DisablePVD]], [[LL_PWR_DisablePVM]], [[LL_PWR_DisableVddIO2]], [[LL_PWR_DisableVddUSB]], [[LL_PWR_EnablePVD]], [[LL_PWR_EnablePVM]], [[LL_PWR_EnableVddIO2]], [[LL_PWR_EnableVddUSB]], [[LL_PWR_GetPVDLevel]], [[LL_PWR_IsEnabledPVD]], [[LL_PWR_IsEnabledPVM]], [[LL_PWR_IsEnabledVddIO2]], [[LL_PWR_IsEnabledVddUSB]], [[LL_PWR_SetPVDLevel]]

## Related
- [[STM32L412 PWR]]

## My notes


## Sources
- `STM32L412.svd` (STM32CubeIDE device database); RM0394 (STM32L41xxx/42xxx/43xxx/44xxx/45xxx/46xxx reference manual)
