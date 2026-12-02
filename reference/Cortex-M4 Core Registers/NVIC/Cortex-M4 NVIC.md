---
tags: [reference, core-peripheral, cortex-m4, nvic]
status: stub
gen: 8bba262542e5
---
# Cortex-M4 NVIC

The Cortex-M4 core's **NVIC** registers. Base: `SCS_BASE + 0x0100UL)`.

| Offset | Register | Access | Description |
|---|---|---|---|
| `0x000` | [[NVIC_ISER|ISER[8U]]] | R/W | Interrupt Set Enable Register |
| `0x080` | [[NVIC_ICER|ICER[8U]]] | R/W | Interrupt Clear Enable Register |
| `0x100` | [[NVIC_ISPR|ISPR[8U]]] | R/W | Interrupt Set Pending Register |
| `0x180` | [[NVIC_ICPR|ICPR[8U]]] | R/W | Interrupt Clear Pending Register |
| `0x200` | [[NVIC_IABR|IABR[8U]]] | R/W | Interrupt Active bit Register |
| `0x300` | [[NVIC_IPR|IPR[240U]]] | R/W | Interrupt Priority Register (8Bit wide) |
| `0xE00` | [[NVIC_STIR|STIR]] | /W | Software Trigger Interrupt Register |

## Related
- [[Cortex-M4 Core Register Map]]
- [[NVIC]]

## My notes


## Sources
- CMSIS-Core `core_cm4.h` (STMicroelectronics/cmsis_core, CMSIS 6); ARM DDI 0403 (ARMv7-M Architecture Reference Manual)
