---
tags: [reference, register, stm32l412, usb]
status: stub
gen: bcdc6aa36c32
---
# USB_SRAM_ISTR

**interrupt status register**

| | |
|---|---|
| Peripheral | [[STM32L412 USB_SRAM|USB_SRAM]] |
| Offset | `0x044` |
| Address | USB_SRAM: `0x40006C44`, USB_FS: `0x40006844` |
| Reset value | `0x00000000` |

## Bit fields
| Bits | Field | Access | Description |
|---|---|---|---|
| [15] | [[USB_SRAM_ISTR.CTR|CTR]] | read-only | Correct transfer |
| [14] | [[USB_SRAM_ISTR.PMAOVR|PMAOVR]] | read-write | Packet memory area over / underrun |
| [13] | [[USB_SRAM_ISTR.ERR|ERR]] | read-write | Error |
| [12] | [[USB_SRAM_ISTR.WKUP|WKUP]] | read-write | Wakeup |
| [11] | [[USB_SRAM_ISTR.SUSP|SUSP]] | read-write | Suspend mode request |
| [10] | [[USB_SRAM_ISTR.RESET|RESET]] | read-write | reset request |
| [9] | [[USB_SRAM_ISTR.SOF|SOF]] | read-write | start of frame |
| [8] | [[USB_SRAM_ISTR.ESOF|ESOF]] | read-write | Expected start frame |
| [7] | [[USB_SRAM_ISTR.L1REQ|L1REQ]] | read-write | LPM L1 state request |
| [4] | [[USB_SRAM_ISTR.DIR|DIR]] | read-only | Direction of transaction |
| [3:0] | [[USB_SRAM_ISTR.EP_ID|EP_ID]] | read-only | Endpoint Identifier |

## Related
- [[STM32L412 USB_SRAM]]

## My notes


## Sources
- `STM32L412.svd` (STM32CubeIDE device database); RM0394 (STM32L41xxx/42xxx/43xxx/44xxx/45xxx/46xxx reference manual)
