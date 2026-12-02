---
tags: [reference, function, ll, module-pwr]
status: stub
gen: b8fec10c9cb1
---
# LL_PWR_IsActiveFlag_REGLPF

**Indicate whether the regulator is ready in main mode or is in low-power mode**

```c
uint32_t LL_PWR_IsActiveFlag_REGLPF(void);
```

## Returns
State of bit (1 or 0).

## Notes from ST
- Take care, return value "0" means the regulator is ready. Return value "1" means the output voltage range is still changing.

## Registers it touches
- [[PWR_SR2.REGLPF]] (`SR2` `REGLPF`)

## Related
- [[LL PWR Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_ll_pwr.h`
