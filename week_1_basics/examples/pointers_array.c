#include <stdio.h>

int main() {
    int nums[5] = {1, 2, 3, 4, 5}; // Declare and initialize an array of 5 integers
    int *ptr = nums; // Pointer to the first element of the array

    // Loop through the array using pointer arithmetic
    for (int i = 0; i < 5; i++) {
        // Access array elements using pointer notation
        printf("Value at index %d is %d\n", i, *(ptr + i));
    }

    return 0; // Indicate successful program termination
}
