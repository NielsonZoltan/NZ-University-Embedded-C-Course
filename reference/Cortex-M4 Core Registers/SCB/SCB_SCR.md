---
tags: [reference, register, cortex-m4, scb]
status: stub
gen: 6f1ef00d6936
---
# SCB_SCR

**System Control Register**

| | |
|---|---|
| Block | [[Cortex-M4 SCB|SCB]] |
| Offset | `0x010` |
| Access | R/W |
| In C (CMSIS) | `SCB->SCR` |

## Bit fields
| Bits | Field |
|---|---|
| [4] | [[SCB_SCR.SEVONPEND|SEVONPEND]] |
| [2] | [[SCB_SCR.SLEEPDEEP|SLEEPDEEP]] |
| [1] | [[SCB_SCR.SLEEPONEXIT|SLEEPONEXIT]] |

## Related
- [[Cortex-M4 SCB]]

## My notes


## Sources
- CMSIS-Core `core_cm4.h` (STMicroelectronics/cmsis_core, CMSIS 6); ARM DDI 0403 (ARMv7-M Architecture Reference Manual)
