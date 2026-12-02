---
tags: [reference, register, cortex-m4, mpu]
status: stub
gen: 3816a604c6bc
---
# MPU_RBAR

**MPU Region Base Address Register**

| | |
|---|---|
| Block | [[Cortex-M4 MPU|MPU]] |
| Offset | `0x00C` |
| Access | R/W |
| In C (CMSIS) | `MPU->RBAR` |

## Bit fields
| Bits | Field |
|---|---|
| [31:5] | [[MPU_RBAR.ADDR|ADDR]] |
| [4] | [[MPU_RBAR.VALID|VALID]] |
| [3:0] | [[MPU_RBAR.REGION|REGION]] |

## Related
- [[Cortex-M4 MPU]]

## My notes


## Sources
- CMSIS-Core `core_cm4.h` (STMicroelectronics/cmsis_core, CMSIS 6); ARM DDI 0403 (ARMv7-M Architecture Reference Manual)
