---
tags: [reference, register, stm32l412, tsc]
status: stub
gen: fdf67174f974
---
# TSC_CR

**control register**

| | |
|---|---|
| Peripheral | [[STM32L412 TSC|TSC]] |
| Offset | `0x000` |
| Address | TSC: `0x40024000` |
| Reset value | `0x00000000` |
| Access | read-write |
| In C (CMSIS) | `TSC->CR` |

## Bit fields
| Bits | Field | Access | Description |
|---|---|---|---|
| [31:28] | [[TSC_CR.CTPH|CTPH]] | read-write | Charge transfer pulse high |
| [27:24] | [[TSC_CR.CTPL|CTPL]] | read-write | Charge transfer pulse low |
| [23:17] | [[TSC_CR.SSD|SSD]] | read-write | Spread spectrum deviation |
| [16] | [[TSC_CR.SSE|SSE]] | read-write | Spread spectrum enable |
| [15] | [[TSC_CR.SSPSC|SSPSC]] | read-write | Spread spectrum prescaler |
| [14:12] | [[TSC_CR.PGPSC|PGPSC]] | read-write | pulse generator prescaler |
| [7:5] | [[TSC_CR.MCV|MCV]] | read-write | Max count value |
| [4] | [[TSC_CR.IODEF|IODEF]] | read-write | I/O Default mode |
| [3] | [[TSC_CR.SYNCPOL|SYNCPOL]] | read-write | Synchronization pin polarity |
| [2] | [[TSC_CR.AM|AM]] | read-write | Acquisition mode |
| [1] | [[TSC_CR.START|START]] | read-write | Start a new acquisition |
| [0] | [[TSC_CR.TSCE|TSCE]] | read-write | Touch sensing controller enable |

## Related
- [[STM32L412 TSC]]

## My notes


## Sources
- `STM32L412.svd` (STM32CubeIDE device database); RM0394 (STM32L41xxx/42xxx/43xxx/44xxx/45xxx/46xxx reference manual)
