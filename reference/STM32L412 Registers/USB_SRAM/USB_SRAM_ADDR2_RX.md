---
tags: [reference, register, stm32l412, usb]
status: stub
gen: 7bfb5337f40f
---
# USB_SRAM_ADDR2_RX

**Reception buffer address 0**

| | |
|---|---|
| Peripheral | [[STM32L412 USB_SRAM|USB_SRAM]] |
| Offset | `0x064` |
| Address | USB_SRAM: `0x40006C64`, USB_FS: `0x40006864` |
| Reset value | `0x00000000` |
| Access | read-write |

## Bit fields
| Bits | Field | Access | Description |
|---|---|---|---|
| [15:1] | [[USB_SRAM_ADDR2_RX.ADDR2_RX|ADDR2_RX]] | read-write | Reception buffer address |

## Related
- [[STM32L412 USB_SRAM]]

## My notes


## Sources
- `STM32L412.svd` (STM32CubeIDE device database); RM0394 (STM32L41xxx/42xxx/43xxx/44xxx/45xxx/46xxx reference manual)
