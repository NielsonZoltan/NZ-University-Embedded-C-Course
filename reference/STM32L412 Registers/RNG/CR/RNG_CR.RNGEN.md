---
tags: [reference, bitfield, stm32l412, rng]
status: stub
gen: 948b9f608fb8
---
# RNG_CR.RNGEN

**Random number generator enable**

| | |
|---|---|
| Register | [[RNG_CR]] |
| Bits | `[2]` (1 bit) |
| Access | read-write |
| Reset value | `0` (`0x0`) |
| CMSIS macros | `RNG_CR_RNGEN`, `RNG_CR_RNGEN_Msk`, `RNG_CR_RNGEN_Pos` |

## In C
```c
RNG->CR |= RNG_CR_RNGEN;    // set
RNG->CR &= ~RNG_CR_RNGEN;   // clear
if (RNG->CR & RNG_CR_RNGEN) { }  // test
```

## Driver functions that use it
[[LL_RNG_Disable]], [[LL_RNG_Enable]], [[LL_RNG_IsEnabled]]

## Related
- [[RNG_CR]]

## My notes


## Sources
- `STM32L412.svd` (STM32CubeIDE device database); RM0394 (STM32L41xxx/42xxx/43xxx/44xxx/45xxx/46xxx reference manual)
- CMSIS device header `stm32l412xx.h` (STMicroelectronics/cmsis_device_l4)
