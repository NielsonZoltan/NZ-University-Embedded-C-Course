---
tags: [reference, function, ll, module-system]
status: stub
gen: 6c03ebf4416a
---
# LL_VREFBUF_SetTrimming

**Set the trimming code for VREFBUF calibration (Tune the internal reference buffer voltage)**

```c
void LL_VREFBUF_SetTrimming(uint32_t Value);
```

## Parameters
- `Value`: Between 0 and 0x3F

## Returns
None

## Registers it touches
- `VREFBUF_CCR` `TRIM`

## Related
- [[LL SYSTEM Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_ll_system.h`
