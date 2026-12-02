---
tags: [reference, bitfield, stm32l412, crs]
status: stub
gen: b1f24de72ec9
---
# CRS_CR.ESYNCIE

**Expected SYNC interrupt enable**

| | |
|---|---|
| Register | [[CRS_CR]] |
| Bits | `[3]` (1 bit) |
| Access | read-write |
| Reset value | `0` (`0x0`) |
| CMSIS macros | `CRS_CR_ESYNCIE`, `CRS_CR_ESYNCIE_Msk`, `CRS_CR_ESYNCIE_Pos` |

## In C
```c
CRS->CR |= CRS_CR_ESYNCIE;    // set
CRS->CR &= ~CRS_CR_ESYNCIE;   // clear
if (CRS->CR & CRS_CR_ESYNCIE) { }  // test
```

## Driver functions that use it
[[LL_CRS_DisableIT_ESYNC]], [[LL_CRS_EnableIT_ESYNC]], [[LL_CRS_IsEnabledIT_ESYNC]]

## Related
- [[CRS_CR]]

## My notes


## Sources
- `STM32L412.svd` (STM32CubeIDE device database); RM0394 (STM32L41xxx/42xxx/43xxx/44xxx/45xxx/46xxx reference manual)
- CMSIS device header `stm32l412xx.h` (STMicroelectronics/cmsis_device_l4)
