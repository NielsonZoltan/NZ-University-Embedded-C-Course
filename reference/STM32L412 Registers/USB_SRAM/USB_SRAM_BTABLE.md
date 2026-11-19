---
tags: [reference, register, stm32l412, usb]
status: stub
gen: f1b2f37b5e75
---
# USB_SRAM_BTABLE

**Buffer table address**

| | |
|---|---|
| Peripheral | [[STM32L412 USB_SRAM|USB_SRAM]] |
| Offset | `0x050` |
| Address | USB_SRAM: `0x40006C50`, USB_FS: `0x40006850` |
| Reset value | `0x00000000` |
| Access | read-write |

## Bit fields
| Bits | Field | Access | Description |
|---|---|---|---|
| [15:3] | [[USB_SRAM_BTABLE.BTABLE|BTABLE]] | read-write | Buffer table |

## Related
- [[STM32L412 USB_SRAM]]

## My notes


## Sources
- `STM32L412.svd` (STM32CubeIDE device database); RM0394 (STM32L41xxx/42xxx/43xxx/44xxx/45xxx/46xxx reference manual)
