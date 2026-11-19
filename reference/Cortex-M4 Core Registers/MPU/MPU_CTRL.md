---
tags: [reference, register, cortex-m4, mpu]
status: stub
gen: 145a5aa26679
---
# MPU_CTRL

**MPU Control Register**

| | |
|---|---|
| Block | [[Cortex-M4 MPU|MPU]] |
| Offset | `0x004` |
| Access | R/W |
| In C (CMSIS) | `MPU->CTRL` |

## Bit fields
| Bits | Field |
|---|---|
| [2] | [[MPU_CTRL.PRIVDEFENA|PRIVDEFENA]] |
| [1] | [[MPU_CTRL.HFNMIENA|HFNMIENA]] |
| [0] | [[MPU_CTRL.ENABLE|ENABLE]] |

## Related
- [[Cortex-M4 MPU]]

## My notes


## Sources
- CMSIS-Core `core_cm4.h` (STMicroelectronics/cmsis_core, CMSIS 6); ARM DDI 0403 (ARMv7-M Architecture Reference Manual)
