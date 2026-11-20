#include "main.h"

extern DAC_HandleTypeDef hdac1;

void dac_ramp_waveform_example(void) {
    HAL_DAC_Start(&hdac1, DAC_CHANNEL_1);

    while (1) {
        for (uint32_t val = 0; val < 4096; val += 128) {
            HAL_DAC_SetValue(&hdac1, DAC_CHANNEL_1, DAC_ALIGN_12B_R, val);
            HAL_Delay(10);
        }
    }
}
