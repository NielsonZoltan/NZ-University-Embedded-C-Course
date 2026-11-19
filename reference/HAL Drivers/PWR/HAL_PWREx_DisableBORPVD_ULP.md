---
tags: [reference, function, hal, module-pwr]
status: stub
gen: eb77fcd97ae4
---
# HAL_PWREx_DisableBORPVD_ULP

**Disable Ultra Low Power BORL, BORH and PVD for STOP2 and Standby modes.**

```c
void HAL_PWREx_DisableBORPVD_ULP(void);
```

## Returns
None

## Notes from ST
- All the other modes are not affected by this bit

## Related
- [[HAL PWR Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_hal_pwr_ex.c`
