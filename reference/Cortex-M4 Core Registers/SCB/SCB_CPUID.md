---
tags: [reference, register, cortex-m4, scb]
status: stub
gen: 4cc1fd9e4c7a
---
# SCB_CPUID

**CPUID Base Register**

| | |
|---|---|
| Block | [[Cortex-M4 SCB|SCB]] |
| Offset | `0x000` |
| Access | R/ |
| In C (CMSIS) | `SCB->CPUID` |

## Bit fields
| Bits | Field |
|---|---|
| [31:24] | [[SCB_CPUID.IMPLEMENTER|IMPLEMENTER]] |
| [23:20] | [[SCB_CPUID.VARIANT|VARIANT]] |
| [19:16] | [[SCB_CPUID.ARCHITECTURE|ARCHITECTURE]] |
| [15:4] | [[SCB_CPUID.PARTNO|PARTNO]] |
| [3:0] | [[SCB_CPUID.REVISION|REVISION]] |

## Related
- [[Cortex-M4 SCB]]

## My notes


## Sources
- CMSIS-Core `core_cm4.h` (STMicroelectronics/cmsis_core, CMSIS 6); ARM DDI 0403 (ARMv7-M Architecture Reference Manual)
