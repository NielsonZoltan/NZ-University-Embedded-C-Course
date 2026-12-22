# NZ Embedded C Course

> Part of **[NZ University](https://github.com/NielsonZoltan)**, open courses in firmware and hardware engineering from
> Nielson Zoltan: [Embedded C](https://github.com/NielsonZoltan/NZ-University-Embedded-C-Course) ·
> [Motor Control](https://github.com/NielsonZoltan/NZ-University-Motor-Control-Course) ·
> [Hardware](https://github.com/NielsonZoltan/NZ-University-Hardware-Course).
> Questions and ideas go in [Discussions](../../discussions).

Welcome to the NZ University Embedded C Training Course.

This course teaches you the essential C and STM32 skills to become a firmware engineer. The course is split into numbered modules (`01_c_fundamentals`, `02_c_in_depth`, and so on), each with its own folder of instructions, examples, and challenges. Modules are ordered by what depends on what, not by the calendar: take each one at your own pace, and move on when you can pass its **Done when** list.

---

## 🧑‍💻 Concepts Covered

- C language fundamentals for embedded systems
- Bitwise operations, pointers, arrays, and memory management
- STM32 microcontroller architecture and peripheral interfacing
- GPIO, UART, SPI, I2C, ADC, DAC, and timers
- Interrupts, callback functions, and event-driven programming
- HAL, LL, and CMSIS abstraction layers
- Linker scripts, startup code, and memory mapping
- Project structure, modular code, and version control (Git)
- Debugging techniques and troubleshooting
- Capstone project integrating all concepts

---

## 📝 Notes & Assumptions

- Basic programming experience (any language) is recommended
- Course examples use STM32L412KB NUCLEO-32 board (or similar STM32 device)
- All code is written in C, targeting bare-metal STM32 firmware
- Each module builds on the ones before it, so work through them in order
- Commit your code regularly and note what you learned as you go

---

## 🖥️ Software Requirements

- [VS Code](https://code.visualstudio.com/) with C/C++ extension (recommended)
- [STM32CubeIDE](https://www.st.com/en/development-tools/stm32cubeide.html) for STM32 development and debugging
- [MSYS2](https://www.msys2.org/) or GCC toolchain for C compilation (Modules 1 and 2 desktop exercises)
- Git for version control

---

## 🔌 Hardware Requirements

- STM32 NUCLEO-32 L412KB board (or compatible STM32 development board)
- USB cable for programming/debugging
- Breadboard, jumper wires, LEDs, buttons, potentiometer, and basic electronic components for labs
- Optional: Logic analyzer or oscilloscope for advanced debugging

---

## 🚀 Getting Started

1. Clone it with its tools submodule:
   `git clone --recurse-submodules https://github.com/NielsonZoltan/NZ-University-Embedded-C-Course.git`
   (to keep your own code and progress on GitHub, fork it first and clone your fork).
2. Follow each module's `README.md`, starting with [`01_c_fundamentals/`](01_c_fundamentals/). Move on when you can
   pass its **Done when** list.
3. For the theory, open the folder in [Obsidian](https://obsidian.md) (free) with *Open folder as vault* and start at
   [Firmware - Map](Firmware%20-%20Map.md). It's plain markdown, so GitHub and any editor can read it too.
4. Optional: load the [flashcards](flashcards/) into Anki, and check your level with the
   [skills checklist](SKILLS_CHECKLIST.md).

---

## 🎓 Learn with the AI teacher
Open the course in [Claude Code](https://claude.com/claude-code) and ask it to teach or test you. It starts with the
tests, so you skip what you can already do. Your progress stays in one private file on your computer,
`~/NZ-University/Progress.md`, shared by every course. Notes you choose to write go in [`my-notes/`](my-notes/).

---

## 📚 Modules

| Module | Folder | Topic |
|--------|--------|-------|
| 1 | [`01_c_fundamentals`](01_c_fundamentals/) | C Basics, Memory, Bitwise Ops |
| 2 | [`02_c_in_depth`](02_c_in_depth/) | Build Model, Pointers, Gotchas, Ring Buffer |
| 3 | [`03_gpio_uart`](03_gpio_uart/) | GPIO, UART, CubeIDE Setup |
| 4 | [`04_timers_interrupts`](04_timers_interrupts/) | Timers, Interrupts, HAL vs LL |
| 5 | [`05_spi_i2c`](05_spi_i2c/) | SPI/I2C, Registers, CMSIS Layer |
| 6 | [`06_adc_dac`](06_adc_dac/) | ADC, PWM, Analog Peripherals |
| 7 | [`07_linker_startup`](07_linker_startup/) | Linker Scripts, Startup Code, Memory |
| 8 | [`08_hal_ll_cmsis`](08_hal_ll_cmsis/) | HAL, LL, CMSIS, Project Structure |
| 9 | [`09_capstone`](09_capstone/) | Capstone Project, Debugging, Review |

New material gets a new module in the right place, and the folders after it are renumbered.

---

## 📁 Folder Structure

- `NN_*` folders: the modules, each with a README (ending in **Done when**) and example code
- [`Firmware - Map.md`](Firmware%20-%20Map.md): Start of the **Obsidian vault**. Open this folder as a vault in Obsidian; `concepts/` has a note per idea, `reference/` covers every register, driver function and tool option
- [`SKILLS_CHECKLIST.md`](SKILLS_CHECKLIST.md): Find your level, and see what "done" looks like
- [`flashcards/`](flashcards/): Anki flashcards, ordered by learning dependency and tagged by priority (see its README)
- [`my-notes/`](my-notes/): Your own notes, if you want any
- [`ROADMAP.md`](ROADMAP.md): Proposed additions to the course
- `tools/`: Helper scripts; `tools/nzu` is the shared NZ University tools submodule (`git submodule update --init` after a plain clone)

## License

- **Code** (C sources, scripts, and everything under `tools/`) is under the [MIT License](LICENSE).
- **Notes and course material** (concept notes, labs, flashcards, READMEs and other text) are under
  [CC BY 4.0](LICENSE-docs). You may share and adapt them, including commercially, if you credit
  NZ University (Nielson Zoltan) and link back to this repository.
- `tools/nzu` is a separate repository ([NZ-University-Tools](https://github.com/NielsonZoltan/NZ-University-Tools)) under its own MIT License.
- Some notes under `reference/` contain text taken from STMicroelectronics, Arm and GNU toolchain sources. That text
  stays under its original licenses; see [NOTICE](NOTICE).
