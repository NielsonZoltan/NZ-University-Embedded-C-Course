---
tags: [concept, architecture, group-buses]
status: seed
---
# Bus Matrix

## The idea
The interconnect letting several bus masters (CPU, DMA) reach several slaves at once.

**Masters** start transfers: the Cortex-M4's instruction bus (I-code), data bus (D-code) and
system bus (S-bus), and the DMA controllers. **Slaves** answer them: flash, SRAM, and the
peripheral buses (AHB, and through bridges, APB1 and APB2).

The bus matrix is a switch between them. Two masters can work at the same time if they go to
*different* slaves: the CPU fetches code from flash while the DMA copies ADC results into SRAM. If
both want the same slave, an arbiter makes one wait a few cycles.

```
 CPU I-code ─┐          ┌─ Flash
 CPU D-code ─┤  BUS     ├─ SRAM1 / SRAM2
 CPU S-bus  ─┤  MATRIX  ├─ AHB1 periph ─ bridges ─ APB1 / APB2 periph
 DMA1, DMA2 ─┘          └─ AHB2 periph (GPIO, ADC)
```

## Why it matters
- It's why [[DMA]] is useful: data moves without stealing every CPU cycle.
- Peripherals on a slow APB bus take several cycles per access, so tight loops polling an APB
  register are slower than you'd expect.
- APB clocks can be divided down from the system clock, which changes the clock a timer or UART
  sees ([[Clock Tree]]).

## In our designs
- On the STM32L412, the GPIO ports are on AHB2, which is why they're fast to toggle and why their
  clock enable is in `RCC_AHB2ENR`; USART2 and TIM2 are on APB1 (`RCC_APB1ENR1`).
- The block diagram in the STM32L412 datasheet and the "System architecture" section of RM0394
  show which master can reach which slave.

## Related
- [[Bus Master]]
- [[Computer Architecture - Index]]

## Check yourself
- Name the bus masters on the STM32L412.
- Can the CPU and DMA access memory at the same time? When does one of them have to wait?
- Which RCC register enables the GPIOB clock, and what does that tell you about where GPIOB sits?

## My notes


## Sources
- System architecture and bus matrix: RM0394, "System and memory overview".
- Peripheral bus assignment: STM32L412xx datasheet block diagram; RCC enable registers in RM0394.
