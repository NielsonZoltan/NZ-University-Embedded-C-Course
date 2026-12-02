---
tags: [reference, function, ll, module-system]
status: stub
gen: 2bd62c6434ed
---
# LL_VREFBUF_DisableHIZ

**Disable high impedance (VREF+pin is internally connected to the voltage reference buffer output)**

```c
void LL_VREFBUF_DisableHIZ(void);
```

## Returns
None

## Registers it touches
- `VREFBUF_CSR` `HIZ`

## Related
- [[LL SYSTEM Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_ll_system.h`
