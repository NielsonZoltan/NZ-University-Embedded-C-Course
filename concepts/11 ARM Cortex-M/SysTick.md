---
tags: [concept, cortex-m, group-exceptions]
status: seed
---
# SysTick

## The idea
A 24-bit down-counting timer built into the core, usually ticking every 1 ms.

Every Cortex-M4 has it, at the same addresses, so OS kernels and libraries can rely on it. It
has four registers:
- `CTRL`: enable, interrupt enable, clock source (CPU clock or CPU clock / 8), COUNTFLAG.
- `LOAD`: reload value (24 bits, max 16 777 215).
- `VAL`: current count. Counts down to 0, reloads from LOAD, and raises the SysTick exception.
- `CALIB`: calibration info (vendor specific).

Period = (LOAD + 1) / f_clk. For a 1 ms tick at 80 MHz, LOAD = 80 000 − 1.

```c
SysTick_Config(SystemCoreClock / 1000);   // CMSIS: 1 kHz tick, interrupt enabled

void SysTick_Handler(void) { ms_ticks++; }   // the handler
```

## Why it matters
- HAL uses it as its time base: `SysTick_Handler` calls `HAL_IncTick()`, `HAL_GetTick()` returns
  milliseconds since start, and `HAL_Delay()` waits on that.
- RTOSes (FreeRTOS) use it as the scheduler tick by default.
- 24 bits at 80 MHz is only about 0.2 s, so it isn't a long-interval timer.

## In our designs
- `HAL_Delay(500)` in Module 3's blink is SysTick at work. If SysTick's interrupt can't run
  (interrupts disabled, or you're inside a higher-priority ISR), `HAL_Delay` never returns.
- When FreeRTOS is added through CubeMX, it's usual to move HAL's time base to a hardware timer
  (TIM6 or similar) and leave SysTick to the RTOS.
- Use `HAL_GetTick()` for non-blocking timing in a [[Super Loop]]:
  `if (HAL_GetTick() - last >= 500) { last += 500; toggle(); }` (the unsigned subtraction handles
  wrap-around).

## Related
- [[SysTick Timer]]
- [[HAL Tick]]
- [[ARM Cortex-M - Index]]

## Check yourself
- What LOAD value gives a 1 ms tick at 32 MHz?
- Why does `HAL_Delay()` hang if called from an EXTI callback with a higher priority than SysTick?
- Why is `HAL_GetTick() - last >= 500` safe when the tick counter wraps?

## My notes


## Sources
- SysTick registers: PM0214, "SysTick timer (STK)"; `SysTick_Config`: CMSIS `core_cm4.h`.
- HAL time base: ST `stm32l4xx_hal.c` (`HAL_InitTick`, `HAL_IncTick`, `HAL_Delay`).
- Module 3: [03_gpio_uart/README.md](../../03_gpio_uart/README.md)
