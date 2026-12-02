---
tags: [reference, peripheral, stm32l412, rng]
status: stub
gen: 3f61e4055168
---
# STM32L412 RNG

**Random number generator** (RNG)

| | |
|---|---|
| Base address | `0x50060800` |
| Group | RNG |
| In C (CMSIS) | `RNG->REG` |

## Registers
| Offset | Register | Description | Reset |
|---|---|---|---|
| `+0x000` | [[RNG_CR|CR]] | control register | `0x00000000` |
| `+0x004` | [[RNG_SR|SR]] | status register | `0x00000000` |
| `+0x008` | [[RNG_DR|DR]] | data register | `0x00000000` |

## Related
- [[STM32L412 Register Map]]
- [[Random Number Generator]]

## My notes


## Sources
- `STM32L412.svd` (STM32CubeIDE device database); RM0394 (STM32L41xxx/42xxx/43xxx/44xxx/45xxx/46xxx reference manual)
