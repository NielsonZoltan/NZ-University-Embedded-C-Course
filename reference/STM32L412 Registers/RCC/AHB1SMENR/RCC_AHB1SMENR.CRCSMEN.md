---
tags: [reference, bitfield, stm32l412, rcc]
status: stub
gen: d6401064212a
---
# RCC_AHB1SMENR.CRCSMEN

**CRCSMEN**

| | |
|---|---|
| Register | [[RCC_AHB1SMENR]] |
| Bits | `[12]` (1 bit) |
| Access | read-write |
| Reset value | `0` (`0x0`) |
| CMSIS macros | `RCC_AHB1SMENR_CRCSMEN`, `RCC_AHB1SMENR_CRCSMEN_Msk`, `RCC_AHB1SMENR_CRCSMEN_Pos` |

## In C
```c
RCC->AHB1SMENR |= RCC_AHB1SMENR_CRCSMEN;    // set
RCC->AHB1SMENR &= ~RCC_AHB1SMENR_CRCSMEN;   // clear
if (RCC->AHB1SMENR & RCC_AHB1SMENR_CRCSMEN) { }  // test
```

## Related
- [[RCC_AHB1SMENR]]

## My notes


## Sources
- `STM32L412.svd` (STM32CubeIDE device database); RM0394 (STM32L41xxx/42xxx/43xxx/44xxx/45xxx/46xxx reference manual)
- CMSIS device header `stm32l412xx.h` (STMicroelectronics/cmsis_device_l4)
