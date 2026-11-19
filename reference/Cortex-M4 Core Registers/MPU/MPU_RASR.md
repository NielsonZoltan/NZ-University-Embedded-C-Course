---
tags: [reference, register, cortex-m4, mpu]
status: stub
gen: 5564dff2c799
---
# MPU_RASR

**MPU Region Attribute and Size Register**

| | |
|---|---|
| Block | [[Cortex-M4 MPU|MPU]] |
| Offset | `0x010` |
| Access | R/W |
| In C (CMSIS) | `MPU->RASR` |

## Bit fields
| Bits | Field |
|---|---|
| [28] | [[MPU_RASR.XN|XN]] |
| [26:24] | [[MPU_RASR.AP|AP]] |
| [21:19] | [[MPU_RASR.TEX|TEX]] |
| [18] | [[MPU_RASR.S|S]] |
| [17] | [[MPU_RASR.C|C]] |
| [31:16] | [[MPU_RASR.ATTRS|ATTRS]] |
| [16] | [[MPU_RASR.B|B]] |
| [15:8] | [[MPU_RASR.SRD|SRD]] |
| [5:1] | [[MPU_RASR.SIZE|SIZE]] |
| [0] | [[MPU_RASR.ENABLE|ENABLE]] |

## Related
- [[Cortex-M4 MPU]]

## My notes


## Sources
- CMSIS-Core `core_cm4.h` (STMicroelectronics/cmsis_core, CMSIS 6); ARM DDI 0403 (ARMv7-M Architecture Reference Manual)
