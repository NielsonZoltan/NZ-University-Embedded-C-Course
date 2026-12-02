---
tags: [reference, register, stm32l412, usb]
status: stub
gen: 6383c9d550c7
---
# USB_SRAM_COUNT7_RX

**Reception byte count 0**

| | |
|---|---|
| Peripheral | [[STM32L412 USB_SRAM|USB_SRAM]] |
| Offset | `0x08E` |
| Address | USB_SRAM: `0x40006C8E`, USB_FS: `0x4000688E` |
| Reset value | `0x00000000` |

## Bit fields
| Bits | Field | Access | Description |
|---|---|---|---|
| [15] | [[USB_SRAM_COUNT7_RX.BL_SIZE|BL_SIZE]] | read-write | Block size |
| [14:10] | [[USB_SRAM_COUNT7_RX.NUM_BLOCK|NUM_BLOCK]] | read-write | Number of blocks |
| [9:0] | [[USB_SRAM_COUNT7_RX.COUNT7_RX|COUNT7_RX]] | read-only | Reception byte count |

## Related
- [[STM32L412 USB_SRAM]]

## My notes


## Sources
- `STM32L412.svd` (STM32CubeIDE device database); RM0394 (STM32L41xxx/42xxx/43xxx/44xxx/45xxx/46xxx reference manual)
