---
tags: [reference, bitfield, stm32l412, rcc]
status: stub
gen: dd484d717a32
---
# RCC_APB2RSTR.SYSCFGRST

**System configuration (SYSCFG) reset**

| | |
|---|---|
| Register | [[RCC_APB2RSTR]] |
| Bits | `[0]` (1 bit) |
| Access | read-write |
| Reset value | `0` (`0x0`) |
| CMSIS macros | `RCC_APB2RSTR_SYSCFGRST`, `RCC_APB2RSTR_SYSCFGRST_Msk`, `RCC_APB2RSTR_SYSCFGRST_Pos` |

## In C
```c
RCC->APB2RSTR |= RCC_APB2RSTR_SYSCFGRST;    // set
RCC->APB2RSTR &= ~RCC_APB2RSTR_SYSCFGRST;   // clear
if (RCC->APB2RSTR & RCC_APB2RSTR_SYSCFGRST) { }  // test
```

## Related
- [[RCC_APB2RSTR]]

## My notes


## Sources
- `STM32L412.svd` (STM32CubeIDE device database); RM0394 (STM32L41xxx/42xxx/43xxx/44xxx/45xxx/46xxx reference manual)
- CMSIS device header `stm32l412xx.h` (STMicroelectronics/cmsis_device_l4)
