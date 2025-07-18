# Week 6: Linker Scripts, Memory Maps, and Startup Code

Welcome to Week 6 of the NZ Embedded C Course. This week focuses on what happens *before* `main()` — memory layout, the linker script, the reset handler, and how variables are initialized. You'll look under the hood of STM32 firmware and gain deeper insight into embedded startup flow.

---

## ✅ Topics Covered

- Anatomy of STM32 memory: Flash, SRAM, stack, heap
- Linker script (`STM32L412KBUx_FLASH.ld`) structure
- Startup code: reset handler and vector table
- How `.data`, `.bss`, and `.text` are initialized
- `main()` entry and HAL initialization
- Custom linker sections and memory usage analysis

---

## 🛠️ Tasks

### Task 1: Examine and Annotate Linker Script
- Open `STM32L412KBUx_FLASH.ld`
- Understand sections: `MEMORY`, `.text`, `.data`, `.bss`, `.isr_vector`
- Add comments to describe each region's purpose

### Task 2: Add a Variable to a Custom Section
- Use `__attribute__((section(".my_section")))`
- Modify linker script to add `.my_section` in RAM
- Verify placement in `.map` file

### Task 3: Print Stack and Heap Size
- Use `&_end`, `__HeapLimit`, `__StackTop` symbols from linker
- Print size/addresses via UART

---

## 🔍 Concepts

- Role of `startup_stm32l412xx.s` (reset vector, copying data, zeroing bss)
- Stack vs heap boundaries
- Custom memory placement for DMA, fast access, etc.
- `nm` and `.map` file inspection

---

## 💾 Git Instructions

```bash
cd students/YOUR_NAME/week6
git add .
git commit -m "Week 6: linker script and startup analysis"
git push
```

---

## 🧪 Directory Structure

```plaintext
week6_linker_startup/
├── README.md
└── examples/
    ├── custom_section_var.c
    ├── print_memory_symbols.c
    └── annotated_flash_ld.txt
```

> Use these files to learn how memory layout and firmware initialization works. Inspect your `.map` file to confirm section placement.
