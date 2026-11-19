---
tags: [reference, register, cortex-m4, scb]
status: stub
gen: 177609e455d6
---
# SCB_AIRCR

**Application Interrupt and Reset Control Register**

| | |
|---|---|
| Block | [[Cortex-M4 SCB|SCB]] |
| Offset | `0x00C` |
| Access | R/W |
| In C (CMSIS) | `SCB->AIRCR` |

## Bit fields
| Bits | Field |
|---|---|
| [31:16] | [[SCB_AIRCR.VECTKEY|VECTKEY]] |
| [31:16] | [[SCB_AIRCR.VECTKEYSTAT|VECTKEYSTAT]] |
| [15] | [[SCB_AIRCR.ENDIANNESS|ENDIANNESS]] |
| [10:8] | [[SCB_AIRCR.PRIGROUP|PRIGROUP]] |
| [2] | [[SCB_AIRCR.SYSRESETREQ|SYSRESETREQ]] |
| [1] | [[SCB_AIRCR.VECTCLRACTIVE|VECTCLRACTIVE]] |
| [0] | [[SCB_AIRCR.VECTRESET|VECTRESET]] |

## Related
- [[Cortex-M4 SCB]]

## My notes


## Sources
- CMSIS-Core `core_cm4.h` (STMicroelectronics/cmsis_core, CMSIS 6); ARM DDI 0403 (ARMv7-M Architecture Reference Manual)
