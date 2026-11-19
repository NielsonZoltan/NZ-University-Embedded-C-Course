---
tags: [reference, bitfield, stm32l412, flash]
status: stub
gen: c72d6e23e42a
---
# FLASH_ACR.LATENCY

**Latency**

| | |
|---|---|
| Register | [[FLASH_ACR]] |
| Bits | `[2:0]` (3 bits) |
| Access | read-write |
| Reset value | `0` (`0x0`) |
| CMSIS macros | `FLASH_ACR_LATENCY`, `FLASH_ACR_LATENCY_Msk`, `FLASH_ACR_LATENCY_Pos` |

## In C
```c
uint32_t v = (FLASH->ACR & FLASH_ACR_LATENCY_Msk) >> FLASH_ACR_LATENCY_Pos;  // read
FLASH->ACR = (FLASH->ACR & ~FLASH_ACR_LATENCY_Msk) | (new_value << FLASH_ACR_LATENCY_Pos);  // write
```

## Related
- [[FLASH_ACR]]

## My notes


## Sources
- `STM32L412.svd` (STM32CubeIDE device database); RM0394 (STM32L41xxx/42xxx/43xxx/44xxx/45xxx/46xxx reference manual)
- CMSIS device header `stm32l412xx.h` (STMicroelectronics/cmsis_device_l4)
