---
tags: [reference, peripheral, stm32l412, firewall]
status: stub
gen: ad4e6cc1c4bf
---
# STM32L412 FIREWALL

**Firewall** (FIREWALL)

| | |
|---|---|
| Base address | `0x40011C00` |
| Group | Firewall |
| In C (CMSIS) | `FIREWALL->REG` |

## Registers
| Offset | Register | Description | Reset |
|---|---|---|---|
| `+0x000` | [[FIREWALL_CSSA|CSSA]] | Code segment start address | `0x00000000` |
| `+0x004` | [[FIREWALL_CSL|CSL]] | Code segment length | `0x00000000` |
| `+0x008` | [[FIREWALL_NVDSSA|NVDSSA]] | Non-volatile data segment start address | `0x00000000` |
| `+0x00C` | [[FIREWALL_NVDSL|NVDSL]] | Non-volatile data segment length | `0x00000000` |
| `+0x010` | [[FIREWALL_VDSSA|VDSSA]] | Volatile data segment start address | `0x00000000` |
| `+0x014` | [[FIREWALL_VDSL|VDSL]] | Volatile data segment length | `0x00000000` |
| `+0x020` | [[FIREWALL_CR|CR]] | Configuration register | `0x00000000` |

## Related
- [[STM32L412 Register Map]]
- [[Firewall (STM32)]]

## My notes


## Sources
- `STM32L412.svd` (STM32CubeIDE device database); RM0394 (STM32L41xxx/42xxx/43xxx/44xxx/45xxx/46xxx reference manual)
