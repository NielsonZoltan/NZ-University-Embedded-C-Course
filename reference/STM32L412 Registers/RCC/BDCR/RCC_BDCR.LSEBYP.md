---
tags: [reference, bitfield, stm32l412, rcc]
status: stub
gen: 37719b06bdb4
---
# RCC_BDCR.LSEBYP

**LSE oscillator bypass**

| | |
|---|---|
| Register | [[RCC_BDCR]] |
| Bits | `[2]` (1 bit) |
| Access | read-write |
| Reset value | `0` (`0x0`) |
| CMSIS macros | `RCC_BDCR_LSEBYP`, `RCC_BDCR_LSEBYP_Msk`, `RCC_BDCR_LSEBYP_Pos` |

## In C
```c
RCC->BDCR |= RCC_BDCR_LSEBYP;    // set
RCC->BDCR &= ~RCC_BDCR_LSEBYP;   // clear
if (RCC->BDCR & RCC_BDCR_LSEBYP) { }  // test
```

## Driver functions that use it
[[LL_RCC_LSE_DisableBypass]], [[LL_RCC_LSE_EnableBypass]]

## Related
- [[RCC_BDCR]]

## My notes


## Sources
- `STM32L412.svd` (STM32CubeIDE device database); RM0394 (STM32L41xxx/42xxx/43xxx/44xxx/45xxx/46xxx reference manual)
- CMSIS device header `stm32l412xx.h` (STMicroelectronics/cmsis_device_l4)
