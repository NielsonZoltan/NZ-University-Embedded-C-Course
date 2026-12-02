---
tags: [reference, bitfield, stm32l412, rng]
status: stub
gen: 09daea8c7951
---
# RNG_SR.CECS

**Clock error current status**

| | |
|---|---|
| Register | [[RNG_SR]] |
| Bits | `[1]` (1 bit) |
| Access | read-only |
| Reset value | `0` (`0x0`) |
| CMSIS macros | `RNG_SR_CECS`, `RNG_SR_CECS_Msk`, `RNG_SR_CECS_Pos` |

## In C
```c
RNG->SR |= RNG_SR_CECS;    // set
RNG->SR &= ~RNG_SR_CECS;   // clear
if (RNG->SR & RNG_SR_CECS) { }  // test
```

## Driver functions that use it
[[LL_RNG_IsActiveFlag_CECS]]

## Related
- [[RNG_SR]]

## My notes


## Sources
- `STM32L412.svd` (STM32CubeIDE device database); RM0394 (STM32L41xxx/42xxx/43xxx/44xxx/45xxx/46xxx reference manual)
- CMSIS device header `stm32l412xx.h` (STMicroelectronics/cmsis_device_l4)
