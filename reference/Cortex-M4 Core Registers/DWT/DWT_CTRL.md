---
tags: [reference, register, cortex-m4, dwt]
status: stub
gen: 43fd34673ba2
---
# DWT_CTRL

**Control Register**

| | |
|---|---|
| Block | [[Cortex-M4 DWT|DWT]] |
| Offset | `0x000` |
| Access | R/W |
| In C (CMSIS) | `DWT->CTRL` |

## Bit fields
| Bits | Field |
|---|---|
| [31:28] | [[DWT_CTRL.NUMCOMP|NUMCOMP]] |
| [27] | [[DWT_CTRL.NOTRCPKT|NOTRCPKT]] |
| [26] | [[DWT_CTRL.NOEXTTRIG|NOEXTTRIG]] |
| [25] | [[DWT_CTRL.NOCYCCNT|NOCYCCNT]] |
| [24] | [[DWT_CTRL.NOPRFCNT|NOPRFCNT]] |
| [22] | [[DWT_CTRL.CYCEVTENA|CYCEVTENA]] |
| [21] | [[DWT_CTRL.FOLDEVTENA|FOLDEVTENA]] |
| [20] | [[DWT_CTRL.LSUEVTENA|LSUEVTENA]] |
| [19] | [[DWT_CTRL.SLEEPEVTENA|SLEEPEVTENA]] |
| [18] | [[DWT_CTRL.EXCEVTENA|EXCEVTENA]] |
| [17] | [[DWT_CTRL.CPIEVTENA|CPIEVTENA]] |
| [16] | [[DWT_CTRL.EXCTRCENA|EXCTRCENA]] |
| [12] | [[DWT_CTRL.PCSAMPLENA|PCSAMPLENA]] |
| [11:10] | [[DWT_CTRL.SYNCTAP|SYNCTAP]] |
| [9] | [[DWT_CTRL.CYCTAP|CYCTAP]] |
| [8:5] | [[DWT_CTRL.POSTINIT|POSTINIT]] |
| [4:1] | [[DWT_CTRL.POSTPRESET|POSTPRESET]] |
| [0] | [[DWT_CTRL.CYCCNTENA|CYCCNTENA]] |

## Related
- [[Cortex-M4 DWT]]

## My notes


## Sources
- CMSIS-Core `core_cm4.h` (STMicroelectronics/cmsis_core, CMSIS 6); ARM DDI 0403 (ARMv7-M Architecture Reference Manual)
