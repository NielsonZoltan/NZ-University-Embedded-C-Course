---
tags: [reference, register, stm32l412, usb]
status: stub
gen: e7ffb5d63178
---
# USB_SRAM_BCDR

**Battery charging detector**

| | |
|---|---|
| Peripheral | [[STM32L412 USB_SRAM|USB_SRAM]] |
| Offset | `0x058` |
| Address | USB_SRAM: `0x40006C58`, USB_FS: `0x40006858` |
| Reset value | `0x00000000` |

## Bit fields
| Bits | Field | Access | Description |
|---|---|---|---|
| [15] | [[USB_SRAM_BCDR.DPPU|DPPU]] | read-write | DP pull-up control |
| [7] | [[USB_SRAM_BCDR.PS2DET|PS2DET]] | read-only | DM pull-up detection status |
| [6] | [[USB_SRAM_BCDR.SDET|SDET]] | read-only | Secondary detection (SD) status |
| [5] | [[USB_SRAM_BCDR.PDET|PDET]] | read-only | Primary detection (PD) status |
| [4] | [[USB_SRAM_BCDR.DCDET|DCDET]] | read-only | Data contact detection (DCD) status |
| [3] | [[USB_SRAM_BCDR.SDEN|SDEN]] | read-write | Secondary detection (SD) mode enable |
| [2] | [[USB_SRAM_BCDR.PDEN|PDEN]] | read-write | Primary detection (PD) mode enable |
| [1] | [[USB_SRAM_BCDR.DCDEN|DCDEN]] | read-write | Data contact detection (DCD) mode enable |
| [0] | [[USB_SRAM_BCDR.BCDEN|BCDEN]] | read-write | Battery charging detector (BCD) enable |

## Related
- [[STM32L412 USB_SRAM]]

## My notes


## Sources
- `STM32L412.svd` (STM32CubeIDE device database); RM0394 (STM32L41xxx/42xxx/43xxx/44xxx/45xxx/46xxx reference manual)
