# ISO/IEC 9899:2023 (N3054) 번역

원본: `C23/splits/out_offset19/45_P19_annex_F_H_part03.pdf`  
범위: Annex G ~ Annex H.3

## Annex G

(normative)

## IEC 60559 호환 복소수 산술

### G.1 Introduction

1 이 부속서는 IEC 60559 실수 부동소수점 산술과의 호환성을 위해 복소수 산술을 규정하도록 Annex F를 보완한다. `__STDC_IEC_60559_COMPLEX__` 또는 `__STDC_IEC_559_COMPLEX__`를 정의하는 구현은 이 부속서의 규정에 적합해야 한다.458)

### G.2 Types

1 imaginary 형을 지정하는 데 사용되는 새로운 키워드 `_Imaginary`가 있다. 이것은 `_Complex`와 같은 방식으로 declaration specifier 안에서 type specifier로 사용된다(따라서 `_Imaginary float`는 유효한 형 이름이다).

2 `float _Imaginary`, `double _Imaginary`, `long double _Imaginary`로 지정되는 세 가지 imaginary 형이 있다. imaginary 형은 (실수 부동 형 및 complex 형과 함께) 부동 형이다.

3 imaginary 형에 대응하는 실수형은 형 이름에서 `_Imaginary` 키워드를 제거하여 얻는다.

4 각 imaginary 형은 대응하는 실수형과 같은 표현 및 정렬 요구사항을 갖는다. imaginary 형 객체의 값은 실수 표현값에 imaginary unit를 곱한 값이다.

5 imaginary type domain은 imaginary 형들로 이루어진다.

### G.3 Conventions

1 적어도 한 부분이 무한대인 complex 값 또는 imaginary 값은 (다른 부분이 quiet NaN이라도) 무한대로 간주한다. complex 값 또는 imaginary 값은 각 부분이 모두 유한 수(무한대도 NaN도 아님)일 때 유한 수이다. 각 부분이 모두 0이면 0이다.

### G.4 Conversions

#### G.4.1 Imaginary types

1 imaginary 형들 사이의 변환은 실수 부동 형들 사이의 변환과 유사한 규칙을 따른다.

#### G.4.2 Real and imaginary

1 imaginary 형 값이 `bool`459)을 제외한 실수형으로 변환되면 결과는 양의 0이다.

2 실수형 값이 imaginary 형으로 변환되면 결과는 양의 imaginary zero이다.

#### G.4.3 Imaginary and complex

1 imaginary 형 값이 complex 형으로 변환되면, complex 결과값의 실수부는 양의 0이고 허수부는 대응하는 실수형에 대한 변환 규칙에 따라 정해진다.

2 complex 형 값이 imaginary 형으로 변환되면, complex 값의 실수부는 버려지고 허수부의 값은 대응하는 실수형에 대한 변환 규칙에 따라 변환된다.

### G.5 Binary operators

1 다음 세부절은 imaginary 피연산자를 가진 연산의 결과 형을 규정하기 위해 6.5를 보완한다.

2 대부분의 피연산자 형에 대해, imaginary 또는 complex 피연산자를 갖는 이항 연산자의 결과값은 실수 산술을 참조하는 통상적인 수학 공식으로 완전히 결정된다. 일부 피연산자 형에서는 무한대의 처리 및 과도한 overflow 또는 underflow 때문에 그 통상적인 수학 공식이 문제가 된다. 이런 경우 결과는 특정 성질(G.5.1에서 규정)을 만족하지만 완전히 결정되지는 않는다.

#### G.5.1 Multiplicative operators

Semantics

1 한 피연산자가 실수형이고 다른 피연산자가 imaginary 형이면 결과는 imaginary 형이다. 두 피연산자가 모두 imaginary 형이면 결과는 실수형이다. (어느 한 피연산자라도 complex 형이면 결과는 complex 형이다.)

2 피연산자가 둘 다 complex가 아니면 `*` 연산자의 결과와 부동소수점 예외 동작은 다음 통상적인 수학 공식으로 정의된다.

```text
*        u            iv              u + iv
x        xu           i(xv)           (xu) + i(xv)
iy       i(yu)        -(yv)           (-(yv)) + i(yu)
x + iy   (xu) + i(yu) (-(yv)) + i(xv) (xu - yv) + i(yu + xv)
```

3 두 번째 피연산자가 complex가 아니면 `/` 연산자의 결과와 부동소수점 예외 동작은 다음 통상적인 수학 공식으로 정의된다.

```text
/        u            iv
x        x/u          i((-x)/v)
iy       i(y/u)       y/v
x + iy   (x/u)+i(y/u) (y/v)+i((-x)/v)
```

4 `*`와 `/` 연산자는 모든 실수, imaginary, complex 피연산자에 대해 다음 무한대 성질을 만족한다.460)

- 한 피연산자가 무한대이고 다른 피연산자가 0이 아닌 유한 수 또는 무한대이면, `*` 연산자 결과는 무한대이다.
- 첫 번째 피연산자가 무한대이고 두 번째 피연산자가 유한 수이면, `/` 연산자 결과는 무한대이다.
- 첫 번째 피연산자가 유한 수이고 두 번째 피연산자가 무한대이면, `/` 연산자 결과는 0이다.
- 첫 번째 피연산자가 0이 아닌 유한 수 또는 무한대이고 두 번째 피연산자가 0이면, `/` 연산자 결과는 무한대이다.

5 `*` 연산자의 두 피연산자가 모두 complex이거나 `/` 연산자의 두 번째 피연산자가 complex이면, 결과 각 부분 계산에 적절한 경우 연산자는 부동소수점 예외를 발생시키며, spurious 부동소수점 예외를 발생시킬 수도 있다.

6 예 1 `double _Complex` 피연산자의 곱셈은 다음과 같이 구현할 수 있다. imaginary unit `I`는 imaginary 형이라는 점에 유의하라(G.6 참조).

```c
#include <math.h>
#include <complex.h>
/* Multiply z * w ...*/
double complex _Cmultd(double complex z, double complex w)
{
#pragma STDC FP_CONTRACT OFF
double a, b, c, d, ac, bd, ad, bc, x, y;
a = creal(z); b = cimag(z);
c = creal(w); d = cimag(w);
ac = a * c; bd = b * d;
ad = a * d; bc = b * c;
x = ac - bd; y = ad + bc;
if (isnan(x) && isnan(y)) {
/* Recover infinities that computed as NaN+iNaN ... */
int recalc = 0;
if (isinf(a) || isinf(b)) { // z is infinite
/* "Box" the infinity and change NaNs in the other factor to 0 */
a = copysign(isinf(a) ? 1.0 : 0.0, a);
b = copysign(isinf(b) ? 1.0 : 0.0, b);
if (isnan(c)) c = copysign(0.0, c);
if (isnan(d)) d = copysign(0.0, d);
recalc = 1;
}
if (isinf(c) || isinf(d)) { // w is infinite
/* "Box" the infinity and change NaNs in the other factor to 0 */
c = copysign(isinf(c) ? 1.0 : 0.0, c);
d = copysign(isinf(d) ? 1.0 : 0.0, d);
if (isnan(a)) a = copysign(0.0, a);
if (isnan(b)) b = copysign(0.0, b);
recalc = 1;
}
if (!recalc && (isinf(ac) || isinf(bd) ||
isinf(ad) || isinf(bc))) {
/* Recover infinities from overflow by changing NaNs to 0 ... */
if (isnan(a)) a = copysign(0.0, a);
if (isnan(b)) b = copysign(0.0, b);
if (isnan(c)) c = copysign(0.0, c);
if (isnan(d)) d = copysign(0.0, d);
recalc = 1;
}
if (recalc) {
x = INFINITY * (a * c - b * d);
y = INFINITY * (a * d + b * c);
}
}
return x + I * y;
}
```

7 이 구현은 일반적인(유한) 경우에 `isnan` 검사 한 번만 추가하는 비용으로 요구되는 무한대 처리를 달성한다. 다만 과도한 overflow와 underflow가 일어날 수 있다는 점에서 이상적이지는 않다.

8 예 2 두 `double _Complex` 피연산자의 나눗셈은 다음과 같이 구현할 수 있다.

```c
#include <math.h>
#include <complex.h>
/* Divide z / w ... */
double complex _Cdivd(double complex z, double complex w)
{
#pragma STDC FP_CONTRACT OFF
double a, b, c, d, logbw, denom, x, y;
int ilogbw = 0;
a = creal(z); b = cimag(z);
c = creal(w); d = cimag(w);
logbw = logb(fmaximum_num(fabs(c), fabs(d)));
if (isfinite(logbw)) {
ilogbw = (int)logbw;
c = scalbn(c, -ilogbw); d = scalbn(d, -ilogbw);
}
denom = c * c + d * d;
x = scalbn((a * c + b * d) / denom, -ilogbw);
y = scalbn((b * c - a * d) / denom, -ilogbw);
/* Recover infinities and zeros that computed as NaN+iNaN; */
/* the only cases are nonzero/zero, infinite/finite, and finite/infinite, ... */
if (isnan(x) && isnan(y)) {
if ((denom == 0.0) &&
(!isnan(a) || !isnan(b))) {
x = copysign(INFINITY, c) * a;
y = copysign(INFINITY, c) * b;
}
else if ((isinf(a) || isinf(b)) &&
isfinite(c) && isfinite(d)) {
a = copysign(isinf(a) ? 1.0 : 0.0, a);
b = copysign(isinf(b) ? 1.0 : 0.0, b);
x = INFINITY * (a * c + b * d);
y = INFINITY * (b * c - a * d);
}
else if ((logbw == INFINITY) &&
isfinite(a) && isfinite(b)) {
c = copysign(isinf(c) ? 1.0 : 0.0, c);
d = copysign(isinf(d) ? 1.0 : 0.0, d);
x = 0.0 * (a * c + b * d);
y = 0.0 * (b * c - a * d);
}
}
return x + I * y;
}
```

9 분모를 스케일링하면 곱셈보다 더 심각한 주요 overflow/underflow 문제를 완화할 수 있다. 위의 곱셈 예와 같은 취지에서, 이 코드는 분자 계산에서 발생하는 overflow와 underflow까지는 방어하지 않는다. 나눗셈 대신 `scalbn` 함수를 사용해 스케일링하는 편이 반올림 특성이 더 좋다.

#### G.5.2 Additive operators

Semantics

1 두 피연산자가 모두 imaginary 형이면 결과는 imaginary 형이다. (한 피연산자가 실수형이고 다른 피연산자가 imaginary 형이거나, 어느 한 피연산자라도 complex 형이면 결과는 complex 형이다.)

2 모든 경우에 `+` 또는 `-` 연산자의 결과와 부동소수점 예외 동작은 다음 통상적인 수학 공식으로 정의된다.

```text
+ or -   u                  iv                 u + iv
x        x ± u              x ± iv             (x ± u) ± iv
iy       (±u) + iy          i(y ± v)           (±u) + i(y ± v)
x + iy   (x ± u) + iy       x + i(y ± v)       (x ± u) + i(y ± v)
```

### G.6 Complex arithmetic `<complex.h>`

1 매크로

```text
imaginary
_Imaginary_I
```

는 각각 `_Imaginary`, 그리고 imaginary unit의 값을 갖는 `float _Imaginary` 형 상수 식으로 정의된다. 매크로

```text
I
```

는 `_Imaginary_I`로 정의된다(7.3에 적힌 `_Complex_I`가 아님). 7.1.3의 규정에도 불구하고, 프로그램은 `imaginary` 매크로를 `undef`한 뒤 다시 정의할 수 있다.

2 이 세부절은 IEC 60559 구현에 특히 적합한 `<complex.h>` 함수들에 대한 규정을 담고 있다. 함수군에 대해서는 대표 함수 하나만 제시되더라도 그 규정은 모든 함수에 적용된다. 달리 규정하지 않는 한, 인수와 결과 모두에 기호 `±`가 나타나는 경우 결과는 인수와 같은 부호를 갖는다.

3 이 함수들은 0의 부호를 고려하여 branch cut의 양쪽으로 연속이다. 예를 들어 `csqrt(-0 ± i0) = ±i0`이다.

4 complex 값과 imaginary 값은 실수값들로 구성되므로, 각 함수는 실수값으로부터 실수값을 계산하는 것으로 볼 수 있다. 특별히 언급한 경우를 제외하면, 이 함수들은 실수 함수에 대한 F.10의 규정과 일관된 방식으로 실수 무한대, NaN, signed zero, subnormal, 부동소수점 예외 플래그를 처리한다.461)

5 G.6의 뒤이은 세부절에서 "NaN"은 quiet NaN을 뜻한다. Annex G에서 signaling NaN의 동작은 implementation-defined이다.

6 `cimag`, `conj`, `cproj`, `creal` 함수들은 IEC 60559 구현을 포함한 모든 구현에 대해 7.3.9에서 완전히 규정된다. 이 함수들은 부동소수점 예외를 발생시키지 않는다.

7 `cabs`와 `carg` 함수는 각각 실제 함수로 다음 식에 의해 규정된다(그 특수 경우는 Annex F에 있다).

```text
cabs(x + iy) = hypot(x, y)
carg(x + iy) = atan2(y, x)
```

8 `casin`, `catan`, `ccos`, `csin`, `ctan` 함수들은 각각 다른 complex 함수들로 다음과 같이 암묵적으로 규정된다(그 특수 경우는 아래에서 규정한다).

```text
casin(z) = -i casinh(iz)
catan(z) = -i catanh(iz)
ccos(z)  = ccosh(iz)
csin(z)  = -i csinh(iz)
ctan(z)  = -i ctanh(iz)
```

9 다른 함수들에 대해서는 다음 세부절들이 "invalid" 및 "divide-by-zero" 부동소수점 예외의 처리를 포함하여 특수 경우의 동작을 규정한다. 함수군에 대해서는 대표 함수 하나만 제시되더라도 그 규정은 모든 함수에 적용된다. 함수 `f`가 `f(conj(z)) = conj(f(z))`를 만족하면 상반평면에 대한 규정이 하반평면에 대한 규정을 함의한다. 함수 `f`가 또한 짝함수 `f(-z) = f(z)` 또는 홀함수 `f(-z) = -f(z)`이면 제1사분면에 대한 규정이 나머지 세 사분면에 대한 규정을 함의한다.

10 다음 세부절들에서 `cis(y)`는 `cos(y) + i sin(y)`로 정의한다.

#### G.6.1 Trigonometric functions

##### G.6.1.1 The cacos functions

1

- `cacos(conj(z)) = conj(cacos(z))`
- `cacos(±0 + i0)`는 `pi/2 - i0`을 반환한다.
- `cacos(±0 + iNaN)`은 `pi/2 + iNaN`을 반환한다.
- 유한한 `x`에 대해 `cacos(x + i∞)`는 `pi/2 - i∞`를 반환한다.
- 0이 아닌 유한한 `x`에 대해 `cacos(x + iNaN)`은 `NaN + iNaN`을 반환하고 선택적으로 "invalid" 부동소수점 예외를 발생시킨다.
- 양의 부호를 가진 유한한 `y`에 대해 `cacos(-∞ + iy)`는 `pi - i∞`를 반환한다.
- 양의 부호를 가진 유한한 `y`에 대해 `cacos(+∞ + iy)`는 `+0 - i∞`를 반환한다.
- `cacos(-∞ + i∞)`는 `3pi/4 - i∞`를 반환한다.
- `cacos(+∞ + i∞)`는 `pi/4 - i∞`를 반환한다.
- `cacos(±∞ + iNaN)`은 `NaN ± i∞`를 반환한다(결과 허수부의 부호는 unspecified).
- 유한한 `y`에 대해 `cacos(NaN + iy)`는 `NaN + iNaN`을 반환하고 선택적으로 "invalid" 부동소수점 예외를 발생시킨다.
- `cacos(NaN + i∞)`는 `NaN - i∞`를 반환한다.
- `cacos(NaN + iNaN)`은 `NaN + iNaN`을 반환한다.

#### G.6.2 Hyperbolic functions

##### G.6.2.1 The cacosh functions

1

- `cacosh(conj(z)) = conj(cacosh(z))`
- `cacosh(±0 + i0)`은 `+0 + ipi/2`를 반환한다.
- 유한한 `x`에 대해 `cacosh(x + i∞)`는 `+∞ + ipi/2`를 반환한다.
- `cacosh(0 + iNaN)`은 `NaN ± ipi/2`를 반환한다(결과 허수부의 부호는 unspecified).
- 유한한 0이 아닌 `x`에 대해 `cacosh(x + iNaN)`은 `NaN + iNaN`을 반환하고 선택적으로 "invalid" 부동소수점 예외를 발생시킨다.
- 양의 부호를 가진 유한한 `y`에 대해 `cacosh(-∞ + iy)`는 `+∞ + ipi`를 반환한다.
- 양의 부호를 가진 유한한 `y`에 대해 `cacosh(+∞ + iy)`는 `+∞ + i0`을 반환한다.
- `cacosh(-∞ + i∞)`는 `+∞ + i3pi/4`를 반환한다.
- `cacosh(+∞ + i∞)`는 `+∞ + ipi/4`를 반환한다.
- `cacosh(±∞ + iNaN)`은 `+∞ + iNaN`을 반환한다.
- 유한한 `y`에 대해 `cacosh(NaN + iy)`는 `NaN + iNaN`을 반환하고 선택적으로 "invalid" 부동소수점 예외를 발생시킨다.
- `cacosh(NaN + i∞)`는 `+∞ + iNaN`을 반환한다.
- `cacosh(NaN + iNaN)`은 `NaN + iNaN`을 반환한다.

##### G.6.2.2 The casinh functions

1

- `casinh(conj(z)) = conj(casinh(z))` 이고 `casinh`는 홀함수이다.
- `casinh(+0 + i0)`은 `0 + i0`을 반환한다.
- 양의 부호를 가진 유한한 `x`에 대해 `casinh(x + i∞)`는 `+∞ + ipi/2`를 반환한다.
- 유한한 `x`에 대해 `casinh(x + iNaN)`은 `NaN + iNaN`을 반환하고 선택적으로 "invalid" 부동소수점 예외를 발생시킨다.
- 양의 부호를 가진 유한한 `y`에 대해 `casinh(+∞ + iy)`는 `+∞ + i0`을 반환한다.
- `casinh(+∞ + i∞)`는 `+∞ + ipi/4`를 반환한다.
- `casinh(+∞ + iNaN)`은 `+∞ + iNaN`을 반환한다.
- `casinh(NaN + i0)`은 `NaN + i0`을 반환한다.
- 유한한 0이 아닌 `y`에 대해 `casinh(NaN + iy)`는 `NaN + iNaN`을 반환하고 선택적으로 "invalid" 부동소수점 예외를 발생시킨다.
- `casinh(NaN + i∞)`는 `±∞ + iNaN`을 반환한다(결과 실수부의 부호는 unspecified).
- `casinh(NaN + iNaN)`은 `NaN + iNaN`을 반환한다.

##### G.6.2.3 The catanh functions

1

- `catanh(conj(z)) = conj(catanh(z))` 이고 `catanh`는 홀함수이다.
- `catanh(+0 + i0)`은 `+0 + i0`을 반환한다.
- `catanh(+0 + iNaN)`은 `+0 + iNaN`을 반환한다.
- `catanh(+1 + i0)`은 `+∞ + i0`을 반환하고 "divide-by-zero" 부동소수점 예외를 발생시킨다.
- 유한한 양의 부호의 `x`에 대해 `catanh(x + i∞)`는 `+0 + ipi/2`를 반환한다.
- 0이 아닌 유한한 `x`에 대해 `catanh(x + iNaN)`은 `NaN + iNaN`을 반환하고 선택적으로 "invalid" 부동소수점 예외를 발생시킨다.
- 유한한 양의 부호의 `y`에 대해 `catanh(+∞ + iy)`는 `+0 + ipi/2`를 반환한다.
- `catanh(+∞ + i∞)`는 `+0 + ipi/2`를 반환한다.
- `catanh(+∞ + iNaN)`은 `+0 + iNaN`을 반환한다.
- 유한한 `y`에 대해 `catanh(NaN + iy)`는 `NaN + iNaN`을 반환하고 선택적으로 "invalid" 부동소수점 예외를 발생시킨다.
- `catanh(NaN + i∞)`는 `±0 + ipi/2`를 반환한다(결과 실수부의 부호는 unspecified).
- `catanh(NaN + iNaN)`은 `NaN + iNaN`을 반환한다.

##### G.6.2.4 The ccosh functions

1

- `ccosh(conj(z)) = conj(ccosh(z))` 이고 `ccosh`는 짝함수이다.
- `ccosh(+0 + i0)`은 `1 + i0`을 반환한다.
- `ccosh(+0 + i∞)`는 `NaN ± i0`을 반환하고 "invalid" 부동소수점 예외를 발생시킨다.
- `ccosh(+0 + iNaN)`은 `NaN ± i0`을 반환한다.
- 유한한 0이 아닌 `x`에 대해 `ccosh(x + i∞)`는 `NaN + iNaN`을 반환하고 "invalid" 부동소수점 예외를 발생시킨다.
- 유한한 0이 아닌 `x`에 대해 `ccosh(x + iNaN)`은 `NaN + iNaN`을 반환하고 선택적으로 "invalid" 부동소수점 예외를 발생시킨다.
- `ccosh(+∞ + i0)`은 `+∞ + i0`을 반환한다.
- 유한한 0이 아닌 `y`에 대해 `ccosh(+∞ + iy)`는 `+∞ cis(y)`를 반환한다.
- `ccosh(+∞ + i∞)`는 `±∞ + iNaN`을 반환하고 "invalid" 부동소수점 예외를 발생시킨다.
- `ccosh(+∞ + iNaN)`은 `+∞ + iNaN`을 반환한다.
- `ccosh(NaN + i0)`은 `NaN ± i0`을 반환한다.
- 0이 아닌 모든 수 `y`에 대해 `ccosh(NaN + iy)`는 `NaN + iNaN`을 반환하고 선택적으로 "invalid" 부동소수점 예외를 발생시킨다.
- `ccosh(NaN + iNaN)`은 `NaN + iNaN`을 반환한다.

##### G.6.2.5 The csinh functions

1

- `csinh(conj(z)) = conj(csinh(z))` 이고 `csinh`는 홀함수이다.
- `csinh(+0 + i0)`은 `+0 + i0`을 반환한다.
- `csinh(+0 + i∞)`는 `±0 + iNaN`을 반환하고 "invalid" 부동소수점 예외를 발생시킨다.
- `csinh(+0 + iNaN)`은 `±0 + iNaN`을 반환한다.
- 양의 유한한 `x`에 대해 `csinh(x + i∞)`는 `NaN + iNaN`을 반환하고 "invalid" 부동소수점 예외를 발생시킨다.
- 유한한 0이 아닌 `x`에 대해 `csinh(x + iNaN)`은 `NaN + iNaN`을 반환하고 선택적으로 "invalid" 부동소수점 예외를 발생시킨다.
- `csinh(+∞ + i0)`은 `+∞ + i0`을 반환한다.
- 양의 유한한 `y`에 대해 `csinh(+∞ + iy)`는 `+∞ cis(y)`를 반환한다.
- `csinh(+∞ + i∞)`는 `±∞ + iNaN`을 반환하고 "invalid" 부동소수점 예외를 발생시킨다.
- `csinh(+∞ + iNaN)`은 `±∞ + iNaN`을 반환한다(결과 실수부의 부호는 unspecified).
- `csinh(NaN + i0)`은 `NaN + i0`을 반환한다.
- 0이 아닌 모든 수 `y`에 대해 `csinh(NaN + iy)`는 `NaN + iNaN`을 반환하고 선택적으로 "invalid" 부동소수점 예외를 발생시킨다.
- `csinh(NaN + iNaN)`은 `NaN + iNaN`을 반환한다.

##### G.6.2.6 The ctanh functions

1

- `ctanh(conj(z)) = conj(ctanh(z))` 이고 `ctanh`는 홀함수이다.
- `ctanh(+0 + i0)`은 `+0 + i0`을 반환한다.
- `ctanh(0 + i∞)`는 `0 + iNaN`을 반환하고 "invalid" 부동소수점 예외를 발생시킨다.
- 유한한 0이 아닌 `x`에 대해 `ctanh(x + i∞)`는 `NaN + iNaN`을 반환하고 "invalid" 부동소수점 예외를 발생시킨다.
- `ctanh(0 + iNaN)`은 `0 + iNaN`을 반환한다.
- 유한한 0이 아닌 `x`에 대해 `ctanh(x + iNaN)`는 `NaN + iNaN`을 반환하고 선택적으로 "invalid" 부동소수점 예외를 발생시킨다.
- 양의 부호를 가진 유한한 `y`에 대해 `ctanh(+∞ + iy)`는 `1 + i0 sin(2y)`를 반환한다.
- `ctanh(+∞ + i∞)`는 `1 ± i0`을 반환한다(결과 허수부의 부호는 unspecified).
- `ctanh(+∞ + iNaN)`은 `1 ± i0`을 반환한다(결과 허수부의 부호는 unspecified).
- `ctanh(NaN + i0)`은 `NaN + i0`을 반환한다.
- 0이 아닌 모든 수 `y`에 대해 `ctanh(NaN + iy)`는 `NaN + iNaN`을 반환하고 선택적으로 "invalid" 부동소수점 예외를 발생시킨다.
- `ctanh(NaN + iNaN)`은 `NaN + iNaN`을 반환한다.

#### G.6.3 Exponential and logarithmic functions

##### G.6.3.1 The cexp functions

1

- `cexp(conj(z)) = conj(cexp(z))`
- `cexp(±0 + i0)`은 `1 + i0`을 반환한다.
- 유한한 `x`에 대해 `cexp(x + i∞)`는 `NaN + iNaN`을 반환하고 "invalid" 부동소수점 예외를 발생시킨다.
- 유한한 `x`에 대해 `cexp(x + iNaN)`는 `NaN + iNaN`을 반환하고 선택적으로 "invalid" 부동소수점 예외를 발생시킨다.
- `cexp(+∞ + i0)`은 `+∞ + i0`을 반환한다.
- 유한한 `y`에 대해 `cexp(-∞ + iy)`는 `+0 cis(y)`를 반환한다.
- 유한한 0이 아닌 `y`에 대해 `cexp(+∞ + iy)`는 `+∞ cis(y)`를 반환한다.
- `cexp(-∞ + i∞)`는 `±0 ± i0`을 반환한다(실수부와 허수부의 부호는 unspecified).
- `cexp(+∞ + i∞)`는 `±∞ + iNaN`을 반환하고 "invalid" 부동소수점 예외를 발생시킨다.
- `cexp(-∞ + iNaN)`은 `±0 ± i0`을 반환한다(실수부와 허수부의 부호는 unspecified).
- `cexp(+∞ + iNaN)`은 `±∞ + iNaN`을 반환한다(결과 실수부의 부호는 unspecified).
- `cexp(NaN + i0)`은 `NaN + i0`을 반환한다.
- 0이 아닌 모든 수 `y`에 대해 `cexp(NaN + iy)`는 `NaN + iNaN`을 반환하고 선택적으로 "invalid" 부동소수점 예외를 발생시킨다.
- `cexp(NaN + iNaN)`은 `NaN + iNaN`을 반환한다.

##### G.6.3.2 The clog functions

1

- `clog(conj(z)) = conj(clog(z))`
- `clog(-0 + i0)`은 `-∞ + ipi`를 반환하고 "divide-by-zero" 부동소수점 예외를 발생시킨다.
- `clog(+0 + i0)`은 `-∞ + i0`을 반환하고 "divide-by-zero" 부동소수점 예외를 발생시킨다.
- 유한한 `x`에 대해 `clog(x + i∞)`는 `+∞ + ipi/2`를 반환한다.
- 유한한 `x`에 대해 `clog(x + iNaN)`는 `NaN + iNaN`을 반환하고 선택적으로 "invalid" 부동소수점 예외를 발생시킨다.
- 유한한 양의 부호의 `y`에 대해 `clog(-∞ + iy)`는 `+∞ + ipi`를 반환한다.
- 유한한 양의 부호의 `y`에 대해 `clog(+∞ + iy)`는 `+∞ + i0`을 반환한다.
- `clog(-∞ + i∞)`는 `+∞ + i3pi/4`를 반환한다.
- `clog(+∞ + i∞)`는 `+∞ + ipi/4`를 반환한다.
- `clog(±∞ + iNaN)`은 `+∞ + iNaN`을 반환한다.
- 유한한 `y`에 대해 `clog(NaN + iy)`는 `NaN + iNaN`을 반환하고 선택적으로 "invalid" 부동소수점 예외를 발생시킨다.
- `clog(NaN + i∞)`는 `+∞ + iNaN`을 반환한다.
- `clog(NaN + iNaN)`은 `NaN + iNaN`을 반환한다.

#### G.6.4 Power and absolute-value functions

##### G.6.4.1 The cpow functions

1 `cpow` 함수들은 결과 각 부분 계산에 적절한 경우 부동소수점 예외를 발생시키며, spurious 부동소수점 예외를 발생시킬 수도 있다.462)

##### G.6.4.2 The csqrt functions

1

- `csqrt(conj(z)) = conj(csqrt(z))`
- `csqrt(±0 + i0)`은 `+0 + i0`을 반환한다.
- 모든 `x`(NaN 포함)에 대해 `csqrt(x + i∞)`는 `+∞ + i∞`를 반환한다.
- 유한한 `x`에 대해 `csqrt(x + iNaN)`는 `NaN + iNaN`을 반환하고 선택적으로 "invalid" 부동소수점 예외를 발생시킨다.
- 유한한 양의 부호의 `y`에 대해 `csqrt(-∞ + iy)`는 `+0 + i∞`를 반환한다.
- 유한한 양의 부호의 `y`에 대해 `csqrt(+∞ + iy)`는 `+∞ + i0`을 반환한다.
- `csqrt(-∞ + iNaN)`은 `NaN ± i∞`를 반환한다(결과 허수부의 부호는 unspecified).
- `csqrt(+∞ + iNaN)`은 `+∞ + iNaN`을 반환한다.
- 유한한 `y`에 대해 `csqrt(NaN + iy)`는 `NaN + iNaN`을 반환하고 선택적으로 "invalid" 부동소수점 예외를 발생시킨다.
- `csqrt(NaN + iNaN)`은 `NaN + iNaN`을 반환한다.

### G.7 Type-generic math `<tgmath.h>`

1 complex 인수를 받는 type-generic 매크로는 imaginary 인수도 받는다. 인수가 imaginary이면 매크로는 해당 함수에 맞게 real, imaginary, complex 형의 식으로 확장된다. 인수가 imaginary일 때 `cos`, `cosh`, `fabs`, `carg`, `cimag`, `creal`의 형은 real이고, `sin`, `tan`, `sinh`, `tanh`, `asin`, `atan`, `asinh`, `atanh`의 형은 imaginary이며, 나머지는 complex이다.

2 imaginary 인수가 주어졌을 때, type-generic 매크로 `cos`, `sin`, `tan`, `cosh`, `sinh`, `tanh`, `asin`, `atan`, `asinh`, `atanh`는 각각 실수 함수로 다음과 같이 규정된다.

```text
cos(iy)   = cosh(y)
sin(iy)   = i sinh(y)
tan(iy)   = i tanh(y)
cosh(iy)  = cos(y)
sinh(iy)  = i sin(y)
tanh(iy)  = i tan(y)
asin(iy)  = i asinh(y)
atan(iy)  = i atanh(y)
asinh(iy) = i asin(y)
atanh(iy) = i atan(y)
```

## Annex H

(normative)

## IEC 60559 interchange and extended types

### H.1 Introduction

1 이 부속서는 IEC 60559가 규정하는 산술용 interchange 형식과 extended 부동소수점 형식을 갖는 C 언어 확장 형을 규정한다. 또한 그 표준의 비산술 interchange 형식을 지원하는 함수들도 포함한다. 이 부속서는 ISO/IEC TS 18661-3:2015, `Floating-point extensions for C - interchange and extended types`를 바탕으로 작성되었다.

2 `__STDC_IEC_60559_TYPES__`를 `202311L`로 정의하는 구현은 이 부속서의 규정에 적합해야 한다. 구현은 `__STDC_IEC_60559_BFP__`를 정의하여 IEC 60559 2진 부동소수점 산술 지원을 나타내거나, `__STDC_IEC_60559_DFP__`를 정의하여 IEC 60559 10진 부동소수점 산술 지원을 나타내는 경우(또는 둘 다인 경우)에만 `__STDC_IEC_60559_TYPES__`를 정의할 수 있다. C 언어와 IEC 60559 사이의 대응이 명시된 경우에는, 달리 서술하지 않는 한 IEC 60559가 규정한 동작을 참조에 의해 채택한다.

### H.2 Types

이 절은 IEC 60559 산술 interchange 형식과 extended 형식을 지원하는 형들을 규정한다. 인코딩 변환 함수(H.11.3)와 인코딩용 수치 변환 함수(H.12.3, H.12.4)는 IEC 60559가 규정한 비산술 interchange 형식을 지원한다.

#### H.2.1 Interchange floating types

IEC 60559는 구현 간 부동소수점 데이터 교환에 사용할 수 있는 interchange 형식과 그 인코딩을 규정한다. 이 형식들은 기수(2진 또는 10진)와 저장 폭 `N`으로 식별된다. 아래 두 표는 함수 `round()`가 가장 가까운 정수로 반올림한다고 할 때, IEC 60559 interchange 형식의 C 부동소수점 모델 매개변수463)(5.2.4.2.2)를 나타낸다.

```text
Binary interchange format parameters
Parameter                 binary16  binary32  binary64  binary128  binaryN (N >= 128)
N, storage width in bits  16        32        64        128        N, a multiple of 32
p, precision in bits      11        24        53        113        N - round(4 * log2(N)) + 13
emax, maximum exponent e  16        128       1024      16384      2^(N - p - 1)
emin, minimum exponent e  -13       -125      -1021     -16381     3 - emax

Decimal interchange format parameters
Parameter                 decimal32  decimal64  decimal128  decimalN (N >= 32)
N, storage width in bits  32         64         128         N, a multiple of 32
p, precision in bits      7          16         34          9 * (N / 32) - 2
emax, maximum exponent e  97         385        6145        3 * 2^((N / 16) + 3) + 1
emin, minimum exponent e  -94        -382       -6142       3 - emax
```

1 예 `binary160` 형식의 경우 `p = 144`, `emax = 32678`, `emin = -32765`이다. `decimal160` 형식의 경우 `p = 43`, `emax = 24577`, `emin = -24574`이다.

2 다음과 같이 지정되는 형들:

```text
_FloatN
```

여기서 `N`은 `16`, `32`, `64`, 또는 `128` 이상이면서 `32`의 배수이고, 또 다음과 같이 지정되는 형들:

```text
_DecimalN
```

여기서 `N >= 32`이고 `32`의 배수인 형들은 collectively interchange floating types라고 부른다. 각 interchange floating type은 자기 폭(`N`)과 기수(`_FloatN`은 2, `_DecimalN`은 10)에 대응하는 IEC 60559 interchange 형식을 가진다. 각 interchange floating type은 다른 어떤 형과도 compatible하지 않다.

3 `__STDC_IEC_60559_BFP__`와 `__STDC_IEC_60559_TYPES__`를 정의하는 구현은 `float`, `double`과 각각 동일한 표현 및 정렬 요구사항을 갖는 interchange floating type으로 `_Float32`와 `_Float64`를 제공해야 한다. 구현의 `long double` 형이 폭 `N > 64`인 IEC 60559 interchange 형식을 지원한다면, 구현은 또한 `long double`과 동일한 표현 및 정렬 요구사항을 갖는 interchange floating type `_FloatN`도 제공해야 한다. 구현은 다른 기수 2 interchange floating type `_FloatN`을 제공할 수 있으며, 지원되는 형 집합은 implementation-defined이다.

4 `__STDC_IEC_60559_DFP__`를 정의하는 구현은 10진 부동 형 `_Decimal32`, `_Decimal64`, `_Decimal128`(6.2.5)을 제공한다. 구현이 `__STDC_IEC_60559_TYPES__`도 정의한다면, 다른 기수 10 interchange floating type `_DecimalN`을 제공할 수 있으며, 지원되는 형 집합은 implementation-defined이다.

#### H.2.2 Non-arithmetic interchange formats

1 구현은 `<math.h>`의 관련 encoding-to-encoding 변환 함수(H.11.3.2)와 `<stdlib.h>`의 string-from-encoding 함수(H.12.3), string-to-encoding 함수(H.12.4)를 제공함으로써 IEC 60559 비산술 interchange 형식을 지원한다.

2 `__STDC_IEC_60559_BFP__`와 `__STDC_IEC_60559_TYPES__`를 정의하는 구현은 일부 IEC 60559 기수 2 interchange 형식을, 해당 형식을 가진 `_FloatN` 형(그리고 `float`, `double`)을 제공함으로써 산술 형식으로 지원한다. 구현은 다른 IEC 60559 기수 2 interchange 형식을 비산술 형식으로도 지원할 수 있으며, 지원되는 형 집합은 implementation-defined이다.

3 `__STDC_IEC_60559_DFP__`와 `__STDC_IEC_60559_TYPES__`를 정의하는 구현은 일부 IEC 60559 기수 10 interchange 형식을, 해당 형식을 가진 `_DecimalN` 형을 제공함으로써 산술 형식으로 지원한다. 구현은 다른 IEC 60559 기수 10 interchange 형식을 비산술 형식으로도 지원할 수 있으며, 지원되는 형 집합은 implementation-defined이다.

#### H.2.3 Extended floating types

1 IEC 60559는 각 basic 형식에 대해, 그 basic 형식보다 최대 지수와 정밀도가 더 큰 extended 형식을 규정한다. extended 형식은 입력 데이터에 사용된 basic 형식보다 더 높은 정밀도와 지수 범위를 가진 산술을 위해 의도되었다. 이 추가 정밀도와 범위는 중간 계산에서 round-off error를 줄이고 overflow와 underflow를 제거하는 경우가 많다. 아래 표는 C 부동소수점 모델(5.2.4.2.2)에 대해 정의된 이 매개변수들의 최소값을 보여 준다. 모든 IEC 60559 extended 형식(및 interchange 형식)에 대해 `emin = 3 - emax`이다.

```text
Extended format parameters for floating-point numbers
Extended formats associated with:
Parameter  binary32  binary64  binary128  decimal64  decimal128
p digits   >=32      64        128        22         40
emax       >=1024    16384     65536      6145       24577
```

2 `_Float32x`, `_Float64x`, `_Float128x`, `_Decimal64x`, `_Decimal128x` 형들은 각각 대응하는 IEC 60559 extended 형식을 지원하며 collectively extended floating types라고 한다. `_Float32x`의 값 집합은 `_Float64x`의 값 집합의 부분집합이고, `_Float64x`의 값 집합은 `_Float128x`의 값 집합의 부분집합이다. `_Decimal64x`의 값 집합은 `_Decimal128x`의 값 집합의 부분집합이다. 각 extended floating type은 다른 어떤 형과도 compatible하지 않다. `__STDC_IEC_60559_BFP__`와 `__STDC_IEC_60559_TYPES__`를 정의하는 구현은 `_Float32x`를 제공해야 하며, `_Float64x`, `_Float128x` 중 하나 또는 둘 모두를 제공할 수 있다. `__STDC_IEC_60559_DFP__`와 `__STDC_IEC_60559_TYPES__`를 정의하는 구현은 `_Decimal64x`를 제공해야 하며, `_Decimal128x`를 제공할 수 있다. 선택적 extended floating type들 중 어떤 것이 제공되는지는 implementation-defined이다.

3 주 1 IEC 60559는 `decimal32` 형식에 대응하는 extended 형식을 규정하지 않으며, 이 부속서도 `_Decimal32` 형에 대응하는 extended 형을 규정하지 않는다.

4 주 2 `_Float32x` 형은 `double`과 같은 형식을 가질 수 있다. `_Decimal64x` 형은 `_Decimal128`과 같은 형식을 가질 수 있다.

#### H.2.4 Classification of real floating types

1 6.2.5는 표준 부동 형을 `float`, `double`, `long double`의 총칭으로 정의하고, 10진 부동 형을 `_Decimal32`, `_Decimal64`, `_Decimal128`의 총칭으로 정의한다.

2 H.2.1은 interchange floating types를, H.2.3은 extended floating types를 정의한다.

3 `_FloatN`과 `_FloatNx` 형들은 collectively binary floating types라고 한다.

4 이 세부절은 decimal floating types를, 이 부속서에서 도입한 `_DecimalN`, `_DecimalNx` 형과 `_Decimal32`, `_Decimal64`, `_Decimal128`을 모두 포함하도록 확장한다.

5 이 세부절은 real floating types를, 표준 부동 형뿐 아니라 모든 interchange floating types와 extended floating types를 포함하도록 확장한다.

6 따라서 이 부속서에서 real floating types는 다음과 같이 분류된다.

- standard floating types: `float`, `double`, `long double`
- decimal floating types: `_DecimalN`, `_DecimalNx`
- binary floating types: `_FloatN`, `_FloatNx`
- interchange floating types: `_FloatN`, `_DecimalN`
- extended floating types: `_FloatNx`, `_DecimalNx`

7 주 1 standard floating types(기수가 implementation-defined임)는 binary floating types(항상 기수 2)에도 decimal floating types(항상 기수 10)에도 포함되지 않는다.

#### H.2.5 Complex types

1 이 세부절은 C complex 형(6.2.5)을, 대응하는 실수부가 binary floating type인 유사한 형들을 포함하도록 확장한다. `_FloatN`과 `_FloatNx` 형에 대해 각각 `_FloatN _Complex`, `_FloatNx _Complex`로 지정되는 complex 형이 있다. (Complex 형은 구현이 지원하지 않아도 되는 conditional feature이다. 6.10.9.3 참조.)

#### H.2.6 Imaginary types

1 이 세부절은 C imaginary 형(G.2)을, 대응하는 실수부가 binary floating type인 유사한 형들을 포함하도록 확장한다. `_FloatN`과 `_FloatNx` 형에 대해 각각 `_FloatN _Imaginary`, `_FloatNx _Imaginary`로 지정되는 imaginary 형이 있다. imaginary 형은 (실수 부동 형 및 complex 형과 함께) 부동 형이다. (imaginary 형을 포함하는 Annex G는 구현이 지원하지 않아도 되는 conditional feature이다. 6.10.9.3 참조.)

### H.3 Characteristics in `<float.h>`

1 이 세부절은 이 부속서에서 도입한 형들에도 `FLT_EVAL_METHOD`와 `DEC_EVAL_METHOD` 매크로가 적용되도록 확장한다.

2 `FLT_RADIX`가 `2`이면, `FLT_EVAL_METHOD`(5.2.4.2.2)의 값은 표준 부동 형과 binary floating type에 대한 evaluation format의 사용을 다음과 같이 특징짓는다.

```text
-1   indeterminable
0    값 집합이 float 값 집합의 진부분집합인 semantic type의 모든 연산과 상수는 float의 범위와 정밀도로 평가하고,
     그 밖의 모든 연산과 상수는 semantic type의 범위와 정밀도로 평가한다.
1    값 집합이 double 값 집합의 진부분집합인 semantic type의 모든 연산과 상수는 double의 범위와 정밀도로 평가하고,
     그 밖의 모든 연산과 상수는 semantic type의 범위와 정밀도로 평가한다.
2    값 집합이 long double 값 집합의 진부분집합인 semantic type의 모든 연산과 상수는 long double의 범위와 정밀도로 평가하고,
     그 밖의 모든 연산과 상수는 semantic type의 범위와 정밀도로 평가한다.
N    지원되는 interchange floating type _FloatN이 있을 때, 값 집합이 _FloatN 값 집합의 진부분집합인 semantic type의
     모든 연산과 상수는 _FloatN의 범위와 정밀도로 평가하고, 그 밖의 것은 semantic type의 범위와 정밀도로 평가한다.
N+1  지원되는 extended floating type _FloatNx가 있을 때, 값 집합이 _FloatNx 값 집합의 진부분집합인 semantic type의
     모든 연산과 상수는 _FloatNx의 범위와 정밀도로 평가하고, 그 밖의 것은 semantic type의 범위와 정밀도로 평가한다.
```

`FLT_RADIX`가 `2`가 아니면, binary floating type의 연산과 상수에 대한 evaluation format 사용은 implementation-defined이다.

3 implementation-defined 값인 `DEC_EVAL_METHOD`(5.2.4.2.3)은 decimal floating type에 대한 evaluation format 사용을 다음과 같이 특징짓는다.

```text
-1   indeterminable
0    모든 연산과 상수를 해당 형의 범위와 정밀도로만 평가한다.
1    값 집합이 _Decimal64 값 집합의 진부분집합인 semantic type의 모든 연산과 상수는 _Decimal64의 범위와 정밀도로 평가하고,
     그 밖의 모든 연산과 상수는 semantic type의 범위와 정밀도로 평가한다.
2    값 집합이 _Decimal128 값 집합의 진부분집합인 semantic type의 모든 연산과 상수는 _Decimal128의 범위와 정밀도로 평가하고,
     그 밖의 모든 연산과 상수는 semantic type의 범위와 정밀도로 평가한다.
N    지원되는 interchange floating type _DecimalN이 있을 때, 값 집합이 _DecimalN 값 집합의 진부분집합인 semantic type의
     모든 연산과 상수는 _DecimalN의 범위와 정밀도로 평가하고, 그 밖의 것은 semantic type의 범위와 정밀도로 평가한다.
N+1  지원되는 extended floating type _DecimalNx가 있을 때, 값 집합이 _DecimalNx 값 집합의 진부분집합인 semantic type의
     모든 연산과 상수는 _DecimalNx의 범위와 정밀도로 평가하고, 그 밖의 것은 semantic type의 범위와 정밀도로 평가한다.
```

4 이 세부절은 또한 5.2.4.2.2에서 제시한 모델의 관점에서 binary floating type의 특성을 나타내는, 표준 부동 형용 매크로와 유사한 `<float.h>` 매크로들을 규정한다. 이 세부절은 5.2.4.2.3의 특성 규정을, 이 부속서에서 도입한 decimal floating type까지 포함하도록 일반화한다. 접두사 `FLTN_`은 `_FloatN` 형 또는 폭 `N`인 비산술 2진 interchange 형식을 나타낸다. 접두사 `FLTNX_`는 `_FloatNx` 형을 나타낸다. 접두사 `DECN_`은 `_DecimalN` 형 또는 폭 `N`인 비산술 10진 interchange 형식을 나타낸다. 접두사 `DECNX_`는 `_DecimalNx` 형을 나타낸다.

458) `__STDC_IEC_60559_COMPLEX__` 또는 `__STDC_IEC_559_COMPLEX__`를 정의하지 않는 구현은 이 규정에 적합할 필요가 없다. 이 목적을 위해 `__STDC_IEC_559_COMPLEX__`를 사용하는 것은 폐기 예정이므로 새 코드에서는 피하는 것이 좋다.

459) 6.3.1.2를 보라.

460) 이 성질들은 표가 다루는 경우들에 대해서는 이미 함의되지만, 모든 경우에 대해(적어도 `CX_LIMITED_RANGE`의 상태가 `"off"`일 때) 요구된다.

461) G.3에서 언급했듯이, complex 값은 적어도 한 부분이 무한대이면 다른 부분이 quiet NaN이더라도 무한대로 간주한다.

462) 이 규정은 `cpow(z, c)`를 `cexp(cclog(z))`로 구현할 수 있게 하면서도, 특수 경우를 더 신중하게 다루는 구현을 배제하지 않는다.

463) IEC 60559에서는 정상 부동소수점 수를 radix point의 왼쪽에 첫 유효 숫자가 오도록 표현한다. 따라서 C 모델의 지수(표에 제시된 값)는 같은 수에 대한 IEC 60559 모델 지수보다 1 더 크다.
