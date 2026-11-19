---
tags: [reference, bitfield, stm32l412, pwr]
status: stub
gen: 3a24017aef55
---
# PWR_SR1.EXT_SMPS_RDY

**External SMPS Ready**

| | |
|---|---|
| Register | [[PWR_SR1]] |
| Bits | `[13]` (1 bit) |
| Access | read-only |
| Reset value | `0` (`0x0`) |
| CMSIS macros | `PWR_SR1_EXT_SMPS_RDY`, `PWR_SR1_EXT_SMPS_RDY_Msk`, `PWR_SR1_EXT_SMPS_RDY_Pos` |

## In C
```c
PWR->SR1 |= PWR_SR1_EXT_SMPS_RDY;    // set
PWR->SR1 &= ~PWR_SR1_EXT_SMPS_RDY;   // clear
if (PWR->SR1 & PWR_SR1_EXT_SMPS_RDY) { }  // test
```

## Driver functions that use it
[[LL_PWR_IsActiveFlag_ExtSMPSReady]]

## Related
- [[PWR_SR1]]

## My notes


## Sources
- `STM32L412.svd` (STM32CubeIDE device database); RM0394 (STM32L41xxx/42xxx/43xxx/44xxx/45xxx/46xxx reference manual)
- CMSIS device header `stm32l412xx.h` (STMicroelectronics/cmsis_device_l4)
