---
tags: [reference, register, stm32l412, usb]
status: stub
gen: fd76e0d912cb
---
# USB_SRAM_LPMCSR

**LPM control and status register**

| | |
|---|---|
| Peripheral | [[STM32L412 USB_SRAM|USB_SRAM]] |
| Offset | `0x054` |
| Address | USB_SRAM: `0x40006C54`, USB_FS: `0x40006854` |
| Reset value | `0x00000000` |

## Bit fields
| Bits | Field | Access | Description |
|---|---|---|---|
| [7:4] | [[USB_SRAM_LPMCSR.BESL|BESL]] | read-only | BESL value |
| [3] | [[USB_SRAM_LPMCSR.REMWAKE|REMWAKE]] | read-only | RemoteWake value |
| [1] | [[USB_SRAM_LPMCSR.LPMACK|LPMACK]] | read-write | LPM Token acknowledge enable |
| [0] | [[USB_SRAM_LPMCSR.LPMEN|LPMEN]] | read-write | LPM support enable |

## Related
- [[STM32L412 USB_SRAM]]

## My notes


## Sources
- `STM32L412.svd` (STM32CubeIDE device database); RM0394 (STM32L41xxx/42xxx/43xxx/44xxx/45xxx/46xxx reference manual)
