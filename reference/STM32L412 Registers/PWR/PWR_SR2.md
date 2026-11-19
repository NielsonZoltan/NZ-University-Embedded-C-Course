---
tags: [reference, register, stm32l412, pwr]
status: stub
gen: 08f19ff76d07
---
# PWR_SR2

**Power status register 2**

| | |
|---|---|
| Peripheral | [[STM32L412 PWR|PWR]] |
| Offset | `0x014` |
| Address | PWR: `0x40007014` |
| Reset value | `0x00000000` |
| Access | read-only |
| In C (CMSIS) | `PWR->SR2` |

## Bit fields
| Bits | Field | Access | Description |
|---|---|---|---|
| [15] | [[PWR_SR2.PVMO4|PVMO4]] | read-only | Peripheral voltage monitoring output: VDDA vs. 2.2 V |
| [14] | [[PWR_SR2.PVMO3|PVMO3]] | read-only | Peripheral voltage monitoring output: VDDA vs. 1.62 V |
| [12] | [[PWR_SR2.PVMO1|PVMO1]] | read-only | Peripheral voltage monitoring output: VDDUSB vs. 1.2 V |
| [11] | [[PWR_SR2.PVDO|PVDO]] | read-only | Power voltage detector output |
| [10] | [[PWR_SR2.VOSF|VOSF]] | read-only | Voltage scaling flag |
| [9] | [[PWR_SR2.REGLPF|REGLPF]] | read-only | Low-power regulator flag |
| [8] | [[PWR_SR2.REGLPS|REGLPS]] | read-only | Low-power regulator started |

## Driver functions that use it
[[LL_PWR_IsActiveFlag_PVDO]], [[LL_PWR_IsActiveFlag_PVMO1]], [[LL_PWR_IsActiveFlag_PVMO2]], [[LL_PWR_IsActiveFlag_PVMO3]], [[LL_PWR_IsActiveFlag_PVMO4]], [[LL_PWR_IsActiveFlag_REGLPF]], [[LL_PWR_IsActiveFlag_REGLPS]], [[LL_PWR_IsActiveFlag_VOS]]

## Related
- [[STM32L412 PWR]]

## My notes


## Sources
- `STM32L412.svd` (STM32CubeIDE device database); RM0394 (STM32L41xxx/42xxx/43xxx/44xxx/45xxx/46xxx reference manual)
