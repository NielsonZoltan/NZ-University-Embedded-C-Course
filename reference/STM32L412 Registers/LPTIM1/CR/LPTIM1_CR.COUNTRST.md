---
tags: [reference, bitfield, stm32l412, lptim]
status: stub
gen: b39ec2221665
---
# LPTIM1_CR.COUNTRST

**COUNTRST**

| | |
|---|---|
| Register | [[LPTIM1_CR]] |
| Bits | `[3]` (1 bit) |
| Access | read-write |
| Reset value | `0` (`0x0`) |
| CMSIS macros | `LPTIM_CR_COUNTRST`, `LPTIM_CR_COUNTRST_Msk`, `LPTIM_CR_COUNTRST_Pos` |

## In C
```c
LPTIM1->CR |= LPTIM_CR_COUNTRST;    // set
LPTIM1->CR &= ~LPTIM_CR_COUNTRST;   // clear
if (LPTIM1->CR & LPTIM_CR_COUNTRST) { }  // test
```

## Related
- [[LPTIM1_CR]]

## My notes


## Sources
- `STM32L412.svd` (STM32CubeIDE device database); RM0394 (STM32L41xxx/42xxx/43xxx/44xxx/45xxx/46xxx reference manual)
- CMSIS device header `stm32l412xx.h` (STMicroelectronics/cmsis_device_l4)
