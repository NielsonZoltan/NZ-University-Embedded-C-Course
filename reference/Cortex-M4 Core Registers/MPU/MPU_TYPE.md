---
tags: [reference, register, cortex-m4, mpu]
status: stub
gen: ffee17dddac0
---
# MPU_TYPE

**MPU Type Register**

| | |
|---|---|
| Block | [[Cortex-M4 MPU|MPU]] |
| Offset | `0x000` |
| Access | R/ |
| In C (CMSIS) | `MPU->TYPE` |

## Bit fields
| Bits | Field |
|---|---|
| [23:16] | [[MPU_TYPE.IREGION|IREGION]] |
| [15:8] | [[MPU_TYPE.DREGION|DREGION]] |
| [0] | [[MPU_TYPE.SEPARATE|SEPARATE]] |

## Related
- [[Cortex-M4 MPU]]

## My notes


## Sources
- CMSIS-Core `core_cm4.h` (STMicroelectronics/cmsis_core, CMSIS 6); ARM DDI 0403 (ARMv7-M Architecture Reference Manual)
