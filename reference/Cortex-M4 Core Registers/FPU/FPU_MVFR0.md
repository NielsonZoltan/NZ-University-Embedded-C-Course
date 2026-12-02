---
tags: [reference, register, cortex-m4, fpu]
status: stub
gen: 655c57c4c814
---
# FPU_MVFR0

**Media and VFP Feature Register 0**

| | |
|---|---|
| Block | [[Cortex-M4 FPU|FPU]] |
| Offset | `0x010` |
| Access | R/ |
| In C (CMSIS) | `FPU->MVFR0` |

## Bit fields
| Bits | Field |
|---|---|
| [31:28] | [[FPU_MVFR0.FPRound|FPRound]] |
| [27:24] | [[FPU_MVFR0.FPShortvec|FPShortvec]] |
| [23:20] | [[FPU_MVFR0.FPSqrt|FPSqrt]] |
| [19:16] | [[FPU_MVFR0.FPDivide|FPDivide]] |
| [15:12] | [[FPU_MVFR0.FPExceptrap|FPExceptrap]] |
| [11:8] | [[FPU_MVFR0.FPDP|FPDP]] |
| [7:4] | [[FPU_MVFR0.FPSP|FPSP]] |
| [3:0] | [[FPU_MVFR0.SIMDReg|SIMDReg]] |

## Related
- [[Cortex-M4 FPU]]

## My notes


## Sources
- CMSIS-Core `core_cm4.h` (STMicroelectronics/cmsis_core, CMSIS 6); ARM DDI 0403 (ARMv7-M Architecture Reference Manual)
