---
tags: [reference, bitfield, stm32l412, rng]
status: stub
gen: 622d722fb398
---
# RNG_SR.CEIS

**Clock error interrupt status**

| | |
|---|---|
| Register | [[RNG_SR]] |
| Bits | `[5]` (1 bit) |
| Access | read-write |
| Reset value | `0` (`0x0`) |
| CMSIS macros | `RNG_SR_CEIS`, `RNG_SR_CEIS_Msk`, `RNG_SR_CEIS_Pos` |

## In C
```c
RNG->SR |= RNG_SR_CEIS;    // set
RNG->SR &= ~RNG_SR_CEIS;   // clear
if (RNG->SR & RNG_SR_CEIS) { }  // test
```

## Driver functions that use it
[[LL_RNG_ClearFlag_CEIS]], [[LL_RNG_IsActiveFlag_CEIS]]

## Related
- [[RNG_SR]]

## My notes


## Sources
- `STM32L412.svd` (STM32CubeIDE device database); RM0394 (STM32L41xxx/42xxx/43xxx/44xxx/45xxx/46xxx reference manual)
- CMSIS device header `stm32l412xx.h` (STMicroelectronics/cmsis_device_l4)
