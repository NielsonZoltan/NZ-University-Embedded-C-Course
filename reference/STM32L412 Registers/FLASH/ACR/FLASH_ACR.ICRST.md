---
tags: [reference, bitfield, stm32l412, flash]
status: stub
gen: eefafa54921d
---
# FLASH_ACR.ICRST

**Instruction cache reset**

| | |
|---|---|
| Register | [[FLASH_ACR]] |
| Bits | `[11]` (1 bit) |
| Access | read-write |
| Reset value | `0` (`0x0`) |
| CMSIS macros | `FLASH_ACR_ICRST`, `FLASH_ACR_ICRST_Msk`, `FLASH_ACR_ICRST_Pos` |

## In C
```c
FLASH->ACR |= FLASH_ACR_ICRST;    // set
FLASH->ACR &= ~FLASH_ACR_ICRST;   // clear
if (FLASH->ACR & FLASH_ACR_ICRST) { }  // test
```

## Related
- [[FLASH_ACR]]

## My notes


## Sources
- `STM32L412.svd` (STM32CubeIDE device database); RM0394 (STM32L41xxx/42xxx/43xxx/44xxx/45xxx/46xxx reference manual)
- CMSIS device header `stm32l412xx.h` (STMicroelectronics/cmsis_device_l4)
