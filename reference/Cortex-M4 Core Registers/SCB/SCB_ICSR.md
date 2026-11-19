---
tags: [reference, register, cortex-m4, scb]
status: stub
gen: 9337d6761b64
---
# SCB_ICSR

**Interrupt Control and State Register**

| | |
|---|---|
| Block | [[Cortex-M4 SCB|SCB]] |
| Offset | `0x004` |
| Access | R/W |
| In C (CMSIS) | `SCB->ICSR` |

## Bit fields
| Bits | Field |
|---|---|
| [31] | [[SCB_ICSR.NMIPENDSET|NMIPENDSET]] |
| [28] | [[SCB_ICSR.PENDSVSET|PENDSVSET]] |
| [27] | [[SCB_ICSR.PENDSVCLR|PENDSVCLR]] |
| [26] | [[SCB_ICSR.PENDSTSET|PENDSTSET]] |
| [25] | [[SCB_ICSR.PENDSTCLR|PENDSTCLR]] |
| [23] | [[SCB_ICSR.ISRPREEMPT|ISRPREEMPT]] |
| [22] | [[SCB_ICSR.ISRPENDING|ISRPENDING]] |
| [20:12] | [[SCB_ICSR.VECTPENDING|VECTPENDING]] |
| [11] | [[SCB_ICSR.RETTOBASE|RETTOBASE]] |
| [8:0] | [[SCB_ICSR.VECTACTIVE|VECTACTIVE]] |

## Related
- [[Cortex-M4 SCB]]

## My notes


## Sources
- CMSIS-Core `core_cm4.h` (STMicroelectronics/cmsis_core, CMSIS 6); ARM DDI 0403 (ARMv7-M Architecture Reference Manual)
