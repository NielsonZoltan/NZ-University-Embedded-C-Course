# Week 1: C Language Essentials for Embedded Systems

Welcome to Week 1 of the NZ Embedded C Course. This week focuses on building a strong foundation in C with an emphasis on embedded system use cases.

---

## 🛠️ Environment Setup (Windows 11)

### Option 1: MSYS2 + GCC
1. Download and install MSYS2: https://www.msys2.org
2. Open MSYS2 terminal and run:
   ```sh
   pacman -Syu
   pacman -S mingw-w64-x86_64-gcc
   ```
3. Restart MSYS2 and use:
   ```sh
   gcc --version
   ```

### Option 2: VS Code + C Extension
- Install [VS Code](https://code.visualstudio.com/)
- Add the **C/C++ Extension** from Microsoft
- Create a folder and use `main.c` as entry point

---

## ✅ Topics Covered

- Basic C syntax (`main`, `printf`)
- Data types, variables, scope
- Pointers and arrays
- Bitwise operations
- Structs, enums, and typedef
- Simulated I/O and delays

---

## 💡 Daily Progress

### Day 1: Hello, World!
```c
#include <stdio.h>

int main() {
    for (int i = 0; i < 10; i++) {
        printf("Counter: %d\n", i);
    }
    return 0;
}
```

### Day 2: Variables and Memory
```c
volatile int button_state = 0;

void update_state() {
    static int counter = 0;
    counter++;
    printf("Counter: %d\n", counter);
}
```

### Day 3: Pointers and Arrays
```c
int nums[5] = {1, 2, 3, 4, 5};
int *ptr = nums;

for (int i = 0; i < 5; i++) {
    printf("%d ", *(ptr + i));
}
```

### Day 4: Bitwise Operations
```c
#define LED_PIN 3

void set_bit(uint8_t *reg, uint8_t bit) {
    *reg |= (1 << bit);
}
```

### Day 5: Structs and Enums
```c
typedef struct {
    int pin;
    int mode; // 0 = input, 1 = output
} PinConfig;

void configure_pin(PinConfig cfg) {
    printf("Pin %d set to mode %d\n", cfg.pin, cfg.mode);
}
```

### Day 6: Software Blinky Simulation
```c
#define LED_PIN 2

void delay() {
    for (volatile int i = 0; i < 100000; i++);
}

int main() {
    uint8_t GPIO_ODR = 0;
    while (1) {
        GPIO_ODR ^= (1 << LED_PIN);
        printf("LED: %d\n", (GPIO_ODR >> LED_PIN) & 1);
        delay();
    }
}
```

---

## 💾 Git Instructions

```bash
cd students/YOUR_NAME/week1
git init
git add .
git commit -m "Initial commit for week 1"
git remote add origin git@github.com:YOUR_USERNAME/NZ-University-Embedded-C-Course.git
git push -u origin main
```

---

## 🧪 Directory Structure

```plaintext
week1_basics/
├── README.md         <-- This file
└── examples/
    ├── hello_world.c
    ├── pointers_array.c
    ├── gpio_simulation.c
    └── bitwise_helpers.c
```
