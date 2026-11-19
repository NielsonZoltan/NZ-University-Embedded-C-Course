---
tags: [reference, bitfield, stm32l412, rcc]
status: stub
gen: de3bb075aa5a
---
# RCC_CSR.LSIRDY

**LSI oscillator ready**

| | |
|---|---|
| Register | [[RCC_CSR]] |
| Bits | `[1]` (1 bit) |
| Access | read-only |
| Reset value | `0` (`0x0`) |
| CMSIS macros | `RCC_CSR_LSIRDY`, `RCC_CSR_LSIRDY_Msk`, `RCC_CSR_LSIRDY_Pos` |

## In C
```c
RCC->CSR |= RCC_CSR_LSIRDY;    // set
RCC->CSR &= ~RCC_CSR_LSIRDY;   // clear
if (RCC->CSR & RCC_CSR_LSIRDY) { }  // test
```

## Driver functions that use it
[[LL_RCC_LSI_IsReady]]

## Related
- [[RCC_CSR]]

## My notes


## Sources
- `STM32L412.svd` (STM32CubeIDE device database); RM0394 (STM32L41xxx/42xxx/43xxx/44xxx/45xxx/46xxx reference manual)
- CMSIS device header `stm32l412xx.h` (STMicroelectronics/cmsis_device_l4)
