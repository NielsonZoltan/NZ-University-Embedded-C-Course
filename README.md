# NZ Embedded C Course

Welcome to the NZ University Embedded C Training Course.

This course teaches you the essential C and STM32 skills to become a firmware engineer. Each week has its own folder (e.g., `week1_basics`, `week2_gpio_uart`, etc.) with instructions, examples, and challenges.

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
- Each week builds on previous material—complete tasks sequentially
- Students are expected to commit code regularly and document progress

---

## 🖥️ Software Requirements

- [VS Code](https://code.visualstudio.com/) with C/C++ extension (recommended)
- [STM32CubeIDE](https://www.st.com/en/development-tools/stm32cubeide.html) for STM32 development and debugging
- [MSYS2](https://www.msys2.org/) or GCC toolchain for C compilation (Week 1 desktop exercises)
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
4. Follow instructions in each `weekX/README.md`.
5. Commit and push your progress regularly.

---

## 📚 Weekly Breakdown

| Week | Topic                                   |
|------|-----------------------------------------|
| 1    | C Basics, Memory, Bitwise Ops           |
| 1.5  | C Deep Dive: Build Model, Pointers, Gotchas, Ring Buffer |
| 2    | GPIO, UART, CubeIDE Setup               |
| 3    | Timers, Interrupts, HAL vs LL           |
| 4    | SPI/I2C, Registers, CMSIS Layer         |
| 5    | ADC, PWM, Analog Peripherals            |
| 6    | Linker Scripts, Startup Code, Memory    |
| 7    | HAL, LL, CMSIS, Project Structure       |
| 8    | Capstone Project, Debugging, Review     |

---

## 📁 Folder Structure

- `weekX_*` folders: Weekly lessons with README + starter/example code
- [`Firmware - Map.md`](Firmware%20-%20Map.md): Start of the **Obsidian vault**. Open this folder as a vault in Obsidian; `concepts/` has a note per idea, `reference/` covers every register, driver function and tool option
- [`SKILLS_CHECKLIST.md`](SKILLS_CHECKLIST.md): Find your level, and see what "done" looks like
- [`flashcards/`](flashcards/): Anki flashcards, ordered by learning dependency and tagged by priority (see its README)
- [`ROADMAP.md`](ROADMAP.md): Proposed additions to the course
- `tools/`: Shared helper scripts
- `students/`: Each student gets their own folder for code and solutions
- `teacher-notes/`: (Optional) Additional private mentoring materials
