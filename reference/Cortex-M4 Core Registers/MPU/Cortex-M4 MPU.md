---
tags: [reference, core-peripheral, cortex-m4, mpu]
status: stub
gen: 059ce6d7fe29
---
# Cortex-M4 MPU

The Cortex-M4 core's **MPU** registers. Base: `SCS_BASE + 0x0D90UL)`.

| Offset | Register | Access | Description |
|---|---|---|---|
| `0x000` | [[MPU_TYPE|TYPE]] | R/ | MPU Type Register |
| `0x004` | [[MPU_CTRL|CTRL]] | R/W | MPU Control Register |
| `0x008` | [[MPU_RNR|RNR]] | R/W | MPU Region Number Register |
| `0x00C` | [[MPU_RBAR|RBAR]] | R/W | MPU Region Base Address Register |
| `0x010` | [[MPU_RASR|RASR]] | R/W | MPU Region Attribute and Size Register |
| `0x014` | [[MPU_RBAR_A1|RBAR_A1]] | R/W | MPU Alias 1 Region Base Address Register |
| `0x018` | [[MPU_RASR_A1|RASR_A1]] | R/W | MPU Alias 1 Region Attribute and Size Register |
| `0x01C` | [[MPU_RBAR_A2|RBAR_A2]] | R/W | MPU Alias 2 Region Base Address Register |
| `0x020` | [[MPU_RASR_A2|RASR_A2]] | R/W | MPU Alias 2 Region Attribute and Size Register |
| `0x024` | [[MPU_RBAR_A3|RBAR_A3]] | R/W | MPU Alias 3 Region Base Address Register |
| `0x028` | [[MPU_RASR_A3|RASR_A3]] | R/W | MPU Alias 3 Region Attribute and Size Register |

## Related
- [[Cortex-M4 Core Register Map]]
- [[Memory Protection Unit]]

## My notes


## Sources
- CMSIS-Core `core_cm4.h` (STMicroelectronics/cmsis_core, CMSIS 6); ARM DDI 0403 (ARMv7-M Architecture Reference Manual)
