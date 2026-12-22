# Course Roadmap (proposal)

Ideas for growing the course. **Nothing here is decided.** It's a starting point for a
conversation about where the course goes next.

---

## 1. Structure

**Proposal: keep one firmware course, and put more C into it.** Splitting into separate C and
embedded courses would mean learning C with no hardware to make it matter. Hardware is the
motivation, so the C works better alongside it.

- **Done:** added [Module 2: C in Depth](02_c_in_depth/) after the C basics.
- **Done:** replaced weeks and days with modules ordered by dependency. Each module ends with a
  **Done when** list, so you finish it by showing you can do it, not when the time runs out. New
  material becomes a new module in the right place, and later folders are renumbered.
- **Next:** add a short "C Spotlight" to each module, tying one language topic to that module's
  hardware (see section 2).
- **Later:** a separate **Hardware** course (see section 4). That material is a different skill
  set, and it suits a different audience.

---

## 2. C Spotlight per module

One short section per module README: the concept, a code snippet, and one "predict the output" exercise.

| Module | Hardware topic | C spotlight | Why it fits there |
|------|----------------|-------------|-------------------|
| 3 | GPIO, UART | Strings, `snprintf`, buffer overflows | Building UART messages is where students first overflow a buffer |
| 4 | Timers, interrupts | `volatile`, race conditions, callbacks and function pointers | HAL callbacks *are* function pointers; ISR variables need `volatile` |
| 5 | SPI, I2C | Structs, unions, packing, endianness | Parsing sensor bytes into values |
| 6 | ADC, DAC | Integer promotion, fixed-point maths | ADC-to-millivolt conversion is the classic overflow bug |
| 7 | Linker, startup | Storage classes; where `static`/`const`/globals end up in memory | Ties `.data`/`.bss`/`.rodata` back to C keywords |
| 8 | HAL/LL/CMSIS, structure | Header design, opaque types, module APIs | The module is already about modularising |
| 9 | Capstone | State machines with `enum` + `switch`, or tables of function pointers | The capstone uses a state machine |

---

## 3. Missing embedded modules

In priority order. Each one could be a new module or slot into an existing one.

1. **Reading the reference manual and datasheet.** Available in Module 3 as the
   [GPIO reference-manual lab](03_gpio_uart/gpio-reference-manual-lab.md). Configure one pin
   from the manufacturer documentation, then compare with what CubeMX generates.
2. **Debugging.** Breakpoints, watch windows, the HardFault handler, reading a call stack; using
   a logic analyzer on the module 5 SPI/I2C buses.
3. **DMA.** Mentioned throughout, but no module has a task on it. UART RX through DMA into a ring buffer.
4. **Ring buffers and ISR-to-main communication.** The module 2 ring buffer exercise, wired up to real UART RX.
5. **State machines earlier.** Introduce them around module 4 (button debounce), not first in the capstone.
6. **Optional advanced:** an RTOS (FreeRTOS tasks and queues), low-power modes, watchdog,
   bootloaders, unit testing of firmware on the PC.

---

## 4. Possible Hardware course

A separate track for the electronics side. The [Components flashcards](flashcards/5_hardware/5.1_components.toml) are a seed for it.

- Reading schematics; Ohm's law and power in practice
- Component selection: what to compare in a datasheet (passives, MOSFETs, regulators, op-amps)
- Power: LDO vs buck, decoupling, thermal calculations
- Digital interfacing: pull-ups, level shifting, protection (TVS diodes, flyback diodes)
- Analog: filtering in front of an ADC, op-amp buffers
- PCB design in KiCad: schematic, then layout, then ordering a board
- Bring-up: first power-on, and using the scope and multimeter
