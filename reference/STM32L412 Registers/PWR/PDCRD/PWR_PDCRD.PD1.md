---
tags: [reference, bitfield, stm32l412, pwr]
status: stub
gen: aae44c40a318
---
# PWR_PDCRD.PD1

**Port D pull-down bit y (y=0..15)**

| | |
|---|---|
| Register | [[PWR_PDCRD]] |
| Bits | `[1]` (1 bit) |
| Access | read-write |
| Reset value | `0` (`0x0`) |
| CMSIS macros | `PWR_PDCRD_PD1`, `PWR_PDCRD_PD1_Msk`, `PWR_PDCRD_PD1_Pos` |

## In C
```c
PWR->PDCRD |= PWR_PDCRD_PD1;    // set
PWR->PDCRD &= ~PWR_PDCRD_PD1;   // clear
if (PWR->PDCRD & PWR_PDCRD_PD1) { }  // test
```

## Related
- [[PWR_PDCRD]]

## My notes


## Sources
- `STM32L412.svd` (STM32CubeIDE device database); RM0394 (STM32L41xxx/42xxx/43xxx/44xxx/45xxx/46xxx reference manual)
- CMSIS device header `stm32l412xx.h` (STMicroelectronics/cmsis_device_l4)
