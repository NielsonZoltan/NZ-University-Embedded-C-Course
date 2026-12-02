---
tags: [reference, bitfield, stm32l412, rcc]
status: stub
gen: e49b9564738f
---
# RCC_CR.HSEBYP

**HSE crystal oscillator bypass**

| | |
|---|---|
| Register | [[RCC_CR]] |
| Bits | `[18]` (1 bit) |
| Access | read-write |
| Reset value | `0` (`0x0`) |
| CMSIS macros | `RCC_CR_HSEBYP`, `RCC_CR_HSEBYP_Msk`, `RCC_CR_HSEBYP_Pos` |

## In C
```c
RCC->CR |= RCC_CR_HSEBYP;    // set
RCC->CR &= ~RCC_CR_HSEBYP;   // clear
if (RCC->CR & RCC_CR_HSEBYP) { }  // test
```

## Driver functions that use it
[[LL_RCC_HSE_DisableBypass]], [[LL_RCC_HSE_EnableBypass]]

## Related
- [[RCC_CR]]

## My notes


## Sources
- `STM32L412.svd` (STM32CubeIDE device database); RM0394 (STM32L41xxx/42xxx/43xxx/44xxx/45xxx/46xxx reference manual)
- CMSIS device header `stm32l412xx.h` (STMicroelectronics/cmsis_device_l4)
