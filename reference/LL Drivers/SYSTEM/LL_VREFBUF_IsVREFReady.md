---
tags: [reference, function, ll, module-system]
status: stub
gen: c82de46f7250
---
# LL_VREFBUF_IsVREFReady

**Check if Voltage reference buffer is ready**

```c
uint32_t LL_VREFBUF_IsVREFReady(void);
```

## Returns
State of bit (1 or 0).

## Registers it touches
- `VREFBUF_CSR` `VRR`

## Related
- [[LL SYSTEM Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_ll_system.h`
