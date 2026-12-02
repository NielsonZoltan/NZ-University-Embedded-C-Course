---
tags: [reference, index, c-library]
status: stub
gen: c200904b68c8
---
# math.h

The C library header `<math.h>` as provided by newlib (the C library in the ARM GNU toolchain).

| Function | What it does |
|---|---|
| [[acos()]] | Arc cosine, in radians |
| [[acosh()]] | Inverse hyperbolic cosine |
| [[asin()]] | Arc sine, in radians |
| [[asinh()]] | Inverse hyperbolic sine |
| [[atan()]] | Arc tangent, in radians |
| [[atan2()]] | Arc tangent of y/x, using the signs to pick the quadrant (-pi..pi) |
| [[atanh()]] | Inverse hyperbolic tangent |
| [[cbrt()]] | Cube root |
| [[ceil()]] | Round up to the next integer |
| [[copysign()]] | x's magnitude with y's sign |
| [[cos()]] | Cosine of an angle in radians |
| [[cosh()]] | Hyperbolic cosine |
| [[drem()]] |  |
| [[erf()]] | Error function |
| [[erfc()]] | Complementary error function |
| [[exp()]] | e raised to the power x |
| [[exp10()]] |  |
| [[exp2()]] | 2 raised to the power x |
| [[expm1()]] | e^x - 1, accurate for small x |
| [[fabs()]] | Absolute value of a floating-point number |
| [[fdim()]] | Positive difference: max(x - y, 0) |
| [[finite()]] |  |
| [[floor()]] | Round down to the next integer |
| [[fma()]] | x*y + z with a single rounding (fused multiply-add) |
| [[fmax()]] | Larger of two values (ignores a NaN) |
| [[fmin()]] | Smaller of two values (ignores a NaN) |
| [[fmod()]] | Floating-point remainder of x/y, same sign as x |
| [[frexp()]] | Split a number into a fraction and a power of 2 |
| [[gamma()]] |  |
| [[gamma_r()]] |  |
| [[gammaf_r()]] |  |
| [[hypot()]] | sqrt(x*x + y*y) without overflow in between |
| [[ilogb()]] | Binary exponent of a number, as an int |
| [[infinity()]] |  |
| [[isinf()]] |  |
| [[isnan()]] |  |
| [[j0()]] |  |
| [[j1()]] |  |
| [[jn()]] |  |
| [[ldexp()]] | Multiply by a power of 2: x * 2^n |
| [[lgamma()]] | Log of the absolute value of the gamma function |
| [[lgamma_r()]] |  |
| [[lgammaf_r()]] |  |
| [[llrint()]] | Round to a long long using the current rounding mode |
| [[llround()]] | Round to the nearest long long, halves away from zero |
| [[log()]] | Natural logarithm (base e) |
| [[log10()]] | Base-10 logarithm |
| [[log1p()]] | log(1 + x), accurate for small x |
| [[log2()]] | Base-2 logarithm |
| [[logb()]] | Binary exponent of a number, as a floating-point value |
| [[lrint()]] | Round to a long using the current rounding mode |
| [[lround()]] | Round to the nearest long, halves away from zero |
| [[modf()]] | Split a number into integer and fractional parts |
| [[nan()]] | Make a quiet NaN |
| [[nearbyint()]] | Round to an integer using the current rounding mode, no inexact exception |
| [[nextafter()]] | Next representable value after x toward y |
| [[nexttoward()]] | Next representable value after x toward a long double y |
| [[pow()]] | x raised to the power y |
| [[pow10()]] |  |
| [[remainder()]] | IEEE remainder of x/y (rounded quotient) |
| [[remquo()]] | IEEE remainder plus low bits of the quotient |
| [[rint()]] | Round to an integer using the current rounding mode |
| [[round()]] | Round to the nearest integer, halves away from zero |
| [[scalbln()]] | Multiply by a power of the radix, long exponent |
| [[scalbn()]] | Multiply by a power of the radix: x * 2^n |
| [[sin()]] | Sine of an angle in radians |
| [[sincos()]] |  |
| [[sinh()]] | Hyperbolic sine |
| [[sqrt()]] | Square root |
| [[tan()]] | Tangent of an angle in radians |
| [[tanh()]] | Hyperbolic tangent |
| [[tgamma()]] | Gamma function |
| [[trunc()]] | Round toward zero (drop the fraction) |
| [[y0()]] |  |
| [[y1()]] |  |
| [[yn()]] |  |

## Related
- [[C Standard Library]]
- [[newlib]]

## My notes


## Sources
- newlib C library headers (GNU Tools for STM32, `arm-none-eabi/include`); ISO C standard (C17), clause 7
