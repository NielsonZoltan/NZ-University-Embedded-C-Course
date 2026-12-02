---
tags: [reference, register, cortex-m4, itm]
status: stub
gen: 906f8515b48e
---
# ITM_LSR

**Lock Status Register**

| | |
|---|---|
| Block | [[Cortex-M4 ITM|ITM]] |
| Offset | `0xFB4` |
| Access | R/ |
| In C (CMSIS) | `ITM->LSR` |

## Bit fields
| Bits | Field |
|---|---|
| [2] | [[ITM_LSR.BYTEACC|BYTEACC]] |
| [1] | [[ITM_LSR.ACCESS|ACCESS]] |
| [0] | [[ITM_LSR.PRESENT|PRESENT]] |

## Related
- [[Cortex-M4 ITM]]

## My notes


## Sources
- CMSIS-Core `core_cm4.h` (STMicroelectronics/cmsis_core, CMSIS 6); ARM DDI 0403 (ARMv7-M Architecture Reference Manual)
