---
tags: [reference, peripheral, stm32l412, usb]
status: stub
gen: 2b752c42c327
---
# STM32L412 USB_FS

**Universal serial bus full-speed device interface** (USB_FS)

| | |
|---|---|
| Base address | `0x40006800` |
| Group | USB |
| Same registers as | [[STM32L412 USB_SRAM|USB_SRAM]] |

## Registers
| Offset | Register | Description | Reset |
|---|---|---|---|
| `+0x000` | [[USB_SRAM_EP0R|EP0R]] | endpoint 0 register | `0x00000000` |
| `+0x004` | [[USB_SRAM_EP1R|EP1R]] | endpoint 1 register | `0x00000000` |
| `+0x008` | [[USB_SRAM_EP2R|EP2R]] | endpoint 2 register | `0x00000000` |
| `+0x00C` | [[USB_SRAM_EP3R|EP3R]] | endpoint 3 register | `0x00000000` |
| `+0x010` | [[USB_SRAM_EP4R|EP4R]] | endpoint 4 register | `0x00000000` |
| `+0x014` | [[USB_SRAM_EP5R|EP5R]] | endpoint 5 register | `0x00000000` |
| `+0x018` | [[USB_SRAM_EP6R|EP6R]] | endpoint 6 register | `0x00000000` |
| `+0x01C` | [[USB_SRAM_EP7R|EP7R]] | endpoint 7 register | `0x00000000` |
| `+0x040` | [[USB_SRAM_CNTR|CNTR]] | control register | `0x00000003` |
| `+0x044` | [[USB_SRAM_ISTR|ISTR]] | interrupt status register | `0x00000000` |
| `+0x048` | [[USB_SRAM_FNR|FNR]] | frame number register | `0x00000000` |
| `+0x04C` | [[USB_SRAM_DADDR|DADDR]] | device address | `0x00000000` |
| `+0x050` | [[USB_SRAM_BTABLE|BTABLE]] | Buffer table address | `0x00000000` |
| `+0x052` | [[USB_SRAM_COUNT0_TX|COUNT0_TX]] | Transmission byte count 0 | `0x00000000` |
| `+0x054` | [[USB_SRAM_LPMCSR|LPMCSR]] | LPM control and status register | `0x00000000` |
| `+0x054` | [[USB_SRAM_ADDR0_RX|ADDR0_RX]] | Reception buffer address 0 | `0x00000000` |
| `+0x056` | [[USB_SRAM_COUNT0_RX|COUNT0_RX]] | Reception byte count 0 | `0x00000000` |
| `+0x058` | [[USB_SRAM_BCDR|BCDR]] | Battery charging detector | `0x00000000` |
| `+0x05A` | [[USB_SRAM_COUNT1_TX|COUNT1_TX]] | Transmission byte count 0 | `0x00000000` |
| `+0x05C` | [[USB_SRAM_ADDR1_RX|ADDR1_RX]] | Reception buffer address 0 | `0x00000000` |
| `+0x05E` | [[USB_SRAM_COUNT1_RX|COUNT1_RX]] | Reception byte count 0 | `0x00000000` |
| `+0x060` | [[USB_SRAM_ADDR2_TX|ADDR2_TX]] | Transmission buffer address 2 | `0x00000000` |
| `+0x062` | [[USB_SRAM_COUNT2_TX|COUNT2_TX]] | Transmission byte count 0 | `0x00000000` |
| `+0x064` | [[USB_SRAM_ADDR2_RX|ADDR2_RX]] | Reception buffer address 0 | `0x00000000` |
| `+0x066` | [[USB_SRAM_COUNT2_RX|COUNT2_RX]] | Reception byte count 0 | `0x00000000` |
| `+0x068` | [[USB_SRAM_ADDR3_TX|ADDR3_TX]] | Transmission buffer address 3 | `0x00000000` |
| `+0x06A` | [[USB_SRAM_COUNT3_TX|COUNT3_TX]] | Transmission byte count 0 | `0x00000000` |
| `+0x06C` | [[USB_SRAM_ADDR3_RX|ADDR3_RX]] | Reception buffer address 0 | `0x00000000` |
| `+0x06E` | [[USB_SRAM_COUNT3_RX|COUNT3_RX]] | Reception byte count 0 | `0x00000000` |
| `+0x070` | [[USB_SRAM_ADDR4_TX|ADDR4_TX]] | Transmission buffer address 0 | `0x00000000` |
| `+0x072` | [[USB_SRAM_COUNT4_TX|COUNT4_TX]] | Transmission byte count 0 | `0x00000000` |
| `+0x074` | [[USB_SRAM_ADDR4_RX|ADDR4_RX]] | Reception buffer address 0 | `0x00000000` |
| `+0x076` | [[USB_SRAM_COUNT4_RX|COUNT4_RX]] | Reception byte count 0 | `0x00000000` |
| `+0x078` | [[USB_SRAM_ADDR5_TX|ADDR5_TX]] | Transmission buffer address 0 | `0x00000000` |
| `+0x07A` | [[USB_SRAM_COUNT5_TX|COUNT5_TX]] | Transmission byte count 0 | `0x00000000` |
| `+0x07C` | [[USB_SRAM_ADDR5_RX|ADDR5_RX]] | Reception buffer address 0 | `0x00000000` |
| `+0x07E` | [[USB_SRAM_COUNT5_RX|COUNT5_RX]] | Reception byte count 0 | `0x00000000` |
| `+0x080` | [[USB_SRAM_ADDR6_TX|ADDR6_TX]] | Transmission buffer address 0 | `0x00000000` |
| `+0x082` | [[USB_SRAM_COUNT6_TX|COUNT6_TX]] | Transmission byte count 0 | `0x00000000` |
| `+0x084` | [[USB_SRAM_ADDR6_RX|ADDR6_RX]] | Reception buffer address 0 | `0x00000000` |
| `+0x086` | [[USB_SRAM_COUNT6_RX|COUNT6_RX]] | Reception byte count 0 | `0x00000000` |
| `+0x088` | [[USB_SRAM_ADDR7_TX|ADDR7_TX]] | Transmission buffer address 0 | `0x00000000` |
| `+0x08A` | [[USB_SRAM_COUNT7_TX|COUNT7_TX]] | Transmission byte count 0 | `0x00000000` |
| `+0x08C` | [[USB_SRAM_ADDR7_RX|ADDR7_RX]] | Reception buffer address 0 | `0x00000000` |
| `+0x08E` | [[USB_SRAM_COUNT7_RX|COUNT7_RX]] | Reception byte count 0 | `0x00000000` |

## Related
- [[STM32L412 Register Map]]
- [[USB]]

## My notes


## Sources
- `STM32L412.svd` (STM32CubeIDE device database); RM0394 (STM32L41xxx/42xxx/43xxx/44xxx/45xxx/46xxx reference manual)
