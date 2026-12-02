---
tags: [reference, bitfield, stm32l412, crs]
status: stub
gen: 85e542317cb2
---
# CRS_CR.ERRIE

**Synchronization or trimming error interrupt enable**

| | |
|---|---|
| Register | [[CRS_CR]] |
| Bits | `[2]` (1 bit) |
| Access | read-write |
| Reset value | `0` (`0x0`) |
| CMSIS macros | `CRS_CR_ERRIE`, `CRS_CR_ERRIE_Msk`, `CRS_CR_ERRIE_Pos` |

## In C
```c
CRS->CR |= CRS_CR_ERRIE;    // set
CRS->CR &= ~CRS_CR_ERRIE;   // clear
if (CRS->CR & CRS_CR_ERRIE) { }  // test
```

## Driver functions that use it
[[LL_CRS_DisableIT_ERR]], [[LL_CRS_EnableIT_ERR]], [[LL_CRS_IsEnabledIT_ERR]]

## Related
- [[CRS_CR]]

## My notes


## Sources
- `STM32L412.svd` (STM32CubeIDE device database); RM0394 (STM32L41xxx/42xxx/43xxx/44xxx/45xxx/46xxx reference manual)
- CMSIS device header `stm32l412xx.h` (STMicroelectronics/cmsis_device_l4)
