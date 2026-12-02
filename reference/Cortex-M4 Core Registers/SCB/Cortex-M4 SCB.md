---
tags: [reference, core-peripheral, cortex-m4, scb]
status: stub
gen: e3b0dd693da1
---
# Cortex-M4 SCB

The Cortex-M4 core's **SCB** registers. Base: `SCS_BASE + 0x0D00UL)`.

| Offset | Register | Access | Description |
|---|---|---|---|
| `0x000` | [[SCB_CPUID|CPUID]] | R/ | CPUID Base Register |
| `0x004` | [[SCB_ICSR|ICSR]] | R/W | Interrupt Control and State Register |
| `0x008` | [[SCB_VTOR|VTOR]] | R/W | Vector Table Offset Register |
| `0x00C` | [[SCB_AIRCR|AIRCR]] | R/W | Application Interrupt and Reset Control Register |
| `0x010` | [[SCB_SCR|SCR]] | R/W | System Control Register |
| `0x014` | [[SCB_CCR|CCR]] | R/W | Configuration Control Register |
| `0x018` | [[SCB_SHPR|SHPR[12U]]] | R/W | System Handlers Priority Registers (4-7, 8-11, 12-15) |
| `0x024` | [[SCB_SHCSR|SHCSR]] | R/W | System Handler Control and State Register |
| `0x028` | [[SCB_CFSR|CFSR]] | R/W | Configurable Fault Status Register |
| `0x02C` | [[SCB_HFSR|HFSR]] | R/W | HardFault Status Register |
| `0x030` | [[SCB_DFSR|DFSR]] | R/W | Debug Fault Status Register |
| `0x034` | [[SCB_MMFAR|MMFAR]] | R/W | MemManage Fault Address Register |
| `0x038` | [[SCB_BFAR|BFAR]] | R/W | BusFault Address Register |
| `0x03C` | [[SCB_AFSR|AFSR]] | R/W | Auxiliary Fault Status Register |
| `0x040` | [[SCB_ID_PFR|ID_PFR[2U]]] | R/ | Processor Feature Register |
| `0x048` | [[SCB_ID_DFR|ID_DFR]] | R/ | Debug Feature Register |
| `0x04C` | [[SCB_ID_AFR|ID_AFR]] | R/ | Auxiliary Feature Register |
| `0x050` | [[SCB_ID_MMFR|ID_MMFR[4U]]] | R/ | Memory Model Feature Register |
| `0x060` | [[SCB_ID_ISAR|ID_ISAR[5U]]] | R/ | Instruction Set Attributes Register |
| `0x088` | [[SCB_CPACR|CPACR]] | R/W | Coprocessor Access Control Register |
| `0x200` | [[SCB_STIR|STIR]] | /W | Software Triggered Interrupt Register |

## Related
- [[Cortex-M4 Core Register Map]]
- [[System Control Block]]

## My notes


## Sources
- CMSIS-Core `core_cm4.h` (STMicroelectronics/cmsis_core, CMSIS 6); ARM DDI 0403 (ARMv7-M Architecture Reference Manual)
