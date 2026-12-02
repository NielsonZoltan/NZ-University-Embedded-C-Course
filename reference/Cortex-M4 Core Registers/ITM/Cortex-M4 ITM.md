---
tags: [reference, core-peripheral, cortex-m4, itm]
status: stub
gen: 5926a49e2b62
---
# Cortex-M4 ITM

The Cortex-M4 core's **ITM** registers. Base: `0xE0000000UL)`.

| Offset | Register | Access | Description |
|---|---|---|---|
| `0x000` | [[ITM_u8|u8]] | /W | Stimulus Port 8-bit |
| `0x000` | [[ITM_u16|u16]] | /W | Stimulus Port 16-bit |
| `0x000` | [[ITM_u32|u32]] | /W | Stimulus Port 32-bit |
| `0xE00` | [[ITM_TER|TER]] | R/W | Trace Enable Register |
| `0xE40` | [[ITM_TPR|TPR]] | R/W | Trace Privilege Register |
| `0xE80` | [[ITM_TCR|TCR]] | R/W | Trace Control Register |
| `0xFB0` | [[ITM_LAR|LAR]] | /W | Lock Access Register |
| `0xFB4` | [[ITM_LSR|LSR]] | R/ | Lock Status Register |

## Related
- [[Cortex-M4 Core Register Map]]
- [[ITM]]

## My notes


## Sources
- CMSIS-Core `core_cm4.h` (STMicroelectronics/cmsis_core, CMSIS 6); ARM DDI 0403 (ARMv7-M Architecture Reference Manual)
