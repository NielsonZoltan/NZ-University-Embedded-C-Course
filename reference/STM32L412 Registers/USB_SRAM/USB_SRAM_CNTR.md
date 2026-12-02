---
tags: [reference, register, stm32l412, usb]
status: stub
gen: 5bc4acc545ec
---
# USB_SRAM_CNTR

**control register**

| | |
|---|---|
| Peripheral | [[STM32L412 USB_SRAM|USB_SRAM]] |
| Offset | `0x040` |
| Address | USB_SRAM: `0x40006C40`, USB_FS: `0x40006840` |
| Reset value | `0x00000003` |
| Access | read-write |

## Bit fields
| Bits | Field | Access | Description |
|---|---|---|---|
| [15] | [[USB_SRAM_CNTR.CTRM|CTRM]] | read-write | Correct transfer interrupt mask |
| [14] | [[USB_SRAM_CNTR.PMAOVRM|PMAOVRM]] | read-write | Packet memory area over / underrun interrupt mask |
| [13] | [[USB_SRAM_CNTR.ERRM|ERRM]] | read-write | Error interrupt mask |
| [12] | [[USB_SRAM_CNTR.WKUPM|WKUPM]] | read-write | Wakeup interrupt mask |
| [11] | [[USB_SRAM_CNTR.SUSPM|SUSPM]] | read-write | Suspend mode interrupt mask |
| [10] | [[USB_SRAM_CNTR.RESETM|RESETM]] | read-write | USB reset interrupt mask |
| [9] | [[USB_SRAM_CNTR.SOFM|SOFM]] | read-write | Start of frame interrupt mask |
| [8] | [[USB_SRAM_CNTR.ESOFM|ESOFM]] | read-write | Expected start of frame interrupt mask |
| [7] | [[USB_SRAM_CNTR.L1REQM|L1REQM]] | read-write | LPM L1 state request interrupt mask |
| [5] | [[USB_SRAM_CNTR.L1RESUME|L1RESUME]] | read-write | LPM L1 Resume request |
| [4] | [[USB_SRAM_CNTR.RESUME|RESUME]] | read-write | Resume request |
| [3] | [[USB_SRAM_CNTR.FSUSP|FSUSP]] | read-write | Force suspend |
| [2] | [[USB_SRAM_CNTR.LPMODE|LPMODE]] | read-write | Low-power mode |
| [1] | [[USB_SRAM_CNTR.PDWN|PDWN]] | read-write | Power down |
| [0] | [[USB_SRAM_CNTR.FRES|FRES]] | read-write | Force USB Reset |

## Related
- [[STM32L412 USB_SRAM]]

## My notes


## Sources
- `STM32L412.svd` (STM32CubeIDE device database); RM0394 (STM32L41xxx/42xxx/43xxx/44xxx/45xxx/46xxx reference manual)
