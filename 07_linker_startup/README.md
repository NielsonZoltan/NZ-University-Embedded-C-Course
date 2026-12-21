# Module 7: Linker Scripts, Memory Maps, and Startup Code

Welcome to Module 7 of the NZ Embedded C Course. This module focuses on what happens *before* `main()` — memory layout, the linker script, the reset handler, and how variables are initialized. You'll look under the hood of STM32 firmware and gain deeper insight into embedded startup flow.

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

## 🏁 Done when

You're finished with this module when you can do these without AI (looking up exact names and values is fine), not when you've spent a set amount of time on it.

- [ ] Explain what happens between reset and `main()`: vector table, stack pointer, `.data` copy, `.bss` zeroing
- [ ] Find any variable in the `.map` file and say which section and memory region it ended up in, and why
- [ ] Explain why `.data` has two addresses (where it's stored, and where it lives while running)

---

## 💾 Git Instructions

```bash
cd students/YOUR_NAME/07_linker_startup
git add .
git commit -m "Module 7: linker script and startup analysis"
git push
```

---

## 🧪 Directory Structure

```plaintext
07_linker_startup/
├── README.md
└── examples/
    ├── custom_section_var.c
    ├── print_memory_symbols.c
    └── annotated_flash_ld.txt
```

> Use these files to learn how memory layout and firmware initialization works. Inspect your `.map` file to confirm section placement.
