---
tags: [reference, register, stm32l412, usb]
status: stub
gen: 3a79b5c8dc2c
---
# USB_SRAM_FNR

**frame number register**

| | |
|---|---|
| Peripheral | [[STM32L412 USB_SRAM|USB_SRAM]] |
| Offset | `0x048` |
| Address | USB_SRAM: `0x40006C48`, USB_FS: `0x40006848` |
| Reset value | `0x00000000` |
| Access | read-only |

## Bit fields
| Bits | Field | Access | Description |
|---|---|---|---|
| [15] | [[USB_SRAM_FNR.RXDP|RXDP]] | read-only | Receive data + line status |
| [14] | [[USB_SRAM_FNR.RXDM|RXDM]] | read-only | Receive data - line status |
| [13] | [[USB_SRAM_FNR.LCK|LCK]] | read-only | Locked |
| [12:11] | [[USB_SRAM_FNR.LSOF|LSOF]] | read-only | Lost SOF |
| [10:0] | [[USB_SRAM_FNR.FN|FN]] | read-only | Frame number |

## Related
- [[STM32L412 USB_SRAM]]

## My notes


## Sources
- `STM32L412.svd` (STM32CubeIDE device database); RM0394 (STM32L41xxx/42xxx/43xxx/44xxx/45xxx/46xxx reference manual)
