---
tags: [reference, bitfield, stm32l412, crs]
status: stub
gen: 09a349ac919d
---
# CRS_CR.SYNCOKIE

**SYNC event OK interrupt enable**

| | |
|---|---|
| Register | [[CRS_CR]] |
| Bits | `[0]` (1 bit) |
| Access | read-write |
| Reset value | `0` (`0x0`) |
| CMSIS macros | `CRS_CR_SYNCOKIE`, `CRS_CR_SYNCOKIE_Msk`, `CRS_CR_SYNCOKIE_Pos` |

## In C
```c
CRS->CR |= CRS_CR_SYNCOKIE;    // set
CRS->CR &= ~CRS_CR_SYNCOKIE;   // clear
if (CRS->CR & CRS_CR_SYNCOKIE) { }  // test
```

## Driver functions that use it
[[LL_CRS_DisableIT_SYNCOK]], [[LL_CRS_EnableIT_SYNCOK]], [[LL_CRS_IsEnabledIT_SYNCOK]]

## Related
- [[CRS_CR]]

## My notes


## Sources
- `STM32L412.svd` (STM32CubeIDE device database); RM0394 (STM32L41xxx/42xxx/43xxx/44xxx/45xxx/46xxx reference manual)
- CMSIS device header `stm32l412xx.h` (STMicroelectronics/cmsis_device_l4)
