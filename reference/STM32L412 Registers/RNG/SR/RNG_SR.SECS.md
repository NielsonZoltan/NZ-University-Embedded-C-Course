---
tags: [reference, bitfield, stm32l412, rng]
status: stub
gen: c5bf6475a943
---
# RNG_SR.SECS

**Seed error current status**

| | |
|---|---|
| Register | [[RNG_SR]] |
| Bits | `[2]` (1 bit) |
| Access | read-only |
| Reset value | `0` (`0x0`) |
| CMSIS macros | `RNG_SR_SECS`, `RNG_SR_SECS_Msk`, `RNG_SR_SECS_Pos` |

## In C
```c
RNG->SR |= RNG_SR_SECS;    // set
RNG->SR &= ~RNG_SR_SECS;   // clear
if (RNG->SR & RNG_SR_SECS) { }  // test
```

## Driver functions that use it
[[LL_RNG_IsActiveFlag_SECS]]

## Related
- [[RNG_SR]]

## My notes


## Sources
- `STM32L412.svd` (STM32CubeIDE device database); RM0394 (STM32L41xxx/42xxx/43xxx/44xxx/45xxx/46xxx reference manual)
- CMSIS device header `stm32l412xx.h` (STMicroelectronics/cmsis_device_l4)
