---
tags: [reference, bitfield, stm32l412, pwr]
status: stub
gen: 44b827225cbe
---
# PWR_PDCRD.PD2

**Port D pull-down bit y (y=0..15)**

| | |
|---|---|
| Register | [[PWR_PDCRD]] |
| Bits | `[2]` (1 bit) |
| Access | read-write |
| Reset value | `0` (`0x0`) |
| CMSIS macros | `PWR_PDCRD_PD2`, `PWR_PDCRD_PD2_Msk`, `PWR_PDCRD_PD2_Pos` |

## In C
```c
PWR->PDCRD |= PWR_PDCRD_PD2;    // set
PWR->PDCRD &= ~PWR_PDCRD_PD2;   // clear
if (PWR->PDCRD & PWR_PDCRD_PD2) { }  // test
```

## Related
- [[PWR_PDCRD]]

## My notes


## Sources
- `STM32L412.svd` (STM32CubeIDE device database); RM0394 (STM32L41xxx/42xxx/43xxx/44xxx/45xxx/46xxx reference manual)
- CMSIS device header `stm32l412xx.h` (STMicroelectronics/cmsis_device_l4)
