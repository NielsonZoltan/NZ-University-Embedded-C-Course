  LL_APB2_GRP1_EnableClock(LL_APB2_GRP1_PERIPH_SYSCFG); // Needed for system config
  LL_IOP_GRP1_EnableClock(LL_IOP_GRP1_PERIPH_GPIOB);    // Enable GPIOB clock

  LL_GPIO_SetPinMode(GPIOB, LL_GPIO_PIN_3, LL_GPIO_MODE_OUTPUT);
  LL_GPIO_SetPinOutputType(GPIOB, LL_GPIO_PIN_3, LL_GPIO_OUTPUT_PUSHPULL);
  LL_GPIO_SetPinPull(GPIOB, LL_GPIO_PIN_3, LL_GPIO_PULL_NO);
  LL_GPIO_SetPinSpeed(GPIOB, LL_GPIO_PIN_3, LL_GPIO_SPEED_FREQ_LOW);

while (1)
  {
	  LL_GPIO_TogglePin(GPIOB, LL_GPIO_PIN_3);  // Toggle the LED
	  LL_mDelay(500);                           // Delay 500 ms
  }