---
tags: [reference, bitfield, stm32l412, flash]
status: stub
gen: 920a90279d64
---
# FLASH_ACR.PRFTEN

**Prefetch enable**

| | |
|---|---|
| Register | [[FLASH_ACR]] |
| Bits | `[8]` (1 bit) |
| Access | read-write |
| Reset value | `0` (`0x0`) |
| CMSIS macros | `FLASH_ACR_PRFTEN`, `FLASH_ACR_PRFTEN_Msk`, `FLASH_ACR_PRFTEN_Pos` |

## In C
```c
FLASH->ACR |= FLASH_ACR_PRFTEN;    // set
FLASH->ACR &= ~FLASH_ACR_PRFTEN;   // clear
if (FLASH->ACR & FLASH_ACR_PRFTEN) { }  // test
```

## Related
- [[FLASH_ACR]]

## My notes


## Sources
- `STM32L412.svd` (STM32CubeIDE device database); RM0394 (STM32L41xxx/42xxx/43xxx/44xxx/45xxx/46xxx reference manual)
- CMSIS device header `stm32l412xx.h` (STMicroelectronics/cmsis_device_l4)
