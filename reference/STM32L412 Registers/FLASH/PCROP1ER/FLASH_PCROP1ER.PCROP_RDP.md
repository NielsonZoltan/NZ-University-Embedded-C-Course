---
tags: [reference, bitfield, stm32l412, flash]
status: stub
gen: 600399559b9b
---
# FLASH_PCROP1ER.PCROP_RDP

**PCROP area preserved when RDP level decreased**

| | |
|---|---|
| Register | [[FLASH_PCROP1ER]] |
| Bits | `[31]` (1 bit) |
| Access | read-write |
| Reset value | `0` (`0x0`) |
| CMSIS macros | `FLASH_PCROP1ER_PCROP_RDP`, `FLASH_PCROP1ER_PCROP_RDP_Msk`, `FLASH_PCROP1ER_PCROP_RDP_Pos` |

## In C
```c
FLASH->PCROP1ER |= FLASH_PCROP1ER_PCROP_RDP;    // set
FLASH->PCROP1ER &= ~FLASH_PCROP1ER_PCROP_RDP;   // clear
if (FLASH->PCROP1ER & FLASH_PCROP1ER_PCROP_RDP) { }  // test
```

## Related
- [[FLASH_PCROP1ER]]

## My notes


## Sources
- `STM32L412.svd` (STM32CubeIDE device database); RM0394 (STM32L41xxx/42xxx/43xxx/44xxx/45xxx/46xxx reference manual)
- CMSIS device header `stm32l412xx.h` (STMicroelectronics/cmsis_device_l4)
