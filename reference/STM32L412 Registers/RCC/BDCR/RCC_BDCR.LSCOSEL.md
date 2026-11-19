---
tags: [reference, bitfield, stm32l412, rcc]
status: stub
gen: 544964b63f73
---
# RCC_BDCR.LSCOSEL

**Low speed clock output selection**

| | |
|---|---|
| Register | [[RCC_BDCR]] |
| Bits | `[25]` (1 bit) |
| Access | read-write |
| Reset value | `0` (`0x0`) |
| CMSIS macros | `RCC_BDCR_LSCOSEL`, `RCC_BDCR_LSCOSEL_Msk`, `RCC_BDCR_LSCOSEL_Pos` |

## In C
```c
RCC->BDCR |= RCC_BDCR_LSCOSEL;    // set
RCC->BDCR &= ~RCC_BDCR_LSCOSEL;   // clear
if (RCC->BDCR & RCC_BDCR_LSCOSEL) { }  // test
```

## Driver functions that use it
[[LL_RCC_LSCO_GetSource]], [[LL_RCC_LSCO_SetSource]]

## Related
- [[RCC_BDCR]]

## My notes


## Sources
- `STM32L412.svd` (STM32CubeIDE device database); RM0394 (STM32L41xxx/42xxx/43xxx/44xxx/45xxx/46xxx reference manual)
- CMSIS device header `stm32l412xx.h` (STMicroelectronics/cmsis_device_l4)
