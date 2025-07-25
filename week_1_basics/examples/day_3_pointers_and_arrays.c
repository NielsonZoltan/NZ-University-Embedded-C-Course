#include <stdio.h>

int main() {
int nums[5] = {1, 2, 3, 4, 5};
int *ptr = nums;

for (int i = 0; i < 5; i++) {
    printf("%d ", *(ptr + i));
}
}
