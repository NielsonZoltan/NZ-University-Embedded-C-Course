# NZ Embedded C Course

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
- Students are expected to commit code regularly and document progress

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

1. **Fork this repository** under your GitHub account.
2. Clone your fork to your development PC.
3. Navigate to your folder inside `students/YOUR_NAME/`.
4. Follow the instructions in each module's `README.md`, starting with `01_c_fundamentals/`.
5. Commit and push your progress regularly.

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
- [`ROADMAP.md`](ROADMAP.md): Proposed additions to the course
- `tools/`: Helper scripts; `tools/nzu` is the shared NZ University tools submodule (`git submodule update --init` after cloning)
- `students/`: Each student gets their own folder for code and solutions
- `teacher-notes/`: (Optional) Additional private mentoring materials

## License

- **Code** (C sources, scripts, and everything under `tools/`) is under the [MIT License](LICENSE).
- **Notes and course material** (concept notes, labs, flashcards, READMEs and other text) are under
  [CC BY 4.0](LICENSE-docs). You may share and adapt them, including commercially, if you credit
  NZ University (Nielson Zoltan) and link back to this repository.
- `tools/nzu` is a separate repository ([NZ-University-Tools](https://github.com/NielsonZoltan/NZ-University-Tools)) under its own MIT License.
- Some notes under `reference/` contain text taken from STMicroelectronics, Arm and GNU toolchain sources. That text
  stays under its original licenses; see [NOTICE](NOTICE).
