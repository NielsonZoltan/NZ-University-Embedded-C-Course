---
tags: [reference, register, stm32l412, usb]
status: stub
gen: b70ead18fcad
---
# USB_SRAM_EP3R

**endpoint 3 register**

| | |
|---|---|
| Peripheral | [[STM32L412 USB_SRAM|USB_SRAM]] |
| Offset | `0x00C` |
| Address | USB_SRAM: `0x40006C0C`, USB_FS: `0x4000680C` |
| Reset value | `0x00000000` |
| Access | read-write |

## Bit fields
| Bits | Field | Access | Description |
|---|---|---|---|
| [15] | [[USB_SRAM_EP3R.CTR_RX|CTR_RX]] | read-write | Correct transfer for reception |
| [14] | [[USB_SRAM_EP3R.DTOG_RX|DTOG_RX]] | read-write | Data Toggle, for reception transfers |
| [13:12] | [[USB_SRAM_EP3R.STAT_RX|STAT_RX]] | read-write | Status bits, for reception transfers |
| [11] | [[USB_SRAM_EP3R.SETUP|SETUP]] | read-write | Setup transaction completed |
| [10:9] | [[USB_SRAM_EP3R.EP_TYPE|EP_TYPE]] | read-write | Endpoint type |
| [8] | [[USB_SRAM_EP3R.EP_KIND|EP_KIND]] | read-write | Endpoint kind |
| [7] | [[USB_SRAM_EP3R.CTR_TX|CTR_TX]] | read-write | Correct Transfer for transmission |
| [6] | [[USB_SRAM_EP3R.DTOG_TX|DTOG_TX]] | read-write | Data Toggle, for transmission transfers |
| [5:4] | [[USB_SRAM_EP3R.STAT_TX|STAT_TX]] | read-write | Status bits, for transmission transfers |
| [3:0] | [[USB_SRAM_EP3R.EA|EA]] | read-write | Endpoint address |

## Related
- [[STM32L412 USB_SRAM]]

## My notes


## Sources
- `STM32L412.svd` (STM32CubeIDE device database); RM0394 (STM32L41xxx/42xxx/43xxx/44xxx/45xxx/46xxx reference manual)
