---
tags: [reference, bitfield, stm32l412, rcc]
status: stub
gen: 282f4006ca2c
---
# RCC_BDCR.LSCOEN

**Low speed clock output enable**

| | |
|---|---|
| Register | [[RCC_BDCR]] |
| Bits | `[24]` (1 bit) |
| Access | read-write |
| Reset value | `0` (`0x0`) |
| CMSIS macros | `RCC_BDCR_LSCOEN`, `RCC_BDCR_LSCOEN_Msk`, `RCC_BDCR_LSCOEN_Pos` |

## In C
```c
RCC->BDCR |= RCC_BDCR_LSCOEN;    // set
RCC->BDCR &= ~RCC_BDCR_LSCOEN;   // clear
if (RCC->BDCR & RCC_BDCR_LSCOEN) { }  // test
```

## Driver functions that use it
[[LL_RCC_LSCO_Disable]], [[LL_RCC_LSCO_Enable]]

## Related
- [[RCC_BDCR]]

## My notes


## Sources
- `STM32L412.svd` (STM32CubeIDE device database); RM0394 (STM32L41xxx/42xxx/43xxx/44xxx/45xxx/46xxx reference manual)
- CMSIS device header `stm32l412xx.h` (STMicroelectronics/cmsis_device_l4)
