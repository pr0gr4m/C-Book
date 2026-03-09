# ISO/IEC 9899:2023 (N3054) 번역

원본: `C23/splits/out_offset19/44_P19_annex_F_H_part02.pdf`  
범위: Annex F.10.1.14 ~ F.10.14.1

##### F.10.1.14 The tanpi functions

1

- `tanpi(±0)`은 `±0`을 반환한다.
- 양의 짝수 정수와 음의 홀수 정수 `n`에 대해 `tanpi(n)`은 `+0`을 반환한다.
- 양의 홀수 정수와 음의 짝수 정수 `n`에 대해 `tanpi(n)`은 `-0`을 반환한다.
- 짝수 정수 `n`에 대해 `tanpi(n + 1/2)`는 `+∞`를 반환하고 "divide-by-zero" 부동소수점 예외를 발생시킨다.
- 홀수 정수 `n`에 대해 `tanpi(n + 1/2)`는 `-∞`를 반환하고 "divide-by-zero" 부동소수점 예외를 발생시킨다.
- `tanpi(±∞)`는 NaN을 반환하고 "invalid" 부동소수점 예외를 발생시킨다.

#### F.10.2 Hyperbolic functions

##### F.10.2.1 The acosh functions

1

- `acosh(1)`은 `+0`을 반환한다.
- `x < 1`일 때 `acosh(x)`는 NaN을 반환하고 "invalid" 부동소수점 예외를 발생시킨다.
- `acosh(+∞)`는 `+∞`를 반환한다.

##### F.10.2.2 The asinh functions

1

- `asinh(±0)`은 `±0`을 반환한다.
- `asinh(±∞)`는 `±∞`를 반환한다.

##### F.10.2.3 The atanh functions

1

- `atanh(±0)`은 `±0`을 반환한다.
- `atanh(±1)`은 `±∞`를 반환하고 "divide-by-zero" 부동소수점 예외를 발생시킨다.
- `|x| > 1`일 때 `atanh(x)`는 NaN을 반환하고 "invalid" 부동소수점 예외를 발생시킨다.

##### F.10.2.4 The cosh functions

1

- `cosh(±0)`은 `1`을 반환한다.
- `cosh(±∞)`는 `+∞`를 반환한다.

##### F.10.2.5 The sinh functions

1

- `sinh(±0)`은 `±0`을 반환한다.
- `sinh(±∞)`는 `±∞`를 반환한다.

##### F.10.2.6 The tanh functions

1

- `tanh(±0)`은 `±0`을 반환한다.
- `tanh(±∞)`는 `±1`을 반환한다.

#### F.10.3 Exponential and logarithmic functions

##### F.10.3.1 The exp functions

1

- `exp(±0)`은 `1`을 반환한다.
- `exp(-∞)`는 `+0`을 반환한다.
- `exp(+∞)`는 `+∞`를 반환한다.

##### F.10.3.2 The exp10 functions

1

- `exp10(±0)`은 `1`을 반환한다.
- `exp10(-∞)`는 `+0`을 반환한다.
- `exp10(+∞)`는 `+∞`를 반환한다.

##### F.10.3.3 The exp10m1 functions

1

- `exp10m1(±0)`은 `±0`을 반환한다.
- `exp10m1(-∞)`는 `-1`을 반환한다.
- `exp10m1(+∞)`는 `+∞`를 반환한다.

##### F.10.3.4 The exp2 functions

1

- `exp2(±0)`은 `1`을 반환한다.
- `exp2(-∞)`는 `+0`을 반환한다.
- `exp2(+∞)`는 `+∞`를 반환한다.

##### F.10.3.5 The exp2m1 functions

1

- `exp2m1(±0)`은 `±0`을 반환한다.
- `exp2m1(-∞)`는 `-1`을 반환한다.
- `exp2m1(+∞)`는 `+∞`를 반환한다.

##### F.10.3.6 The expm1 functions

1

- `expm1(±0)`은 `±0`을 반환한다.
- `expm1(-∞)`는 `-1`을 반환한다.
- `expm1(+∞)`는 `+∞`를 반환한다.

##### F.10.3.7 The frexp functions

1

- `frexp(±0, exp)`는 `±0`을 반환하고 `exp`가 가리키는 객체에 `0`을 저장한다.
- `frexp(±∞, exp)`는 `±∞`를 반환하고 `exp`가 가리키는 객체에는 unspecified 값을 저장한다.
- `frexp(NaN, exp)`는 `exp`가 가리키는 객체에 unspecified 값을 저장한다(그리고 NaN을 반환한다).

2 `value`가 signaling NaN이 아니면 `frexp`는 부동소수점 예외를 발생시키지 않는다.

3 반환값은 현재 반올림 방향 모드와 무관하다.

4 2진 시스템에서 `frexp` 함수의 본체는 다음과 같을 수 있다.

```c
{
    *exp = (value == 0) ? 0 : (int)(1 + logb(value));
    return scalbn(value, -(*exp));
}
```

##### F.10.3.8 The ilogb functions

1 올바른 결과가 반환형의 범위에 표현 가능하면 반환값은 정확하며 현재 반올림 방향 모드와 무관하다.

2 올바른 결과가 반환형의 범위를 벗어나면 수치 결과는 unspecified이고 "invalid" 부동소수점 예외가 발생한다.

3 `x`가 0, 무한대, 또는 NaN일 때 `ilogb(x)`는 "invalid" 부동소수점 예외를 발생시키고 7.12.6.8에 규정된 값을 반환한다.

##### F.10.3.9 The ldexp functions

1 2진 시스템에서 `ldexp(x, exp)`는 `scalbn(x, exp)`와 동등하다.

##### F.10.3.10 The llogb functions

1 `llogb` 함수들은 `ilogb` 함수들과 동등하다. 다만 `llogb` 함수들은 `long int` 형의 결과를 결정한다는 점만 다르다.

##### F.10.3.11 The log functions

1

- `log(±0)`은 `-∞`를 반환하고 "divide-by-zero" 부동소수점 예외를 발생시킨다.
- `log(1)`은 `+0`을 반환한다.
- `x < 0`일 때 `log(x)`는 NaN을 반환하고 "invalid" 부동소수점 예외를 발생시킨다.
- `log(+∞)`는 `+∞`를 반환한다.

##### F.10.3.12 The log10 functions

1

- `log10(±0)`은 `-∞`를 반환하고 "divide-by-zero" 부동소수점 예외를 발생시킨다.
- `log10(1)`은 `+0`을 반환한다.
- `x < 0`일 때 `log10(x)`는 NaN을 반환하고 "invalid" 부동소수점 예외를 발생시킨다.
- `log10(+∞)`는 `+∞`를 반환한다.

##### F.10.3.13 The log10p1 functions

1

- `log10p1(±0)`은 `±0`을 반환한다.
- `log10p1(-1)`은 `-∞`를 반환하고 "divide-by-zero" 부동소수점 예외를 발생시킨다.
- `x < -1`일 때 `log10p1(x)`는 NaN을 반환하고 "invalid" 부동소수점 예외를 발생시킨다.
- `log10p1(+∞)`는 `+∞`를 반환한다.

##### F.10.3.14 The log1p and logp1 functions

1

- `logp1(±0)`은 `±0`을 반환한다.
- `logp1(-1)`은 `-∞`를 반환하고 "divide-by-zero" 부동소수점 예외를 발생시킨다.
- `x < -1`일 때 `logp1(x)`는 NaN을 반환하고 "invalid" 부동소수점 예외를 발생시킨다.
- `logp1(+∞)`는 `+∞`를 반환한다.

`log1p` 함수들은 `logp1` 함수들과 동등하다.

##### F.10.3.15 The log2 functions

1

- `log2(±0)`은 `-∞`를 반환하고 "divide-by-zero" 부동소수점 예외를 발생시킨다.
- `log2(1)`은 `+0`을 반환한다.
- `x < 0`일 때 `log2(x)`는 NaN을 반환하고 "invalid" 부동소수점 예외를 발생시킨다.
- `log2(+∞)`는 `+∞`를 반환한다.

##### F.10.3.16 The log2p1 functions

1

- `log2p1(±0)`은 `±0`을 반환한다.
- `log2p1(-1)`은 `-∞`를 반환하고 "divide-by-zero" 부동소수점 예외를 발생시킨다.
- `x < -1`일 때 `log2p1(x)`는 NaN을 반환하고 "invalid" 부동소수점 예외를 발생시킨다.
- `log2p1(+∞)`는 `+∞`를 반환한다.

##### F.10.3.17 The logb functions

1

- `logb(±0)`은 `-∞`를 반환하고 "divide-by-zero" 부동소수점 예외를 발생시킨다.
- `logb(±∞)`는 `+∞`를 반환한다.

2 반환값은 정확하며 현재 반올림 방향 모드와 무관하다.

##### F.10.3.18 The modf functions

1

- `modf(±x, iptr)`는 `x`와 같은 부호를 가진 결과를 반환한다.
- `modf(±∞, iptr)`는 `±0`을 반환하고 `iptr`가 가리키는 객체에 `±∞`를 저장한다.
- `modf(NaN, iptr)`는 `iptr`가 가리키는 객체에 NaN을 저장한다(그리고 NaN을 반환한다).

2 반환값들은 정확하며 현재 반올림 방향 모드와 무관하다.

3 `modf`는 다음과 같이 구현된 것처럼 동작한다.

```c
#include <math.h>
#include <fenv.h>
#pragma STDC FENV_ACCESS ON
double modf(double value, double *iptr)
{
    int save_round = fegetround();
    fesetround(FE_TOWARDZERO);
    *iptr = nearbyint(value);
    fesetround(save_round);
    return copysign(
        isinf(value) ? 0.0 :
        value - (*iptr), value);
}
```

##### F.10.3.19 The scalbn and scalbln functions

1

- `scalbn(±0, n)`은 `±0`을 반환한다.
- `scalbn(x, 0)`은 `x`를 반환한다.
- `scalbn(±∞, n)`은 `±∞`를 반환한다.

2 계산이 overflow나 underflow를 일으키지 않으면 반환값은 정확하며 현재 반올림 방향 모드와 무관하다.

#### F.10.4 Power and absolute value functions

##### F.10.4.1 The cbrt functions

1

- `cbrt(±0)`은 `±0`을 반환한다.
- `cbrt(±∞)`는 `±∞`를 반환한다.

##### F.10.4.2 The compoundn functions

1

- `compoundn(x, 0)`은 `x > -1` 또는 `x`가 NaN이면 `1`을 반환한다.
- `x < -1`일 때 `compoundn(x, n)`은 NaN을 반환하고 "invalid" 부동소수점 예외를 발생시킨다.
- `compoundn(-1, n)`은 `n < 0`이면 `+∞`를 반환하고 divide-by-zero 부동소수점 예외를 발생시킨다.
- `compoundn(-1, n)`은 `n > 0`이면 `+0`을 반환한다.

##### F.10.4.3 The fabs functions

1

- `fabs(±0)`은 `+0`을 반환한다.
- `fabs(±∞)`는 `+∞`를 반환한다.

2 `fabs(x)`는 `x`가 signaling NaN이어도 부동소수점 예외를 발생시키지 않는다. 반환값은 현재 반올림 방향 모드와 무관하다.

##### F.10.4.4 The hypot functions

1

- `hypot(x, y)`, `hypot(y, x)`, `hypot(x, -y)`는 동등하다.
- `x`가 NaN이 아니면 `hypot(x, ±0)`은 `x`의 절대값을 반환한다.
- `hypot(±∞, y)`는 `y`가 NaN이어도 `+∞`를 반환한다.
- `x`가 `±∞`가 아니면 `hypot(x, NaN)`은 NaN을 반환한다.

##### F.10.4.5 The pow functions

1

- `pow(±0, y)`는 `y`가 홀수 정수이고 `0`보다 작으면 `±∞`를 반환하고 "divide-by-zero" 부동소수점 예외를 발생시킨다.
- `pow(±0, y)`는 `y < 0`이고 유한하며 홀수 정수가 아니면 `+∞`를 반환하고 "divide-by-zero" 부동소수점 예외를 발생시킨다.
- `pow(±0, -∞)`는 `+∞`를 반환한다.
- `pow(±0, y)`는 `y`가 홀수 정수이고 `0`보다 크면 `±0`을 반환한다.
- `pow(±0, y)`는 `y > 0`이고 홀수 정수가 아니면 `+0`을 반환한다.
- `pow(-1, ±∞)`는 `1`을 반환한다.
- `pow(+1, y)`는 `y`가 NaN인 경우를 포함한 모든 `y`에 대해 `1`을 반환한다.
- `pow(x, ±0)`은 `x`가 NaN인 경우를 포함한 모든 `x`에 대해 `1`을 반환한다.
- `x`가 유한하고 `x < 0`이며 `y`가 유한한 비정수이면 `pow(x, y)`는 NaN을 반환하고 "invalid" 부동소수점 예외를 발생시킨다.
- `pow(x, -∞)`는 `|x| < 1`이면 `+∞`를 반환한다.
- `pow(x, -∞)`는 `|x| > 1`이면 `+0`을 반환한다.
- `pow(x, +∞)`는 `|x| < 1`이면 `+0`을 반환한다.
- `pow(x, +∞)`는 `|x| > 1`이면 `+∞`를 반환한다.
- `pow(-∞, y)`는 `y`가 홀수 정수이고 `0`보다 작으면 `-0`을 반환한다.
- `pow(-∞, y)`는 `y < 0`이고 홀수 정수가 아니면 `+0`을 반환한다.
- `pow(-∞, y)`는 `y`가 홀수 정수이고 `0`보다 크면 `-∞`를 반환한다.
- `pow(-∞, y)`는 `y > 0`이고 홀수 정수가 아니면 `+∞`를 반환한다.
- `pow(+∞, y)`는 `y < 0`이면 `+0`을 반환한다.
- `pow(+∞, y)`는 `y > 0`이면 `+∞`를 반환한다.

##### F.10.4.6 The pown functions

1

- `pown(x, 0)`은 signaling NaN이 아닌 모든 `x`에 대해 `1`을 반환한다.
- `pown(±0, n)`은 `n`이 홀수이고 `0`보다 작으면 `±∞`를 반환하고 "divide-by-zero" 부동소수점 예외를 발생시킨다.
- `pown(±0, n)`은 `n`이 짝수이고 `0`보다 작으면 `+∞`를 반환하고 "divide-by-zero" 부동소수점 예외를 발생시킨다.
- `pown(±0, n)`은 `n`이 짝수이고 `0`보다 크면 `+0`을 반환한다.
- `pown(±0, n)`은 `n`이 홀수이고 `0`보다 크면 `±0`을 반환한다.
- `pown(±∞, n)`은 `n != 0`일 때 `pown(±0, -n)`과 동등하다. 다만 "divide-by-zero" 부동소수점 예외는 발생시키지 않는다.

##### F.10.4.7 The powr functions

1

- `powr(x, ±0)`은 유한한 `x > 0`에 대해 `1`을 반환한다.
- `powr(±0, y)`는 유한한 `y < 0`에 대해 `+∞`를 반환하고 "divide-by-zero" 부동소수점 예외를 발생시킨다.
- `powr(±0, -∞)`는 `+∞`를 반환한다.
- `powr(±0, y)`는 `y > 0`이면 `+0`을 반환한다.
- `powr(+1, y)`는 유한한 `y`에 대해 `1`을 반환한다.
- `powr(+1, ±∞)`는 NaN을 반환하고 "invalid" 부동소수점 예외를 발생시킨다.
- `x < 0`일 때 `powr(x, y)`는 NaN을 반환하고 "invalid" 부동소수점 예외를 발생시킨다.
- `powr(±0, ±0)`는 NaN을 반환하고 "invalid" 부동소수점 예외를 발생시킨다.
- `powr(+∞, ±0)`는 NaN을 반환하고 "invalid" 부동소수점 예외를 발생시킨다.

##### F.10.4.8 The rootn functions

1

- `rootn(±0, n)`은 `n`이 홀수이고 `0`보다 작으면 `±∞`를 반환하고 "divide-by-zero" 부동소수점 예외를 발생시킨다.
- `rootn(±0, n)`은 `n`이 짝수이고 `0`보다 작으면 `+∞`를 반환하고 "divide-by-zero" 부동소수점 예외를 발생시킨다.
- `rootn(±0, n)`은 `n`이 짝수이고 `0`보다 크면 `+0`을 반환한다.
- `rootn(±0, n)`은 `n`이 홀수이고 `0`보다 크면 `±0`을 반환한다.
- `rootn(+∞, n)`은 `n > 0`이면 `+∞`를 반환한다.
- `rootn(-∞, n)`은 `n`이 홀수이고 `0`보다 크면 `-∞`를 반환한다.
- `rootn(-∞, n)`은 `n`이 짝수이고 `0`보다 크면 NaN을 반환하고 "invalid" 부동소수점 예외를 발생시킨다.
- `rootn(+∞, n)`은 `n < 0`이면 `+0`을 반환한다.
- `rootn(-∞, n)`은 `n`이 홀수이고 `0`보다 작으면 `-0`을 반환한다.
- `rootn(-∞, n)`은 `n`이 짝수이고 `0`보다 작으면 NaN을 반환하고 "invalid" 부동소수점 예외를 발생시킨다.
- `rootn(x, 0)`은 NaN을 포함한 모든 `x`에 대해 NaN을 반환하고 "invalid" 부동소수점 예외를 발생시킨다.
- `x < 0`이고 `n`이 짝수일 때 `rootn(x, n)`은 NaN을 반환하고 "invalid" 부동소수점 예외를 발생시킨다.

##### F.10.4.9 The rsqrt functions

1

- `rsqrt(±0)`은 `±∞`를 반환하고 "divide-by-zero" 부동소수점 예외를 발생시킨다.
- `x < 0`일 때 `rsqrt(x)`는 NaN을 반환하고 "invalid" 부동소수점 예외를 발생시킨다.
- `rsqrt(+∞)`는 `+0`을 반환한다.

##### F.10.4.10 The sqrt functions

1

- `sqrt(±0)`은 `±0`을 반환한다.
- `sqrt(+∞)`는 `+∞`를 반환한다.
- `x < 0`일 때 `sqrt(x)`는 NaN을 반환하고 "invalid" 부동소수점 예외를 발생시킨다.

2 반환값은 현재 반올림 방향 모드에 의존한다.

#### F.10.5 Error and gamma functions

##### F.10.5.1 The erf functions

1

- `erf(±0)`은 `±0`을 반환한다.
- `erf(±∞)`는 `±1`을 반환한다.

##### F.10.5.2 The erfc functions

1

- `erfc(-∞)`는 `2`를 반환한다.
- `erfc(+∞)`는 `+0`을 반환한다.

##### F.10.5.3 The lgamma functions

1

- `lgamma(1)`은 `+0`을 반환한다.
- `lgamma(2)`는 `+0`을 반환한다.
- `x`가 음의 정수이거나 `0`이면 `lgamma(x)`는 `+∞`를 반환하고 "divide-by-zero" 부동소수점 예외를 발생시킨다.
- `lgamma(-∞)`는 `+∞`를 반환한다.
- `lgamma(+∞)`는 `+∞`를 반환한다.

##### F.10.5.4 The tgamma functions

1

- `tgamma(±0)`은 `±∞`를 반환하고 "divide-by-zero" 부동소수점 예외를 발생시킨다.
- `x`가 음의 정수이면 `tgamma(x)`는 NaN을 반환하고 "invalid" 부동소수점 예외를 발생시킨다.
- `tgamma(-∞)`는 NaN을 반환하고 "invalid" 부동소수점 예외를 발생시킨다.
- `tgamma(+∞)`는 `+∞`를 반환한다.

#### F.10.6 Nearest integer functions

##### F.10.6.1 The ceil functions

1

- `ceil(±0)`은 `±0`을 반환한다.
- `ceil(±∞)`는 `±∞`를 반환한다.

2 반환값은 정확하며 현재 반올림 방향 모드와 무관하다.

3 `ceil`의 `double` 버전은 다음과 같이 구현된 것처럼 동작한다.

```c
#include <math.h>
#include <fenv.h>
#pragma STDC FENV_ACCESS ON
double ceil(double x)
{
    double result;
    int save_round = fegetround();
    fesetround(FE_UPWARD);
    result = nearbyint(x);
    fesetround(save_round);
    return result;
}
```

##### F.10.6.2 The floor functions

1

- `floor(±0)`은 `±0`을 반환한다.
- `floor(±∞)`는 `±∞`를 반환한다.

2 반환값은 정확하며 현재 반올림 방향 모드와 무관하다.

3 `ceil`의 예시 구현(F.10.6.1)을 보라.

##### F.10.6.3 The nearbyint functions

1 `nearbyint` 함수들은 현재 반올림 방향에 따라 IEC 60559 반올림을 사용한다. 결과 값이 인수와 다르더라도 "inexact" 부동소수점 예외를 발생시키지 않는다.

- `nearbyint(±0)`은 `±0`을 반환한다(모든 반올림 방향에서).
- `nearbyint(±∞)`는 `±∞`를 반환한다(모든 반올림 방향에서).

##### F.10.6.4 The rint functions

1 `rint` 함수들은 결과 값이 인수와 다를 때 "inexact" 부동소수점 예외를 발생시킨다는 점만 제외하면 `nearbyint` 함수들과 같다.

##### F.10.6.5 The lrint and llrint functions

1 `lrint`와 `llrint` 함수들은 IEC 60559가 규정한 부동소수점-정수 변환을 제공한다. 이 함수들은 현재 반올림 방향에 따라 반올림한다. 반올림된 값이 반환형의 범위를 벗어나면 수치 결과는 unspecified이고 "invalid" 부동소수점 예외가 발생한다. 다른 부동소수점 예외를 발생시키지 않고 결과가 인수와 다르면, "inexact" 부동소수점 예외를 발생시킨다.

##### F.10.6.6 The round functions

1

- `round(±0)`은 `±0`을 반환한다.
- `round(±∞)`는 `±∞`를 반환한다.

2 반환값은 현재 반올림 방향 모드와 무관하다.

3 `round`의 `double` 버전은 다음과 같이 구현된 것처럼 동작한다.455)

```c
#include <math.h>
#include <fenv.h>
#pragma STDC FENV_ACCESS ON
double round(double x)
{
    double result;
    fenv_t save_env;

    feholdexcept(&save_env);
    result = rint(x);
    if (fetestexcept(FE_INEXACT)) {
        fesetround(FE_TOWARDZERO);
        result = rint(copysign(0.5 + fabs(x), x));
        feclearexcept(FE_INEXACT);
    }
    feupdateenv(&save_env);
    return result;
}
```

##### F.10.6.7 The lround and llround functions

1 기본 반올림 방향에서 `lround`와 `llround` 함수들은, 절반 경우를 0에서 멀어지는 쪽으로 반올림한다는 점과 반환형 범위 안으로 반올림되는 비정수 인수에 대해 "inexact" 부동소수점 예외를 꼭 발생시킬 필요는 없다는 점만 제외하면 `lrint`와 `llrint` 함수들과 같다.

##### F.10.6.8 The roundeven functions

1

- `roundeven(±0)`은 `±0`을 반환한다.
- `roundeven(±∞)`는 `±∞`를 반환한다.

2 반환값은 정확하며 현재 반올림 방향 모드와 무관하다.

3 `ceil`의 예시 구현(F.10.6.1)을 보라.

##### F.10.6.9 The trunc functions

1 `trunc` 함수들은 현재 반올림 방향과 무관하게 0 방향으로의 IEC 60559 반올림을 사용한다.

- `trunc(±0)`은 `±0`을 반환한다.
- `trunc(±∞)`는 `±∞`를 반환한다.

2 반환값은 정확하며 현재 반올림 방향 모드와 무관하다.

##### F.10.6.10 The fromfp and ufromfp functions

1 `fromfp`와 `ufromfp` 함수들은, 인수 `width`가 0이거나 부동소수점 인수 `x`가 무한대 또는 NaN이거나, `x`를 반올림한 정수 값이 인수 `width`가 정하는 범위를 벗어나면(7.12.9.10 참조) "invalid" 부동소수점 예외를 발생시키고 NaN을 반환한다.

2 이 함수들은 "inexact" 부동소수점 예외를 발생시키지 않는다.

##### F.10.6.11 The fromfpx and ufromfpx functions

1 `fromfpx`와 `ufromfpx` 함수들은, 인수 `width`가 0이거나 부동소수점 인수 `x`가 무한대 또는 NaN이거나, `x`를 반올림한 정수 값이 인수 `width`가 정하는 범위를 벗어나면(7.12.9.11 참조) "invalid" 부동소수점 예외를 발생시키고 NaN을 반환한다.

2 유효한 결과가 부동소수점 인수 `x`와 값이 다르면, 이 함수들은 "inexact" 부동소수점 예외를 발생시킨다.

#### F.10.7 Remainder functions

##### F.10.7.1 The fmod functions

1

- `fmod(±0, y)`는 `y`가 0이 아니면 `±0`을 반환한다.
- `x`가 무한대이거나 `y`가 0이고(둘 다 NaN은 아닌 경우) `fmod(x, y)`는 NaN을 반환하고 "invalid" 부동소수점 예외를 발생시킨다.
- `fmod(x, ±∞)`는 `x`가 유한하면 `x`를 반환한다.

2 subnormal 결과를 지원한다면, 반환값은 정확하며 현재 반올림 방향 모드와 무관하다.

3 `fmod`의 `double` 버전은 다음과 같이 구현된 것처럼 동작한다.

```c
#include <math.h>
#include <fenv.h>
#pragma STDC FENV_ACCESS ON
double fmod(double x, double y)
{
    double result;
    result = remainder(fabs(x), (y = fabs(y)));
    if (signbit(result)) result += y;
    return copysign(result, x);
}
```

##### F.10.7.2 The remainder functions

1

- `remainder(±0, y)`는 `y`가 0이 아니면 `±0`을 반환한다.
- `x`가 무한대이거나 `y`가 0이고(둘 다 NaN은 아닌 경우) `remainder(x, y)`는 NaN을 반환하고 "invalid" 부동소수점 예외를 발생시킨다.
- `remainder(x, ±∞)`는 `x`가 유한하면 `x`를 반환한다.

2 subnormal 결과를 지원한다면, 반환값은 정확하며 현재 반올림 방향 모드와 무관하다.

##### F.10.7.3 The remquo functions

1 `remquo` 함수들은 `remainder` 함수의 규정을 따른다.

2 NaN이 반환되면 `quo`가 가리키는 객체에 저장되는 값은 unspecified이다.

3 subnormal 결과를 지원한다면, 반환값은 정확하며 현재 반올림 방향 모드와 무관하다.

#### F.10.8 Manipulation functions

##### F.10.8.1 The copysign functions

1 `copysign`은 IEC 60559 부록에 규정되어 있다.

2 `copysign(x, y)`는 `x` 또는 `y`가 signaling NaN이어도 부동소수점 예외를 발생시키지 않는다. 반환값은 현재 반올림 방향 모드와 무관하다.

##### F.10.8.2 The nan functions

1 모든 IEC 60559 구현은 모든 부동 형식에서 quiet NaN을 지원한다.

2 반환값은 정확하며 현재 반올림 방향 모드와 무관하다.

##### F.10.8.3 The nextafter functions

1

- `nextafter(x, y)`는 `x`가 유한하고 함수 값이 무한대이면 "overflow"와 "inexact" 부동소수점 예외를 발생시킨다.
- `nextafter(x, y)`는 함수 값이 subnormal 또는 0이고 `x != y`이면 "underflow"와 "inexact" 부동소수점 예외를 발생시킨다.

2 underflow나 overflow가 일어날 수 있더라도 반환값은 현재 반올림 방향 모드와 무관하다.

##### F.10.8.4 The nexttoward functions

1 `nextafter`에 대한 요구사항 외에 추가 요구사항은 없다.

2 underflow나 overflow가 일어날 수 있더라도 반환값은 현재 반올림 방향 모드와 무관하다.

##### F.10.8.5 The nextup functions

1

- `nextup(+∞)`는 `+∞`를 반환한다.
- `nextup(-∞)`는 해당 함수 형에서 가장 크기가 큰 음의 유한 수를 반환한다.

2 `x`가 signaling NaN이 아니면 `nextup(x)`는 부동소수점 예외를 발생시키지 않는다. 반환값은 현재 반올림 방향 모드와 무관하다.

##### F.10.8.6 The nextdown functions

1

- `nextdown(-∞)`는 `-∞`를 반환한다.
- `nextdown(+∞)`는 해당 함수 형에서 가장 크기가 큰 양의 유한 수를 반환한다.

2 `x`가 signaling NaN이 아니면 `nextdown(x)`는 부동소수점 예외를 발생시키지 않는다. 반환값은 현재 반올림 방향 모드와 무관하다.

##### F.10.8.7 The canonicalize functions

1 `canonicalize` 함수들은 인수 `x`가 가리키는 객체 안 표현의 canonical 버전을 생성한다.456) 입력 `*x`가 signaling NaN이면 "invalid" 부동소수점 예외가 발생하고, (canonical한) quiet NaN이 생성된다(이는 그 signaling NaN을 quiet하게 만든 뒤의 canonical 버전이어야 한다). quiet NaN, 무한대, 유한 입력에 대해서는 이 함수들은 부동소수점 예외를 발생시키지 않는다.

#### F.10.9 Maximum, minimum, and positive difference functions

##### F.10.9.1 The fdim functions

1 추가 요구사항은 없다.

##### F.10.9.2 The fmax functions

1 인수 중 하나만 NaN이면 `fmax` 함수들은 다른 인수를 반환한다(둘 다 NaN이면 NaN을 반환한다).

2 반환값은 정확하며 현재 반올림 방향 모드와 무관하다.

3 `fmax` 함수의 본체는 다음과 같을 수 있다.457)

```c
{
    double r = (isgreaterequal(x, y) || isnan(y)) ? x : y;
    (void) canonicalize(&r, &r);
    return r;
}
```

##### F.10.9.3 The fmin functions

1 `fmin` 함수들은 `fmax` 함수들과 유사하다(F.10.9.2 참조).

2 반환값은 정확하며 현재 반올림 방향 모드와 무관하다.

##### F.10.9.4 The fmaximum, fminimum, fmaximum_mag, and fminimum_mag functions

1 이 함수들은 NaN을 `<math.h>`의 다른 함수들과 같은 방식으로 취급한다(F.10 참조). NaN을 취급하는 방식만이 대응하는 `fmaximum_num`, `fminimum_num`, `fmaximum_mag_num`, `fminimum_mag_num` 함수들과 다르다.

##### F.10.9.5 The fmaximum_num, fminimum_num, fmaximum_mag_num, and fminimum_mag_num functions

1 이 함수들은 한 인수가 수이고 다른 인수가 quiet NaN 또는 signaling NaN이면 그 수를 반환한다. 두 인수가 모두 NaN이면 quiet NaN을 반환한다. 인수 중 하나가 signaling NaN이면 "invalid" 부동소수점 예외가 발생한다(다른 인수가 수일 때 함수가 그 수를 반환하더라도 마찬가지다).

#### F.10.10 Fused multiply-add

##### F.10.10.1 The fma functions

1

- `fma(x, y, z)`는 `x * y + z`를 계산하여 한 번 올바르게 반올림한다.
- `x`와 `y` 중 하나가 무한대이고 다른 하나가 0이며 `z`가 NaN이면, `fma(x, y, z)`는 NaN을 반환하고 선택적으로 "invalid" 부동소수점 예외를 발생시킨다.
- `x`와 `y` 중 하나가 무한대이고 다른 하나가 0이며 `z`가 NaN이 아니면, `fma(x, y, z)`는 NaN을 반환하고 "invalid" 부동소수점 예외를 발생시킨다.
- `x * y`가 정확한 무한대이고 `z`도 부호가 반대인 무한대이면, `fma(x, y, z)`는 NaN을 반환하고 "invalid" 부동소수점 예외를 발생시킨다.

#### F.10.11 Functions that round result to narrower type

1 결과를 더 좁은 형으로 반올림하는 함수들(7.12.14)은 IEC 60559에서 완전히 규정된다. 반환값은 현재 반올림 방향 모드에 의존한다.

2 이 함수들은 0과 무한대 인수를 대응하는 연산 또는 함수(`+`, `-`, `*`, `/`, `fma`, `sqrt`)와 같은 방식으로 취급한다.

#### F.10.12 Total order functions

1 이 세부절은 IEC 60559가 요구하는 total order 함수들을 규정한다.

2 주 1 이 함수들은 `__STDC_IEC_60559_BFP__`가 정의되지 않으면 지원되지 않을 수 있는 IEC 60559 형식의 세부사항에 의존하므로 Annex F에서만 규정된다.

##### F.10.12.1 The totalorder functions

Synopsis

```c
#define __STDC_WANT_IEC_60559_EXT__
#include <math.h>
#ifdef __STDC_IEC_60559_BFP__
int totalorder(const double *x, const double *y);
int totalorderf(const float *x, const float *y);
int totalorderl(const long double *x, const long double *y);
#endif
#ifdef __STDC_IEC_60559_DFP__
int totalorderd32(const _Decimal32 *x, const _Decimal32 *y);
int totalorderd64(const _Decimal64 *x, const _Decimal64 *y);
int totalorderd128(const _Decimal128 *x, const _Decimal128 *y);
#endif
```

Description

2 `totalorder` 함수들은 IEC 60559가 정의한 total order 관계가 `*x`, `*y`의 순서쌍에 대해 참인지 판정한다. 이 함수들은 IEC 60559에서 완전히 규정된다. 이 함수들은 현재 반올림 방향 모드와 무관하며, `*x` 또는 `*y`가 signaling NaN이어도 부동소수점 예외를 발생시키지 않는다.

Returns

3 `totalorder` 함수들은 total order 관계가 `*x`, `*y`의 순서쌍에 대해 참인 경우에만 0이 아닌 값을 반환한다.

##### F.10.12.2 The totalordermag functions

Synopsis

```c
#define __STDC_WANT_IEC_60559_EXT__
#include <math.h>
#ifdef __STDC_IEC_60559_BFP__
int totalordermag(const double *x, const double *y);
int totalordermagf(const float *x, const float *y);
int totalordermagl(const long double *x, const long double *y);
#endif
#ifdef __STDC_IEC_60559_DFP__
int totalordermagd32(const _Decimal32 *x, const _Decimal32 *y);
int totalordermagd64(const _Decimal64 *x, const _Decimal64 *y);
int totalordermagd128(const _Decimal128 *x, const _Decimal128 *y);
#endif
```

Description

2 `totalordermag` 함수들은 IEC 60559가 정의한 total order 관계가 `*x`, `*y` 크기의 순서쌍에 대해 참인지 판정한다. 이 함수들은 IEC 60559에서 완전히 규정된다. 이 함수들은 현재 반올림 방향 모드와 무관하며, `*x` 또는 `*y`가 signaling NaN이어도 부동소수점 예외를 발생시키지 않는다.

Returns

3 `totalordermag` 함수들은 total order 관계가 `*x`, `*y` 크기의 순서쌍에 대해 참인 경우에만 0이 아닌 값을 반환한다.

#### F.10.13 Payload functions

1 IEC 60559는 payload를 quiet NaN 또는 signaling NaN에 담긴 정보로 정의한다. payload는 NaN이 어디서 또는 어떻게 생성되었는지와 같은 implementation-defined 진단 정보를 위한 것이다. 구현은 payload를 이 세부절의 함수들과 함께 사용할 수 있는 음이 아닌 정수로 해석하며, 이 함수들은 payload를 읽고 설정한다. 구현은 사용자가 설정할 수 있는 payload를 제한할 수 있다.

2 주 1 이 함수들은 `__STDC_IEC_60559_BFP__`가 정의되지 않으면 지원되지 않을 수 있는 IEC 60559 형식의 세부사항에 의존하므로 Annex F에서만 규정된다.

##### F.10.13.1 The getpayload functions

Synopsis

```c
#define __STDC_WANT_IEC_60559_EXT__
#include <math.h>
#ifdef __STDC_IEC_60559_BFP__
double getpayload(const double *x);
float getpayloadf(const float *x);
long double getpayloadl(const long double *x);
#endif
#ifdef __STDC_IEC_60559_DFP__
_Decimal32 getpayloadd32(const _Decimal32 *x);
_Decimal64 getpayloadd64(const _Decimal64 *x);
_Decimal128 getpayloadd128(const _Decimal128 *x);
#endif
```

Description

2 `getpayload` 함수들은 quiet 또는 signaling NaN 입력의 payload를 추출하여 양의 부호를 가진 부동소수점 정수로 반환한다. `*x`가 NaN이 아니면 반환 결과는 `-1`이다. 이 함수들은 `*x`가 signaling NaN이어도 부동소수점 예외를 발생시키지 않는다.

Returns

3 `getpayload` 함수들은 NaN 입력의 payload를 양의 부호를 가진 부동소수점 정수로 반환한다.

##### F.10.13.2 The setpayload functions

Synopsis

```c
#define __STDC_WANT_IEC_60559_EXT__
#include <math.h>
#ifdef __STDC_IEC_60559_BFP__
int setpayload(double *res, double pl);
int setpayloadf(float *res, float pl);
int setpayloadl(long double *res, long double pl);
#endif
#ifdef __STDC_IEC_60559_DFP__
int setpayloadd32(_Decimal32 *res, _Decimal32 pl);
int setpayloadd64(_Decimal64 *res, _Decimal64 pl);
int setpayloadd128(_Decimal128 *res, _Decimal128 pl);
#endif
```

Description

2 `setpayload` 함수들은 `pl`이 지정하는 payload와 부호 비트 0을 가진 quiet NaN을 만들어 `*res`가 가리키는 객체에 저장한다. `pl`이 허용 가능한 payload를 나타내는 부동소수점 정수가 아니면 `*res`는 `+0`으로 설정된다.

Returns

3 `setpayload` 함수들이 지정된 NaN을 저장했으면 0을 반환하고, 그렇지 않으면 0이 아닌 값을 반환한다(그리고 `*res`는 `+0`으로 설정된다).

##### F.10.13.3 The setpayloadsig functions

Synopsis

```c
#define __STDC_WANT_IEC_60559_EXT__
#include <math.h>
#ifdef __STDC_IEC_60559_BFP__
int setpayloadsig(double *res, double pl);
int setpayloadsigf(float *res, float pl);
int setpayloadsigl(long double *res, long double pl);
#endif
#ifdef __STDC_IEC_60559_DFP__
int setpayloadsigd32(_Decimal32 *res, _Decimal32 pl);
int setpayloadsigd64(_Decimal64 *res, _Decimal64 pl);
int setpayloadsigd128(_Decimal128 *res, _Decimal128 pl);
#endif
```

Description

2 `setpayloadsig` 함수들은 `pl`이 지정하는 payload와 부호 비트 0을 가진 signaling NaN을 만들어 `*res`가 가리키는 객체에 저장한다. `pl`이 허용 가능한 payload를 나타내는 부동소수점 정수가 아니면 `*res`는 `+0`으로 설정된다.

Returns

3 `setpayloadsig` 함수들이 지정된 NaN을 저장했으면 0을 반환하고, 그렇지 않으면 0이 아닌 값을 반환한다(그리고 `*res`는 `+0`으로 설정된다).

#### F.10.14 Comparison macros

1 관계 연산자와 그에 대응하는 비교 매크로들(7.12.17)은, 인수 값이 더 넓은 형식으로 표현되어 있더라도 동등한 결과 값을 낸다. 따라서 관계 연산자의 wide evaluation method가 피연산자를 의미론적 형으로 변환하지 않는 한, 의미론적 형보다 넓은 형식으로 표현된 비교 매크로 인수는 의미론적 형으로 변환되지 않는다. `FLT_EVAL_METHOD`와 `DEC_EVAL_METHOD`가 `1` 또는 `2`인 것으로 특징지어지는 표준 wide evaluation method들(5.2.4.2.2, 5.2.4.2.3)은 관계 연산자의 피연산자를 의미론적 형으로 변환하지 않는다.

##### F.10.14.1 The iseqsig macro

1 동등 연산자 `==`와 `iseqsig` 매크로는 동등한 결과를 생성한다. 다만 `iseqsig` 매크로는 인수 중 하나가 NaN이면 "invalid" 부동소수점 예외를 발생시킨다.

455) 이 코드는 `FE_SNANS_ALWAYS_SIGNAL`을 정의하는 구현에 요구되는 방식으로 signaling NaN을 처리하지 않는다.

456) 마치 `*x * 1e0`을 계산한 것처럼. 또한 이 구현은 `FE_SNANS_ALWAYS_SIGNAL`을 정의하는 구현에 요구되는 방식으로 signaling NaN을 처리하지 않는다는 점에 유의하라.

457) 이상적으로는 `fmax`가 0의 부호에 민감해야 하며, 예를 들어 `fmax(-0.0, +0.0)`는 `+0`을 반환해야 한다. 그러나 소프트웨어 구현에서는 비실용적일 수 있다.
