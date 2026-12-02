---
tags: [reference, function, hal, module-firewall]
status: stub
gen: 1536e01cdc95
---
# HAL_FIREWALL_Config

**Initialize the Firewall according to the FIREWALL_InitTypeDef structure parameters.**

```c
HAL_StatusTypeDef HAL_FIREWALL_Config(FIREWALL_InitTypeDef * fw_init);
```

## Parameters
- `fw_init`: : Firewall initialization structure

## Returns
HAL status

## Notes from ST
- The API returns HAL_ERROR if the Firewall is already enabled.

## Related
- [[HAL FIREWALL Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_hal_firewall.c`
