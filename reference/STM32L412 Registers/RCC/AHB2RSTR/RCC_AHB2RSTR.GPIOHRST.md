---
tags: [reference, bitfield, stm32l412, rcc]
status: stub
gen: 5528d43f1fdd
---
# RCC_AHB2RSTR.GPIOHRST

**IO port H reset**

| | |
|---|---|
| Register | [[RCC_AHB2RSTR]] |
| Bits | `[7]` (1 bit) |
| Access | read-write |
| Reset value | `0` (`0x0`) |
| CMSIS macros | `RCC_AHB2RSTR_GPIOHRST`, `RCC_AHB2RSTR_GPIOHRST_Msk`, `RCC_AHB2RSTR_GPIOHRST_Pos` |

## In C
```c
RCC->AHB2RSTR |= RCC_AHB2RSTR_GPIOHRST;    // set
RCC->AHB2RSTR &= ~RCC_AHB2RSTR_GPIOHRST;   // clear
if (RCC->AHB2RSTR & RCC_AHB2RSTR_GPIOHRST) { }  // test
```

## Related
- [[RCC_AHB2RSTR]]

## My notes


## Sources
- `STM32L412.svd` (STM32CubeIDE device database); RM0394 (STM32L41xxx/42xxx/43xxx/44xxx/45xxx/46xxx reference manual)
- CMSIS device header `stm32l412xx.h` (STMicroelectronics/cmsis_device_l4)
