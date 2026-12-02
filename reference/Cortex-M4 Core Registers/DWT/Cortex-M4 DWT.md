---
tags: [reference, core-peripheral, cortex-m4, dwt]
status: stub
gen: c70ef546effa
---
# Cortex-M4 DWT

The Cortex-M4 core's **DWT** registers. Base: `0xE0001000UL)`.

| Offset | Register | Access | Description |
|---|---|---|---|
| `0x000` | [[DWT_CTRL|CTRL]] | R/W | Control Register |
| `0x004` | [[DWT_CYCCNT|CYCCNT]] | R/W | Cycle Count Register |
| `0x008` | [[DWT_CPICNT|CPICNT]] | R/W | CPI Count Register |
| `0x00C` | [[DWT_EXCCNT|EXCCNT]] | R/W | Exception Overhead Count Register |
| `0x010` | [[DWT_SLEEPCNT|SLEEPCNT]] | R/W | Sleep Count Register |
| `0x014` | [[DWT_LSUCNT|LSUCNT]] | R/W | LSU Count Register |
| `0x018` | [[DWT_FOLDCNT|FOLDCNT]] | R/W | Folded-instruction Count Register |
| `0x01C` | [[DWT_PCSR|PCSR]] | R/ | Program Counter Sample Register |
| `0x020` | [[DWT_COMP0|COMP0]] | R/W | Comparator Register 0 |
| `0x024` | [[DWT_MASK0|MASK0]] | R/W | Mask Register 0 |
| `0x028` | [[DWT_FUNCTION0|FUNCTION0]] | R/W | Function Register 0 |
| `0x030` | [[DWT_COMP1|COMP1]] | R/W | Comparator Register 1 |
| `0x034` | [[DWT_MASK1|MASK1]] | R/W | Mask Register 1 |
| `0x038` | [[DWT_FUNCTION1|FUNCTION1]] | R/W | Function Register 1 |
| `0x040` | [[DWT_COMP2|COMP2]] | R/W | Comparator Register 2 |
| `0x044` | [[DWT_MASK2|MASK2]] | R/W | Mask Register 2 |
| `0x048` | [[DWT_FUNCTION2|FUNCTION2]] | R/W | Function Register 2 |
| `0x050` | [[DWT_COMP3|COMP3]] | R/W | Comparator Register 3 |
| `0x054` | [[DWT_MASK3|MASK3]] | R/W | Mask Register 3 |
| `0x058` | [[DWT_FUNCTION3|FUNCTION3]] | R/W | Function Register 3 |

## Related
- [[Cortex-M4 Core Register Map]]
- [[DWT]]

## My notes


## Sources
- CMSIS-Core `core_cm4.h` (STMicroelectronics/cmsis_core, CMSIS 6); ARM DDI 0403 (ARMv7-M Architecture Reference Manual)
