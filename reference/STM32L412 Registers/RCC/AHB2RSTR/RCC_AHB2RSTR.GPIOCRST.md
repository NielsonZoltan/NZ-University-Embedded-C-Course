---
tags: [reference, bitfield, stm32l412, rcc]
status: stub
gen: 39d741d0c132
---
# RCC_AHB2RSTR.GPIOCRST

**IO port C reset**

| | |
|---|---|
| Register | [[RCC_AHB2RSTR]] |
| Bits | `[2]` (1 bit) |
| Access | read-write |
| Reset value | `0` (`0x0`) |
| CMSIS macros | `RCC_AHB2RSTR_GPIOCRST`, `RCC_AHB2RSTR_GPIOCRST_Msk`, `RCC_AHB2RSTR_GPIOCRST_Pos` |

## In C
```c
RCC->AHB2RSTR |= RCC_AHB2RSTR_GPIOCRST;    // set
RCC->AHB2RSTR &= ~RCC_AHB2RSTR_GPIOCRST;   // clear
if (RCC->AHB2RSTR & RCC_AHB2RSTR_GPIOCRST) { }  // test
```

## Related
- [[RCC_AHB2RSTR]]

## My notes


## Sources
- `STM32L412.svd` (STM32CubeIDE device database); RM0394 (STM32L41xxx/42xxx/43xxx/44xxx/45xxx/46xxx reference manual)
- CMSIS device header `stm32l412xx.h` (STMicroelectronics/cmsis_device_l4)
