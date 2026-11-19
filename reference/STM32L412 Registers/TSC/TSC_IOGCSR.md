---
tags: [reference, register, stm32l412, tsc]
status: stub
gen: e4d04759cc83
---
# TSC_IOGCSR

**I/O group control status register**

| | |
|---|---|
| Peripheral | [[STM32L412 TSC|TSC]] |
| Offset | `0x030` |
| Address | TSC: `0x40024030` |
| Reset value | `0x00000000` |
| In C (CMSIS) | `TSC->IOGCSR` |

## Bit fields
| Bits | Field | Access | Description |
|---|---|---|---|
| [22] | [[TSC_IOGCSR.G7S|G7S]] | read-only | Analog I/O group x status |
| [21] | [[TSC_IOGCSR.G6S|G6S]] | read-only | Analog I/O group x status |
| [20] | [[TSC_IOGCSR.G5S|G5S]] | read-only | Analog I/O group x status |
| [19] | [[TSC_IOGCSR.G4S|G4S]] | read-only | Analog I/O group x status |
| [18] | [[TSC_IOGCSR.G3S|G3S]] | read-only | Analog I/O group x status |
| [17] | [[TSC_IOGCSR.G2S|G2S]] | read-only | Analog I/O group x status |
| [16] | [[TSC_IOGCSR.G1S|G1S]] | read-only | Analog I/O group x status |
| [6] | [[TSC_IOGCSR.G7E|G7E]] | read-write | Analog I/O group x enable |
| [5] | [[TSC_IOGCSR.G6E|G6E]] | read-write | Analog I/O group x enable |
| [4] | [[TSC_IOGCSR.G5E|G5E]] | read-write | Analog I/O group x enable |
| [3] | [[TSC_IOGCSR.G4E|G4E]] | read-write | Analog I/O group x enable |
| [2] | [[TSC_IOGCSR.G3E|G3E]] | read-write | Analog I/O group x enable |
| [1] | [[TSC_IOGCSR.G2E|G2E]] | read-write | Analog I/O group x enable |
| [0] | [[TSC_IOGCSR.G1E|G1E]] | read-write | Analog I/O group x enable |

## Related
- [[STM32L412 TSC]]

## My notes


## Sources
- `STM32L412.svd` (STM32CubeIDE device database); RM0394 (STM32L41xxx/42xxx/43xxx/44xxx/45xxx/46xxx reference manual)
