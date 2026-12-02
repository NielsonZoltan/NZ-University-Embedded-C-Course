---
tags: [reference, bitfield, stm32l412, tsc]
status: stub
gen: 5826ce6e7e02
---
# TSC_IOGCSR.G1E

**Analog I/O group x enable**

| | |
|---|---|
| Register | [[TSC_IOGCSR]] |
| Bits | `[0]` (1 bit) |
| Access | read-write |
| Reset value | `0` (`0x0`) |
| CMSIS macros | `TSC_IOGCSR_G1E`, `TSC_IOGCSR_G1E_Msk`, `TSC_IOGCSR_G1E_Pos` |

## In C
```c
TSC->IOGCSR |= TSC_IOGCSR_G1E;    // set
TSC->IOGCSR &= ~TSC_IOGCSR_G1E;   // clear
if (TSC->IOGCSR & TSC_IOGCSR_G1E) { }  // test
```

## Related
- [[TSC_IOGCSR]]

## My notes


## Sources
- `STM32L412.svd` (STM32CubeIDE device database); RM0394 (STM32L41xxx/42xxx/43xxx/44xxx/45xxx/46xxx reference manual)
- CMSIS device header `stm32l412xx.h` (STMicroelectronics/cmsis_device_l4)
