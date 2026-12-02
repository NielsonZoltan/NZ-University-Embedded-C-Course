---
tags: [reference, bitfield, stm32l412, crs]
status: stub
gen: 4246033ce365
---
# CRS_CR.AUTOTRIMEN

**Automatic trimming enable**

| | |
|---|---|
| Register | [[CRS_CR]] |
| Bits | `[6]` (1 bit) |
| Access | read-write |
| Reset value | `0` (`0x0`) |
| CMSIS macros | `CRS_CR_AUTOTRIMEN`, `CRS_CR_AUTOTRIMEN_Msk`, `CRS_CR_AUTOTRIMEN_Pos` |

## In C
```c
CRS->CR |= CRS_CR_AUTOTRIMEN;    // set
CRS->CR &= ~CRS_CR_AUTOTRIMEN;   // clear
if (CRS->CR & CRS_CR_AUTOTRIMEN) { }  // test
```

## Driver functions that use it
[[LL_CRS_DisableAutoTrimming]], [[LL_CRS_EnableAutoTrimming]], [[LL_CRS_IsEnabledAutoTrimming]]

## Related
- [[CRS_CR]]

## My notes


## Sources
- `STM32L412.svd` (STM32CubeIDE device database); RM0394 (STM32L41xxx/42xxx/43xxx/44xxx/45xxx/46xxx reference manual)
- CMSIS device header `stm32l412xx.h` (STMicroelectronics/cmsis_device_l4)
