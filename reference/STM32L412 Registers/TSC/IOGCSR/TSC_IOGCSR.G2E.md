---
tags: [reference, bitfield, stm32l412, tsc]
status: stub
gen: ca4136d2d53b
---
# TSC_IOGCSR.G2E

**Analog I/O group x enable**

| | |
|---|---|
| Register | [[TSC_IOGCSR]] |
| Bits | `[1]` (1 bit) |
| Access | read-write |
| Reset value | `0` (`0x0`) |
| CMSIS macros | `TSC_IOGCSR_G2E`, `TSC_IOGCSR_G2E_Msk`, `TSC_IOGCSR_G2E_Pos` |

## In C
```c
TSC->IOGCSR |= TSC_IOGCSR_G2E;    // set
TSC->IOGCSR &= ~TSC_IOGCSR_G2E;   // clear
if (TSC->IOGCSR & TSC_IOGCSR_G2E) { }  // test
```

## Related
- [[TSC_IOGCSR]]

## My notes


## Sources
- `STM32L412.svd` (STM32CubeIDE device database); RM0394 (STM32L41xxx/42xxx/43xxx/44xxx/45xxx/46xxx reference manual)
- CMSIS device header `stm32l412xx.h` (STMicroelectronics/cmsis_device_l4)
