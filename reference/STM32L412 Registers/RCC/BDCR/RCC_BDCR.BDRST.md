---
tags: [reference, bitfield, stm32l412, rcc]
status: stub
gen: 5bb0c08af22c
---
# RCC_BDCR.BDRST

**Backup domain software reset**

| | |
|---|---|
| Register | [[RCC_BDCR]] |
| Bits | `[16]` (1 bit) |
| Access | read-write |
| Reset value | `0` (`0x0`) |
| CMSIS macros | `RCC_BDCR_BDRST`, `RCC_BDCR_BDRST_Msk`, `RCC_BDCR_BDRST_Pos` |

## In C
```c
RCC->BDCR |= RCC_BDCR_BDRST;    // set
RCC->BDCR &= ~RCC_BDCR_BDRST;   // clear
if (RCC->BDCR & RCC_BDCR_BDRST) { }  // test
```

## Driver functions that use it
[[LL_RCC_ForceBackupDomainReset]], [[LL_RCC_ReleaseBackupDomainReset]]

## Related
- [[RCC_BDCR]]

## My notes


## Sources
- `STM32L412.svd` (STM32CubeIDE device database); RM0394 (STM32L41xxx/42xxx/43xxx/44xxx/45xxx/46xxx reference manual)
- CMSIS device header `stm32l412xx.h` (STMicroelectronics/cmsis_device_l4)
