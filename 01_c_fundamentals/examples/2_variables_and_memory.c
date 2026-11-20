#include <stdio.h>

volatile int button_state = 0;

void update_state() {
    static int counter = 0;
    counter++;
    printf("Counter: %d\n", counter);
}

int main() 
{
	update_state();
	update_state();
	return 0;
}
