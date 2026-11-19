---
tags: [reference, bitfield, stm32l412, tsc]
status: stub
gen: 0b74b8bd6394
---
# TSC_IOGCSR.G4S

**Analog I/O group x status**

| | |
|---|---|
| Register | [[TSC_IOGCSR]] |
| Bits | `[19]` (1 bit) |
| Access | read-only |
| Reset value | `0` (`0x0`) |
| CMSIS macros | `TSC_IOGCSR_G4S`, `TSC_IOGCSR_G4S_Msk`, `TSC_IOGCSR_G4S_Pos` |

## In C
```c
TSC->IOGCSR |= TSC_IOGCSR_G4S;    // set
TSC->IOGCSR &= ~TSC_IOGCSR_G4S;   // clear
if (TSC->IOGCSR & TSC_IOGCSR_G4S) { }  // test
```

## Related
- [[TSC_IOGCSR]]

## My notes


## Sources
- `STM32L412.svd` (STM32CubeIDE device database); RM0394 (STM32L41xxx/42xxx/43xxx/44xxx/45xxx/46xxx reference manual)
- CMSIS device header `stm32l412xx.h` (STMicroelectronics/cmsis_device_l4)
