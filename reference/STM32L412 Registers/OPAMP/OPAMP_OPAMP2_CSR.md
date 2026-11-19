---
tags: [reference, register, stm32l412, opamp]
status: stub
gen: b3bbfefb48d4
---
# OPAMP_OPAMP2_CSR

**OPAMP2 control/status register**

| | |
|---|---|
| Peripheral | [[STM32L412 OPAMP|OPAMP]] |
| Offset | `0x010` |
| Address | OPAMP: `0x40007810` |
| Reset value | `0x00000000` |
| Access | read-write |

## Bit fields
| Bits | Field | Access | Description |
|---|---|---|---|
| [15] | [[OPAMP_OPAMP2_CSR.CALOUT|CALOUT]] | read-write | Operational amplifier calibration output |
| [14] | [[OPAMP_OPAMP2_CSR.USERTRIM|USERTRIM]] | read-write | allows to switch from AOP offset trimmed values to AOP offset |
| [13] | [[OPAMP_OPAMP2_CSR.CALSEL|CALSEL]] | read-write | Calibration selection |
| [12] | [[OPAMP_OPAMP2_CSR.CALON|CALON]] | read-write | Calibration mode enabled |
| [10] | [[OPAMP_OPAMP2_CSR.VP_SEL|VP_SEL]] | read-write | Non inverted input selection |
| [9:8] | [[OPAMP_OPAMP2_CSR.VM_SEL|VM_SEL]] | read-write | Inverting input selection |
| [5:4] | [[OPAMP_OPAMP2_CSR.PGA_GAIN|PGA_GAIN]] | read-write | Operational amplifier Programmable amplifier gain value |
| [3:2] | [[OPAMP_OPAMP2_CSR.OPAMODE|OPAMODE]] | read-write | Operational amplifier PGA mode |
| [1] | [[OPAMP_OPAMP2_CSR.OPALPM|OPALPM]] | read-write | Operational amplifier Low Power Mode |
| [0] | [[OPAMP_OPAMP2_CSR.OPAEN|OPAEN]] | read-write | Operational amplifier Enable |

## Related
- [[STM32L412 OPAMP]]

## My notes


## Sources
- `STM32L412.svd` (STM32CubeIDE device database); RM0394 (STM32L41xxx/42xxx/43xxx/44xxx/45xxx/46xxx reference manual)
