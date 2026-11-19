---
tags: [reference, bitfield, stm32l412, crs]
status: stub
gen: 371c1949f22a
---
# CRS_CR.SYNCWARNIE

**SYNC warning interrupt enable**

| | |
|---|---|
| Register | [[CRS_CR]] |
| Bits | `[1]` (1 bit) |
| Access | read-write |
| Reset value | `0` (`0x0`) |
| CMSIS macros | `CRS_CR_SYNCWARNIE`, `CRS_CR_SYNCWARNIE_Msk`, `CRS_CR_SYNCWARNIE_Pos` |

## In C
```c
CRS->CR |= CRS_CR_SYNCWARNIE;    // set
CRS->CR &= ~CRS_CR_SYNCWARNIE;   // clear
if (CRS->CR & CRS_CR_SYNCWARNIE) { }  // test
```

## Driver functions that use it
[[LL_CRS_DisableIT_SYNCWARN]], [[LL_CRS_EnableIT_SYNCWARN]], [[LL_CRS_IsEnabledIT_SYNCWARN]]

## Related
- [[CRS_CR]]

## My notes


## Sources
- `STM32L412.svd` (STM32CubeIDE device database); RM0394 (STM32L41xxx/42xxx/43xxx/44xxx/45xxx/46xxx reference manual)
- CMSIS device header `stm32l412xx.h` (STMicroelectronics/cmsis_device_l4)
