---
tags: [reference, bitfield, stm32l412, dbgmcu]
status: stub
gen: 539905d8ff9c
---
# DBGMCU_IDCODE.DEV_ID

**Device identifier**

| | |
|---|---|
| Register | [[DBGMCU_IDCODE]] |
| Bits | `[11:0]` (12 bits) |
| Access | read-only |
| Reset value | `0` (`0x0`) |
| CMSIS macros | `DBGMCU_IDCODE_DEV_ID`, `DBGMCU_IDCODE_DEV_ID_Msk`, `DBGMCU_IDCODE_DEV_ID_Pos` |

## In C
```c
uint32_t v = (DBGMCU->IDCODE & DBGMCU_IDCODE_DEV_ID_Msk) >> DBGMCU_IDCODE_DEV_ID_Pos;  // read
DBGMCU->IDCODE = (DBGMCU->IDCODE & ~DBGMCU_IDCODE_DEV_ID_Msk) | (new_value << DBGMCU_IDCODE_DEV_ID_Pos);  // write
```

## Related
- [[DBGMCU_IDCODE]]

## My notes


## Sources
- `STM32L412.svd` (STM32CubeIDE device database); RM0394 (STM32L41xxx/42xxx/43xxx/44xxx/45xxx/46xxx reference manual)
- CMSIS device header `stm32l412xx.h` (STMicroelectronics/cmsis_device_l4)
