---
tags: [reference, register, stm32l412, usb]
status: stub
gen: 1465db3d30c6
---
# USB_SRAM_COUNT6_RX

**Reception byte count 0**

| | |
|---|---|
| Peripheral | [[STM32L412 USB_SRAM|USB_SRAM]] |
| Offset | `0x086` |
| Address | USB_SRAM: `0x40006C86`, USB_FS: `0x40006886` |
| Reset value | `0x00000000` |

## Bit fields
| Bits | Field | Access | Description |
|---|---|---|---|
| [15] | [[USB_SRAM_COUNT6_RX.BL_SIZE|BL_SIZE]] | read-write | Block size |
| [14:10] | [[USB_SRAM_COUNT6_RX.NUM_BLOCK|NUM_BLOCK]] | read-write | Number of blocks |
| [9:0] | [[USB_SRAM_COUNT6_RX.COUNT6_RX|COUNT6_RX]] | read-only | Reception byte count |

## Related
- [[STM32L412 USB_SRAM]]

## My notes


## Sources
- `STM32L412.svd` (STM32CubeIDE device database); RM0394 (STM32L41xxx/42xxx/43xxx/44xxx/45xxx/46xxx reference manual)
