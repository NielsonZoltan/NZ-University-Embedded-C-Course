---
tags: [reference, function, hal, module-firewall]
status: stub
gen: 026a560075c3
---
# HAL_FIREWALL_GetConfig

**Retrieve the Firewall configuration.**

```c
void HAL_FIREWALL_GetConfig(FIREWALL_InitTypeDef * fw_config);
```

## Parameters
- `fw_config`: : Firewall configuration, type is same as initialization structure

## Returns
None

## Notes from ST
- This API can't be executed inside a code area protected by the Firewall when the Firewall is enabled
- If NVDSL register is different from 0, that is, if the non volatile data segment is defined, this API can't be executed when the Firewall is enabled.
- User should resort to __HAL_FIREWALL_GET_PREARM() macro to retrieve FPA bit status

## Related
- [[HAL FIREWALL Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_hal_firewall.c`
