---
tags: [reference, register, stm32l412, crc]
status: stub
gen: 5da067c05f9a
---
# CRC_DR

**Data register**

| | |
|---|---|
| Peripheral | [[STM32L412 CRC|CRC]] |
| Offset | `0x000` |
| Address | CRC: `0x40023000` |
| Reset value | `0xFFFFFFFF` |
| Access | read-write |
| In C (CMSIS) | `CRC->DR` |

## Bit fields
| Bits | Field | Access | Description |
|---|---|---|---|
| [31:0] | [[CRC_DR.DR|DR]] | read-write | Data register bits |

## Driver functions that use it
[[LL_CRC_FeedData16]], [[LL_CRC_FeedData32]], [[LL_CRC_FeedData8]], [[LL_CRC_ReadData16]], [[LL_CRC_ReadData32]], [[LL_CRC_ReadData7]], [[LL_CRC_ReadData8]]

## Related
- [[STM32L412 CRC]]

## My notes


## Sources
- `STM32L412.svd` (STM32CubeIDE device database); RM0394 (STM32L41xxx/42xxx/43xxx/44xxx/45xxx/46xxx reference manual)
