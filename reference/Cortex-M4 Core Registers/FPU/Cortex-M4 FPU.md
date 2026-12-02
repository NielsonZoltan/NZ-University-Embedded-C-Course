---
tags: [reference, core-peripheral, cortex-m4, fpu]
status: stub
gen: af032a89f68d
---
# Cortex-M4 FPU

The Cortex-M4 core's **FPU** registers. Base: `SCS_BASE + 0x0F30UL)`.

| Offset | Register | Access | Description |
|---|---|---|---|
| `0x004` | [[FPU_FPCCR|FPCCR]] | R/W | Floating-Point Context Control Register |
| `0x008` | [[FPU_FPCAR|FPCAR]] | R/W | Floating-Point Context Address Register |
| `0x00C` | [[FPU_FPDSCR|FPDSCR]] | R/W | Floating-Point Default Status Control Register |
| `0x010` | [[FPU_MVFR0|MVFR0]] | R/ | Media and VFP Feature Register 0 |
| `0x014` | [[FPU_MVFR1|MVFR1]] | R/ | Media and VFP Feature Register 1 |
| `0x018` | [[FPU_MVFR2|MVFR2]] | R/ | Media and VFP Feature Register 2 |

## Related
- [[Cortex-M4 Core Register Map]]
- [[Floating-Point Unit]]

## My notes


## Sources
- CMSIS-Core `core_cm4.h` (STMicroelectronics/cmsis_core, CMSIS 6); ARM DDI 0403 (ARMv7-M Architecture Reference Manual)
