---
tags: [reference, bitfield, stm32l412, rng]
status: stub
gen: 3dda021ce319
---
# RNG_CR.IE

**Interrupt enable**

| | |
|---|---|
| Register | [[RNG_CR]] |
| Bits | `[3]` (1 bit) |
| Access | read-write |
| Reset value | `0` (`0x0`) |
| CMSIS macros | `RNG_CR_IE`, `RNG_CR_IE_Msk`, `RNG_CR_IE_Pos` |

## In C
```c
RNG->CR |= RNG_CR_IE;    // set
RNG->CR &= ~RNG_CR_IE;   // clear
if (RNG->CR & RNG_CR_IE) { }  // test
```

## Driver functions that use it
[[LL_RNG_DisableIT]], [[LL_RNG_EnableIT]], [[LL_RNG_IsEnabledIT]]

## Related
- [[RNG_CR]]

## My notes


## Sources
- `STM32L412.svd` (STM32CubeIDE device database); RM0394 (STM32L41xxx/42xxx/43xxx/44xxx/45xxx/46xxx reference manual)
- CMSIS device header `stm32l412xx.h` (STMicroelectronics/cmsis_device_l4)
