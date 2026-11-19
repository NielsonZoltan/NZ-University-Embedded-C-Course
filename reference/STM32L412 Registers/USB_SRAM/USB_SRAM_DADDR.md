---
tags: [reference, register, stm32l412, usb]
status: stub
gen: 87d218dd9f73
---
# USB_SRAM_DADDR

**device address**

| | |
|---|---|
| Peripheral | [[STM32L412 USB_SRAM|USB_SRAM]] |
| Offset | `0x04C` |
| Address | USB_SRAM: `0x40006C4C`, USB_FS: `0x4000684C` |
| Reset value | `0x00000000` |
| Access | read-write |

## Bit fields
| Bits | Field | Access | Description |
|---|---|---|---|
| [7] | [[USB_SRAM_DADDR.EF|EF]] | read-write | Enable function |
| [6:0] | [[USB_SRAM_DADDR.ADD|ADD]] | read-write | Device address |

## Related
- [[STM32L412 USB_SRAM]]

## My notes


## Sources
- `STM32L412.svd` (STM32CubeIDE device database); RM0394 (STM32L41xxx/42xxx/43xxx/44xxx/45xxx/46xxx reference manual)
