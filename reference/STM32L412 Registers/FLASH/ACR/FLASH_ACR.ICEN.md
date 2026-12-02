---
tags: [reference, bitfield, stm32l412, flash]
status: stub
gen: cf675564ddda
---
# FLASH_ACR.ICEN

**Instruction cache enable**

| | |
|---|---|
| Register | [[FLASH_ACR]] |
| Bits | `[9]` (1 bit) |
| Access | read-write |
| Reset value | `1` (`0x1`) |
| CMSIS macros | `FLASH_ACR_ICEN`, `FLASH_ACR_ICEN_Msk`, `FLASH_ACR_ICEN_Pos` |

## In C
```c
FLASH->ACR |= FLASH_ACR_ICEN;    // set
FLASH->ACR &= ~FLASH_ACR_ICEN;   // clear
if (FLASH->ACR & FLASH_ACR_ICEN) { }  // test
```

## Related
- [[FLASH_ACR]]

## My notes


## Sources
- `STM32L412.svd` (STM32CubeIDE device database); RM0394 (STM32L41xxx/42xxx/43xxx/44xxx/45xxx/46xxx reference manual)
- CMSIS device header `stm32l412xx.h` (STMicroelectronics/cmsis_device_l4)
