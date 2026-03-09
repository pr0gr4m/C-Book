# ISO/IEC 9899:2023 (N3054) 번역

원본: `C23/splits/out_offset19/46_P19_annex_F_H_part04.pdf`  
범위: Annex H.3 ~ H.11.2

## Annex H

(normative)

## IEC 60559 interchange and extended types

### H.3 `<float.h>`의 특성값 (계속)

5 코드에서 `<float.h>`를 처음 포함하는 지점에서 사용자가 `__STDC_WANT_IEC_60559_TYPES_EXT__`를 정의했다면, 다음이 적용된다(H.8). 구현이 제공하는 각 interchange 또는 extended floating type마다 `<float.h>`는 아래 목록의 관련 매크로를 정의해야 한다. 반대로, 구현이 제공하지 않는 타입에 대해서는, IEC 60559 비산술 binary interchange format 폭 `N`(H.2.2)을 지원하는 경우의 `FLTN_DECIMAL_DIG`와 `FLTN_DIG`를 제외하고는 `<float.h>`가 아래 목록의 관련 매크로를 정의해서는 안 된다.

6 signaling NaN 매크로

```text
FLTN_SNAN
DECN_SNAN
FLTNX_SNAN
DECNX_SNAN
```

은 각각 `_FloatN`, `_DecimalN`, `_FloatNx`, `_DecimalNx` 형의 상수식으로 확장되며, signaling NaN을 나타낸다. 선택적인 단항 `+` 또는 `-` 연산자 뒤에 signaling NaN 매크로를 두어, 같은 형이고 static 또는 thread storage duration을 갖는 객체를 초기화하면, 그 객체는 signaling NaN 값으로 초기화된다.

7 다음 목록에서 제시되는 정수 값들은 정수 상수식으로 치환되어야 한다.

- 지수 표현의 기수 `b`(binary는 2, decimal은 10)  
  표준 부동소수점 형에서는 이 값이 implementation-defined이며 `FLT_RADIX` 매크로로 지정된다. interchange 및 extended floating type에는 대응 매크로가 없고, 기수는 그 타입의 고유한 속성이다.
- floating-point significand의 비트 수 `p`

```text
FLTN_MANT_DIG
FLTNX_MANT_DIG
```

- coefficient의 자릿수 `p`

```text
DECN_MANT_DIG
DECNX_MANT_DIG
```

- `p`비트 부동소수점 수를 `n`자리 십진수 부동소수점 수로 반올림한 뒤 다시 원래 형식으로 되돌려도 값이 변하지 않도록 하는 십진 자릿수 `n`

```text
FLTN_DECIMAL_DIG
FLTNX_DECIMAL_DIG
```

- `q`자리 십진수 부동소수점 수를 `p`비트 부동소수점 수로 반올림한 뒤 다시 되돌려도 그 `q`개의 십진 자릿수가 변하지 않도록 하는 십진 자릿수 `q`

```text
FLTN_DIG
FLTNX_DIG
```

- 기수를 그 지수의 하나 작은 값으로 거듭제곱했을 때 정규화된 부동소수점 수가 되는 최소 음의 정수 `emin`

```text
FLTN_MIN_EXP
FLTNX_MIN_EXP
DECN_MIN_EXP
DECNX_MIN_EXP
```

- `10`의 해당 거듭제곱이 정규화된 부동소수점 수의 범위에 들어가도록 하는 최소 음의 정수 지수

```text
FLTN_MIN_10_EXP
FLTNX_MIN_10_EXP
```

- 기수를 그 지수의 하나 작은 값으로 거듭제곱했을 때 표현 가능한 유한 부동소수점 수가 되는 최대 정수 `emax`

```text
FLTN_MAX_EXP
FLTNX_MAX_EXP
DECN_MAX_EXP
DECNX_MAX_EXP
```

- `10`의 해당 거듭제곱이 표현 가능한 유한 부동소수점 수의 범위에 들어가도록 하는 최대 정수

```text
FLTN_MAX_10_EXP
FLTNX_MAX_10_EXP
```

- 표현 가능한 최대 유한 부동소수점 수

```text
FLTN_MAX
FLTNX_MAX
DECN_MAX
DECNX_MAX
```

- `1`과, 주어진 부동소수점 형에서 표현 가능한 `1`보다 큰 최소값의 차이

```text
FLTN_EPSILON
FLTNX_EPSILON
DECN_EPSILON
DECNX_EPSILON
```

- 최소 정규화 양의 부동소수점 수

```text
FLTN_MIN
FLTNX_MIN
DECN_MIN
DECNX_MIN
```

- 최소 양의 부동소수점 수

```text
FLTN_TRUE_MIN
FLTNX_TRUE_MIN
DECN_TRUE_MIN
DECNX_TRUE_MIN
```

### H.4 Conversions

1 이 하위절은 interchange 및 extended floating type을 다룰 수 있도록 usual arithmetic conversions(6.3.1.8)을 확장한다. 또한 어느 쪽도 상대 타입의 부분집합(또는 동등)이지 않은 타입들 사이에서 공통 형을 얻기 위한 암묵적 피연산자 변환을 허용하지 말라는 IEC 60559의 권고를 반영한다.

2 이 하위절은 F.3의 operation binding을 넓혀, IEC 60559 `convertFormat` 연산이 IEC 60559 산술 형식뿐 아니라 비산술 형식에도 적용되도록 한다.

#### H.4.1 Real floating and integer

1 interchange 또는 extended floating type의 유한값을 `bool` 이외의 정수형으로 변환할 때는 소수 부분을 버린다. 즉, 값은 0을 향해 truncate된다. 정수 부분의 값이 해당 정수형으로 표현될 수 없으면 `"invalid"` 부동소수점 예외를 발생시켜야 하며, 변환 결과는 unspecified이다.

2 정수형 값을 interchange 또는 extended floating type으로 변환할 때, 변환되는 값이 새 형에서 정확히 표현될 수 있으면 값은 변하지 않는다. 정확히 표현될 수 없으면, IEC 60559에서 지정한 대로 예외를 발생시키며 올바르게 반올림한 결과를 생성해야 한다.

#### H.4.2 Usual arithmetic conversions

1 어느 한 피연산자라도 floating type이면, common real type은 다음과 같이 결정된다.

- 한 피연산자가 decimal floating type이면, 다른 피연산자는 standard floating type, binary floating type, complex type, imaginary type이어서는 안 된다.
- 오직 한 피연산자만 floating type이면, 다른 피연산자는 그 floating type 피연산자의 corresponding real type으로 변환된다.
- 두 피연산자의 corresponding real type이 같으면 추가 변환은 필요 없다.
- 두 피연산자가 모두 floating type이고, corresponding real type들의 값 집합이 어느 쪽도 다른 쪽의 부분집합(또는 동등)이 아니면 동작은 undefined이다.
- 그 밖에 두 피연산자가 모두 floating type이고 corresponding real type들의 값 집합이 동등하지 않다면, 더 작은 엄격 부분집합에 해당하는 피연산자를, type domain은 바꾸지 않은 채 다른 피연산자의 corresponding real type을 갖는 형으로 변환한다.
- 두 피연산자가 모두 floating type이고 corresponding real type들의 값 집합이 동등하다면, 다음 규칙을 적용한다.
- 어느 한 피연산자의 corresponding real type이 interchange floating type이면, 다른 피연산자를 type domain 변화 없이 그와 같은 interchange floating type의 corresponding real type을 갖는 형으로 변환한다.
- 그 외에 어느 한 피연산자의 corresponding real type이 `long double`이면, 다른 피연산자를 type domain 변화 없이 corresponding real type이 `long double`인 형으로 변환한다.
- 그 외에 어느 한 피연산자의 corresponding real type이 `double`이면, 다른 피연산자를 type domain 변화 없이 corresponding real type이 `double`인 형으로 변환한다.464)
- 그 외에 어느 한 피연산자의 corresponding real type이 `_Float128x` 또는 `_Decimal128x`이면, 다른 피연산자를 type domain 변화 없이 각각 `_Float128x` 또는 `_Decimal128x`를 corresponding real type으로 갖는 형으로 변환한다.
- 그 외에 어느 한 피연산자의 corresponding real type이 `_Float64x` 또는 `_Decimal64x`이면, 다른 피연산자를 type domain 변화 없이 각각 `_Float64x` 또는 `_Decimal64x`를 corresponding real type으로 갖는 형으로 변환한다.

464) `float`가 다른 형과 같은 형식을 가질 수 있는 모든 경우는 위 규칙들에서 이미 다루었다.

#### H.4.3 Arithmetic and non-arithmetic formats

1 F.3의 IEC 60559 `convertFormat` 연산에 대한 operation binding은 다음과 같이 IEC 60559 산술 형식과 비산술 형식에 적용된다.

- floating type이 지원하는 산술 형식들 사이의 변환(같은 기수 또는 다른 기수): cast와 암묵적 변환
- 같은 기수의 비산술 interchange format들 사이의 변환: encoding-to-encoding conversion functions(H.11.3.2)
- 비산술 interchange format들 사이의 변환(같은 기수 또는 다른 기수): string-from-encoding functions(H.12.3)과 string-to-encoding functions(H.12.4)의 합성. 이때 변환은 정확하게 수행된다.
- interchange floating type이 지원하는 interchange format에서 같은 기수의 비산술 interchange format으로의 변환: encode functions(H.11.3.1.1, 7.12.16.1, 7.12.16.3)과 encoding-to-encoding functions(H.11.3.2)의 합성
- 같은 기수의 비산술 interchange format에서 interchange floating type이 지원하는 interchange format으로의 변환: encoding-to-encoding conversion functions(H.11.3.2)과 decode functions(H.11.3.1.2, 7.12.16.2, 7.12.16.4)의 합성. 예시는 H.11.3.2.1을 보라.
- 비산술 interchange format에서 floating type이 지원하는 산술 형식으로의 변환(같은 기수 또는 다른 기수): string-from-encoding functions(H.12.3)과 numeric conversion functions `strtod` 등(7.24.1.5, 7.24.1.6)의 합성. 예시는 H.12.2를 보라.
- floating type이 지원하는 산술 형식에서 비산술 interchange format으로의 변환(같은 기수 또는 다른 기수): numeric conversion functions `strfromd` 등(7.24.1.3, 7.24.1.4)과 string-to-encoding functions(H.12.4)의 합성. 이때 수치 변환은 정확하게 수행된다.

### H.5 Lexical Elements

#### H.5.1 Keywords

1 이 하위절은 키워드 목록(6.4.1)을 다음 항목으로 확장한다.

```text
_FloatN, where N is 16, 32, 64, or >= 128 and a multiple of 32
_Float32x
_Float64x
_Float128x
_DecimalN, where N is 96 or > 128 and a multiple of 32
_Decimal64x
_Decimal128x
```

#### H.5.2 Constants

1 이 하위절은 interchange 및 extended floating type의 상수를 지정한다.

2 이 하위절은 floating-suffix(6.4.4.2)에 다음도 포함되도록 확장한다: `fN`, `FN`, `fNx`, `FNx`, `dN`, `DN`, `dNx`, `DNx`.

3 floating suffix `dN`, `DN`, `dNx`, `DNx`는 hexadecimal-floating-constant에 사용해서는 안 된다.

4 floating suffix는 구현이 제공하지 않는 형을 가리켜서는 안 된다.

5 floating constant에 `fN` 또는 `FN` 접미사가 붙으면 그 형은 `_FloatN`이다. `fNx` 또는 `FNx`가 붙으면 `_FloatNx`이다. `dN` 또는 `DN`이 붙으면 `_DecimalN`이다. `dNx` 또는 `DNx`가 붙으면 `_DecimalNx`이다.

6 decimal floating type의 floating constant가 갖는 quantum exponent는 같은 numeric string에 대해 대응하는 `strtodN` 또는 `strtodNx` 함수(H.12.2)의 결과값과 동일하다.

7 참고 1: `N = 32`, `64`, `128`인 경우, 이 하위절에서 `_DecimalN` 형 상수에 사용하는 접미사 `dN`, `DN`은 6.4.4.2에서 같은 형에 대해 사용하는 `df`, `dd`, `dl`, `DF`, `DD`, `DL`과 동등한 대안이다.

### H.6 Expressions

1 이 하위절은 expression 규정을 확장하여 interchange 및 extended floating type도 포괄한다.

2 interchange 또는 extended floating type 피연산자가 포함된 연산자는 IEC 60559의 의미론에 따라 평가되며, IEC 60559가 지정하는 preferred quantum exponent를 갖는 decimal floating-point 결과의 생성도 포함한다(5.2.4.2.3 참조).

3 multiplicative operators(6.5.5), additive operators(6.5.6), relational operators(6.5.8), equality operators(6.5.9), compound assignment operators(6.5.16.2)에서 어느 한 피연산자가 decimal floating type이면, 다른 피연산자는 standard floating type, binary floating type, complex type, imaginary type이어서는 안 된다.

4 conditional operator(6.5.15)에서 두 번째 또는 세 번째 피연산자가 decimal floating type이면, 나머지 하나도 standard floating type, binary floating type, complex type, imaginary type이어서는 안 된다.

5 F.9.2에 언급된 expression의 동등성은 standard floating type뿐 아니라 binary floating type의 expression에도 적용된다.

### H.7 Declarations

1 이 하위절은 type specifier 목록(6.7.2)을 다음 항목까지 포함하도록 확장한다.

```text
_FloatN, where N is 16, 32, 64, or >= 128 and a multiple of 32
_Float32x
_Float64x
_Float128x
_DecimalN, where N is 96 or > 128 and a multiple of 32
_Decimal64x
_Decimal128x
```

2 type specifier `_FloatN`(단, `N`은 16, 32, 64, 또는 128 이상인 32의 배수), `_Float32x`, `_Float64x`, `_Float128x`, `_DecimalN`(단, `N`은 96 또는 128 초과인 32의 배수), `_Decimal64x`, `_Decimal128x`는 구현이 대응 형을 지원하지 않으면 사용해서는 안 된다(6.10.9.3 및 H.2 참조).

3 이 하위절은 또한 6.7.2의 Constraints 목록에 다음을 추가한다.

```text
_FloatN, where N is 16, 32, 64, or >= 128 and a multiple of 32
_Float32x
_Float64x
_Float128x
_DecimalN, where N is 96 or > 128 and a multiple of 32
_Decimal64x
_Decimal128x
_FloatN _Complex, where N is 16, 32, 64, or >= 128 and a multiple of 32
_Float32x _Complex
_Float64x _Complex
_Float128x _Complex
```

### H.8 Identifiers in standard headers

1 이 annex가 라이브러리 헤더에 추가하는 식별자는, 적절한 헤더를 코드에서 처음 포함하는 지점에서 사용자가 `__STDC_WANT_IEC_60559_TYPES_EXT__`를 정의한 경우에만 해당 헤더에서 정의되거나 선언된다.

### H.9 Complex arithmetic `<complex.h>`

1 이 하위절은 corresponding real type이 binary floating type인 complex functions를 지정한다.

2 7.3의 각 함수 synopsis는, 하나 이상의 `double complex` 매개변수와 `double complex` 또는 `double` 반환값을 갖는 principal function을 포함하는 함수 family를 지정한다. 이 하위절은 synopsis를 확장하여, principal function과 같은 이름에 `fN` 및 `fNx` 접미사를 붙인 다른 함수들도 포함한다. 이 함수들은 매개변수와 반환값의 corresponding real type이 각각 `_FloatN` 및 `_FloatNx`인 corresponding function이다.

3 다음 함수 프로토타입이 7.3의 해당 하위절 synopsis에 추가된다. 구현이 제공하는 각 binary floating type마다 `<complex.h>`는 관련 함수를 선언해야 한다(H.8 참조). 반대로 구현이 제공하지 않는 binary floating type에 대해서는 `<complex.h>`가 관련 함수를 선언해서는 안 된다.

7.3.5 Trigonometric functions

```c
_FloatN complex cacosfN(_FloatN complex z);
_FloatNx complex cacosfNx(_FloatNx complex z);
_FloatN complex casinfN(_FloatN complex z);
_FloatNx complex casinfNx(_FloatNx complex z);
_FloatN complex catanfN(_FloatN complex z);
_FloatNx complex catanfNx(_FloatNx complex z);
_FloatN complex ccosfN(_FloatN complex z);
_FloatNx complex ccosfNx(_FloatNx complex z);
_FloatN complex csinfN(_FloatN complex z);
_FloatNx complex csinfNx(_FloatNx complex z);
_FloatN complex ctanfN(_FloatN complex z);
_FloatNx complex ctanfNx(_FloatNx complex z);
```

7.3.6 Hyperbolic functions

```c
_FloatN complex cacoshfN(_FloatN complex z);
_FloatNx complex cacoshfNx(_FloatNx complex z);
_FloatN complex casinhfN(_FloatN complex z);
_FloatNx complex casinhfNx(_FloatNx complex z);
_FloatN complex catanhfN(_FloatN complex z);
_FloatNx complex catanhfNx(_FloatNx complex z);
_FloatN complex ccoshfN(_FloatN complex z);
_FloatNx complex ccoshfNx(_FloatNx complex z);
_FloatN complex csinhfN(_FloatN complex z);
_FloatNx complex csinhfNx(_FloatNx complex z);
_FloatN complex ctanhfN(_FloatN complex z);
_FloatNx complex ctanhfNx(_FloatNx complex z);
```

7.3.7 Exponential and logarithmic functions

```c
_FloatN complex cexpfN(_FloatN complex z);
_FloatNx complex cexpfNx(_FloatNx complex z);
_FloatN complex clogfN(_FloatN complex z);
_FloatNx complex clogfNx(_FloatNx complex z);
```

7.3.8 Power and absolute value functions

```c
_FloatN cabsfN(_FloatN complex z);
_FloatNx cabsfNx(_FloatNx complex z);
_FloatN complex cpowfN(_FloatN complex x, _FloatN complex y);
_FloatNx complex cpowfNx(_FloatNx complex x, _FloatNx complex y);
_FloatN complex csqrtfN(_FloatN complex z);
_FloatNx complex csqrtfNx(_FloatNx complex z);
```

7.3.9 Manipulation functions

```c
_FloatN cargfN(_FloatN complex z);
_FloatNx cargfNx(_FloatNx complex z);
_FloatN cimagfN(_FloatN complex z);
_FloatNx cimagfNx(_FloatNx complex z);
_FloatN complex CMPLXFN(_FloatN x, _FloatN y);
_FloatNx complex CMPLXFNX(_FloatNx x, _FloatNx y);
_FloatN complex conjfN(_FloatN complex z);
_FloatNx complex conjfNx(_FloatNx complex z);
_FloatN complex cprojfN(_FloatN complex z);
_FloatNx complex cprojfNx(_FloatNx complex z);
_FloatN crealfN(_FloatN complex z);
_FloatNx crealfNx(_FloatNx complex z);
```

4 `<complex.h>`의 "future library directions"(7.33.1)에 나열된 함수들에 대해서도 가능한 접미사 집합은 `fN`, `fNx`를 포함하도록 확장된다.

### H.10 Floating-point environment

1 이 하위절은 부동소수점 환경(7.6)의 효과를 넓혀, 이 annex에서 지정한 타입과 형식에도 적용되도록 한다.

2 동일한 floating-point status flag들이 모든 floating type의 부동소수점 연산에 사용되며, 이 annex에서 도입된 형들에도 동일하게 적용된다. 또한 IEC 60559 비산술 interchange format에 대한 변환에도 이 상태 플래그들이 사용된다.

3 `fegetround`, `fesetround`로 접근하는 동적 반올림 방향 모드와 `FENV_ROUND` 반올림 제어 pragma는 standard floating type뿐 아니라 binary floating type 연산에도 적용되며, radix-2 비산술 interchange format에 대한 변환에도 적용된다. 마찬가지로 `fe_dec_getround`, `fe_dec_setround`로 접근하는 동적 반올림 방향 모드와 `FENV_DEC_ROUND` 반올림 제어 pragma는, 이 annex에서 도입한 decimal floating type을 포함한 모든 decimal floating type 연산과 radix-10 비산술 interchange format 변환에 적용된다.

4 7.6.2에서 standard floating type의 constant rounding mode 영향을 받는 함수 표는 binary floating type에도 그대로 적용된다. 표에 나오는 각 `<math.h>` 함수 family는 모든 standard 및 binary floating type 함수군을 뜻한다. 예를 들어 `acos` family에는 `acosf`, `acosl`, `acosfN`, `acosfNx`, 그리고 `acos`가 포함된다. `fMencfN`, `strfromencfN`, `strtoencfN` 함수들도 이 constant rounding mode의 영향을 받는다.

5 7.6.3에서 decimal floating type의 constant rounding mode 영향을 받는 함수 표에 있는 각 `<math.h>` 함수 family는 모든 decimal floating type 함수군을 뜻한다. 예를 들어 `acos` family에는 `acosdN`, `acosdNx`가 포함된다. `dMencbindN`, `dMencdecdN`, `strfromencbindN`, `strfromencdecdN`, `strtoencbindN`, `strtoencdecdN` 함수들도 이 constant rounding mode의 영향을 받는다.

### H.11 Mathematics `<math.h>`

1 이 하위절은 interchange 및 extended floating type에 대한 형, 함수, 매크로를 지정하며, 일반적으로 7.12와 F.10에 지정된 항목들에 대응한다.

2 모든 classification macro(7.12.3)와 comparison macro(7.12.17)는 interchange 및 extended floating type을 다루도록 자연스럽게 확장된다. comparison macro의 경우, 인수 형식들의 값 집합이 어느 쪽도 다른 쪽의 부분집합(또는 동등)이 아니면 동작은 undefined이다.

3 이 하위절은 또한 IEC 60559의 비산술 interchange format 지원의 일부인 encoding conversion functions도 지정한다(H.2.2 참조).

4 7.12의 대부분 함수 synopsis는, 하나 이상의 `double` 매개변수, `double` 반환값, 또는 그 둘 모두를 갖는 principal function을 포함하는 함수 family를 지정한다. 이 synopsis는 principal function과 같은 이름에 `fN`, `fNx`, `dN`, `dNx` 접미사가 붙은 함수들도 포함하도록 확장되며, 이 함수들의 매개변수와 반환값은 각각 `_FloatN`, `_FloatNx`, `_DecimalN`, `_DecimalNx` 형이다.

5 구현이 제공하는 각 interchange 또는 extended floating type에 대해, `<math.h>`는 관련 형과 매크로를 정의하고 관련 함수를 선언해야 한다(H.8 참조). 반대로 구현이 제공하지 않는 형에 대해서는, 명시적으로 달리 규정한 경우를 제외하고 `<math.h>`가 그 관련 형과 매크로를 정의하거나 함수를 선언해서는 안 된다.

6 7.12의

```text
float_t
double_t
```

형에 다음 형들이 추가된다.

```text
long_double_t
_FloatN_t
_DecimalN_t
```

여기서 `_FloatN_t`는 지원되는 각 `_FloatN` 형마다, `_DecimalN_t`는 지원되는 각 `_DecimalN` 형마다 존재한다. 이들은 모두 floating type이며, 다음을 만족한다.

- 각 형은 대응하는 real floating type과 적어도 같은 range와 precision을 가진다.
- `long_double_t`는 적어도 `double_t`와 같은 range와 precision을 가진다.
- `N > M`이면 `_FloatN_t`는 적어도 `_FloatM_t`와 같은 range와 precision을 가진다.
- `N > M`이면 `_DecimalN_t`는 적어도 `_DecimalM_t`와 같은 range와 precision을 가진다.

`FLT_RADIX`가 2이고 `FLT_EVAL_METHOD`(H.3)가 음수가 아니면, standard 또는 binary floating type에 대응하는 각 형은, 그 standard 또는 binary floating type의 연산과 상수 평가에 사용되도록 `FLT_EVAL_METHOD`가 지정한 range와 precision을 갖는 형이 된다. `DEC_EVAL_METHOD`(H.3)가 음수가 아니면, decimal floating type에 대응하는 각 형은, 그 decimal floating type의 연산과 상수 평가에 사용되도록 `DEC_EVAL_METHOD`가 지정한 range와 precision을 갖는 형이 된다.

7 예시: 지원되는 standard 및 binary floating type이 다음과 같다고 하자.

```text
Type                          IEC 60559 format
_Float16                      binary16
float, _Float32               binary32
double, _Float64, _Float32x   binary64
long double, _Float64x        80-bit binary64-extended
_Float128                     binary128
```

그러면 값 `m`에 대한 `FLT_EVAL_METHOD`에 따라 `_t` 접미사 형은 다음과 같이 된다.

```text
_t type/m          0         1         2           32
_Float16_t         float     double    long double _Float32
float_t            float     double    long double float
_Float32_t         _Float32  double    long double _Float32
double_t           double    double    long double double
_Float64_t         _Float64  _Float64  long double _Float64
long_double_t      long double long double long double long double
_Float128_t        _Float128 _Float128 _Float128   _Float128
```

```text
_t type/m          64        128       33          65
_Float16_t         _Float64  _Float128 _Float32x   _Float64x
float_t            _Float64  _Float128 _Float32x   _Float64x
_Float32_t         _Float64  _Float128 _Float32x   _Float64x
double_t           double    _Float128 double      _Float64x
_Float64_t         _Float64  _Float128 _Float64    _Float64x
long_double_t      long double _Float128 long double long double
_Float128_t        _Float128 _Float128 _Float128   _Float128
```

#### H.11.1 Macros

1 이 하위절은 7.12의 매크로를 다음과 같이 확장한다.

2 매크로

```text
HUGE_VAL_FN
HUGE_VAL_DN
HUGE_VAL_FNX
HUGE_VAL_DNX
```

은 각각 `_FloatN`, `_DecimalN`, `_FloatNx`, `_DecimalNx` 형의 상수식으로 확장되며, 양의 무한대를 나타낸다.

3 매크로

```text
FP_FAST_FMAFN
FP_FAST_FMADN
FP_FAST_FMAFNX
FP_FAST_FMADNX
```

은 각각 `_FloatN`, `_DecimalN`, `_FloatNx`, `_DecimalNx`에 대한 `FP_FAST_FMA`의 대응형이다.

4 다음 목록의 매크로들은 `FP_FAST_FADD`, `FP_FAST_FADDL`, `FP_FAST_DADDL` 등의 interchange 및 extended floating type 대응형이다.

5 `M < N`일 때, 다음 매크로들은 인수가 폭 `N`의 interchange floating type이고 반환형이 폭 `M`의 interchange floating type인 대응 함수들을 특징짓는다.

```text
FP_FAST_FMADDFN
FP_FAST_FMSUBFN
FP_FAST_FMMULFN
FP_FAST_FMDIVFN
FP_FAST_FMFMAFN
FP_FAST_FMSQRTFN
FP_FAST_DMADDDN
FP_FAST_DMSUBDN
FP_FAST_DMMULDN
FP_FAST_DMDIVDN
FP_FAST_DMFMADN
FP_FAST_DMSQRTDN
```

6 `M <= N`일 때, 다음 매크로들은 인수가 폭 `N` 형식을 확장하는 extended floating type이고 반환형이 폭 `M`의 interchange floating type인 대응 함수들을 특징짓는다.

```text
FP_FAST_FMADDFNX
FP_FAST_FMSUBFNX
FP_FAST_FMMULFNX
FP_FAST_FMDIVFNX
FP_FAST_FMFMAFNX
FP_FAST_FMSQRTFNX
FP_FAST_DMADDDNX
FP_FAST_DMSUBDNX
FP_FAST_DMMULDNX
FP_FAST_DMDIVDNX
FP_FAST_DMFMADNX
FP_FAST_DMSQRTDNX
```

7 `M < N`일 때, 다음 매크로들은 인수가 폭 `N`의 interchange floating type이고 반환형이 폭 `M` 형식을 확장하는 extended floating type인 대응 함수들을 특징짓는다.

```text
FP_FAST_FMXADDFN
FP_FAST_FMXSUBFN
FP_FAST_FMXMULFN
FP_FAST_FMXDIVFN
FP_FAST_FMXFMAFN
FP_FAST_FMXSQRTFN
FP_FAST_DMXADDDN
FP_FAST_DMXSUBDN
FP_FAST_DMXMULDN
FP_FAST_DMXDIVDN
FP_FAST_DMXFMADN
FP_FAST_DMXSQRTDN
```

8 `M < N`일 때, 다음 매크로들은 인수가 폭 `N` 형식을 확장하는 extended floating type이고 반환형이 폭 `M` 형식을 확장하는 extended floating type인 대응 함수들을 특징짓는다.

```text
FP_FAST_FMXADDFNX
FP_FAST_FMXSUBFNX
FP_FAST_FMXMULFNX
FP_FAST_FMXDIVFNX
FP_FAST_FMXFMAFNX
FP_FAST_FMXSQRTFNX
FP_FAST_DMXADDDNX
FP_FAST_DMXSUBDNX
FP_FAST_DMXMULDNX
FP_FAST_DMXDIVDNX
FP_FAST_DMXFMADNX
FP_FAST_DMXSQRTDNX
```

#### H.11.2 Functions

1 이 하위절은 각 7.12 하위절의 synopsis에 다음 함수들을 추가한다.

7.12.4 Trigonometric functions

```c
_FloatN acosfN(_FloatN x);
_FloatNx acosfNx(_FloatNx x);
_DecimalN acosdN(_DecimalN x);
_DecimalNx acosdNx(_DecimalNx x);
_FloatN asinfN(_FloatN x);
_FloatNx asinfNx(_FloatNx x);
_DecimalN asindN(_DecimalN x);
_DecimalNx asindNx(_DecimalNx x);
_FloatN atanfN(_FloatN x);
_FloatNx atanfNx(_FloatNx x);
_DecimalN atandN(_DecimalN x);
_DecimalNx atandNx(_DecimalNx x);
_FloatN atan2fN(_FloatN y, _FloatN x);
_FloatNx atan2fNx(_FloatNx y, _FloatNx x);
_DecimalN atan2dN(_DecimalN y, _DecimalN x);
_DecimalNx atan2dNx(_DecimalNx y, _DecimalNx x);
_FloatN cosfN(_FloatN x);
_FloatNx cosfNx(_FloatNx x);
_DecimalN cosdN(_DecimalN x);
_DecimalNx cosdNx(_DecimalNx x);
_FloatN sinfN(_FloatN x);
_FloatNx sinfNx(_FloatNx x);
_DecimalN sindN(_DecimalN x);
_DecimalNx sindNx(_DecimalNx x);
_FloatN tanfN(_FloatN x);
_FloatNx tanfNx(_FloatNx x);
_DecimalN tandN(_DecimalN x);
_DecimalNx tandNx(_DecimalNx x);
_FloatN acospifN(_FloatN x);
_FloatNx acospifNx(_FloatNx x);
_DecimalN acospidN(_DecimalN x);
_DecimalNx acospidNx(_DecimalNx x);
_FloatN asinpifN(_FloatN x);
_FloatNx asinpifNx(_FloatNx x);
_DecimalN asinpidN(_DecimalN x);
_DecimalNx asinpidNx(_DecimalNx x);
_FloatN atanpifN(_FloatN x);
_FloatNx atanpifNx(_FloatNx x);
_DecimalN atanpidN(_DecimalN x);
_DecimalNx atanpidNx(_DecimalNx x);
_FloatN atan2pifN(_FloatN y, _FloatN x);
_FloatNx atan2pifNx(_FloatNx y, _FloatNx x);
_DecimalN atan2pidN(_DecimalN y, _DecimalN x);
_DecimalNx atan2pidNx(_DecimalNx y, _DecimalNx x);
_FloatN cospifN(_FloatN x);
_FloatNx cospifNx(_FloatNx x);
_DecimalN cospidN(_DecimalN x);
_DecimalNx cospidNx(_DecimalNx x);
_FloatN sinpifN(_FloatN x);
_FloatNx sinpifNx(_FloatNx x);
_DecimalN sinpidN(_DecimalN x);
_DecimalNx sinpidNx(_DecimalNx x);
_FloatN tanpifN(_FloatN x);
_FloatNx tanpifNx(_FloatNx x);
_DecimalN tanpidN(_DecimalN x);
_DecimalNx tanpidNx(_DecimalNx x);
```

7.12.5 Hyperbolic functions

```c
_FloatN acoshfN(_FloatN x);
_FloatNx acoshfNx(_FloatNx x);
_DecimalN acoshdN(_DecimalN x);
_DecimalNx acoshdNx(_DecimalNx x);
_FloatN asinhfN(_FloatN x);
_FloatNx asinhfNx(_FloatNx x);
_DecimalN asinhdN(_DecimalN x);
_DecimalNx asinhdNx(_DecimalNx x);
_FloatN atanhfN(_FloatN x);
_FloatNx atanhfNx(_FloatNx x);
_DecimalN atanhdN(_DecimalN x);
_DecimalNx atanhdNx(_DecimalNx x);
_FloatN coshfN(_FloatN x);
_FloatNx coshfNx(_FloatNx x);
_DecimalN coshdN(_DecimalN x);
_DecimalNx coshdNx(_DecimalNx x);
_FloatN sinhfN(_FloatN x);
_FloatNx sinhfNx(_FloatNx x);
_DecimalN sinhdN(_DecimalN x);
_DecimalNx sinhdNx(_DecimalNx x);
_FloatN tanhfN(_FloatN x);
_FloatNx tanhfNx(_FloatNx x);
_DecimalN tanhdN(_DecimalN x);
_DecimalNx tanhdNx(_DecimalNx x);
```

7.12.6 Exponential and logarithmic functions

```c
_FloatN expfN(_FloatN x);
_FloatNx expfNx(_FloatNx x);
_DecimalN expdN(_DecimalN x);
_DecimalNx expdNx(_DecimalNx x);
_FloatN exp10fN(_FloatN x);
_FloatNx exp10fNx(_FloatNx x);
_DecimalN exp10dN(_DecimalN x);
_DecimalNx exp10dNx(_DecimalNx x);
_FloatN exp10m1fN(_FloatN x);
_FloatNx exp10m1fNx(_FloatNx x);
_DecimalN exp10m1dN(_DecimalN x);
_DecimalNx exp10m1dNx(_DecimalNx x);
_FloatN exp2fN(_FloatN x);
_FloatNx exp2fNx(_FloatNx x);
_DecimalN exp2dN(_DecimalN x);
_DecimalNx exp2dNx(_DecimalNx x);
_FloatN exp2m1fN(_FloatN x);
_FloatNx exp2m1fNx(_FloatNx x);
_DecimalN exp2m1dN(_DecimalN x);
_DecimalNx exp2m1dNx(_DecimalNx x);
_FloatN expm1fN(_FloatN x);
_FloatNx expm1fNx(_FloatNx x);
_DecimalN expm1dN(_DecimalN x);
_DecimalNx expm1dNx(_DecimalNx x);
_FloatN frexpfN(_FloatN value, int *exp);
_FloatNx frexpfNx(_FloatNx value, int *exp);
_DecimalN frexpdN(_DecimalN value, int *exp);
_DecimalNx frexpdNx(_DecimalNx value, int *exp);
int ilogbfN(_FloatN x);
int ilogbfNx(_FloatNx x);
int ilogbdN(_DecimalN x);
int ilogbdNx(_DecimalNx x);
_FloatN ldexpfN(_FloatN value, int exp);
_FloatNx ldexpfNx(_FloatNx value, int exp);
_DecimalN ldexpdN(_DecimalN value, int exp);
_DecimalNx ldexpdNx(_DecimalNx value, int exp);
long int llogbfN(_FloatN x);
long int llogbfNx(_FloatNx x);
long int llogbdN(_DecimalN x);
long int llogbdNx(_DecimalNx x);
_FloatN logfN(_FloatN x);
_FloatNx logfNx(_FloatNx x);
_DecimalN logdN(_DecimalN x);
_DecimalNx logdNx(_DecimalNx x);
_FloatN log10fN(_FloatN x);
_FloatNx log10fNx(_FloatNx x);
_DecimalN log10dN(_DecimalN x);
_DecimalNx log10dNx(_DecimalNx x);
_FloatN log10p1fN(_FloatN x);
_FloatNx log10p1fNx(_FloatNx x);
_DecimalN log10p1dN(_DecimalN x);
_DecimalNx log10p1dNx(_DecimalNx x);
_FloatN log1pfN(_FloatN x);
_FloatNx log1pfNx(_FloatNx x);
_FloatN logp1fN(_FloatN x);
_FloatNx logp1fNx(_FloatNx x);
_DecimalN log1pdN(_DecimalN x);
_DecimalNx log1pdNx(_DecimalNx x);
_DecimalN logp1dN(_DecimalN x);
_DecimalNx logp1dNx(_DecimalNx x);
_FloatN log2fN(_FloatN x);
_FloatNx log2fNx(_FloatNx x);
_DecimalN log2dN(_DecimalN x);
_DecimalNx log2dNx(_DecimalNx x);
_FloatN log2p1fN(_FloatN x);
_FloatNx log2p1fNx(_FloatNx x);
_DecimalN log2p1dN(_DecimalN x);
_DecimalNx log2p1dNx(_DecimalNx x);
_FloatN logbfN(_FloatN x);
_FloatNx logbfNx(_FloatNx x);
_DecimalN logbdN(_DecimalN x);
_DecimalNx logbdNx(_DecimalNx x);
_FloatN modffN(_FloatN x, _FloatN *iptr);
_FloatNx modffNx(_FloatNx x, _FloatNx *iptr);
_DecimalN modfdN(_DecimalN x, _DecimalN *iptr);
_DecimalNx modfdNx(_DecimalNx x, _DecimalNx *iptr);
_FloatN scalbnfN(_FloatN value, int exp);
_FloatNx scalbnfNx(_FloatNx value, int exp);
_DecimalN scalbndN(_DecimalN value, int exp);
_DecimalNx scalbndNx(_DecimalNx value, int exp);
_FloatN scalblnfN(_FloatN value, long int exp);
_FloatNx scalblnfNx(_FloatNx value, long int exp);
_DecimalN scalblndN(_DecimalN value, long int exp);
_DecimalNx scalblndNx(_DecimalNx value, long int exp);
```

7.12.7 Power and absolute-value functions

```c
_FloatN cbrtfN(_FloatN x);
_FloatNx cbrtfNx(_FloatNx x);
_DecimalN cbrtdN(_DecimalN x);
_DecimalNx cbrtdNx(_DecimalNx x);
_FloatN compoundnfN(_FloatN x, long long int n);
_FloatNx compoundnfNx(_FloatNx x, long long int n);
_DecimalN compoundndN(_DecimalN x, long long int n);
_DecimalNx compoundndNx(_DecimalNx x, long long int n);
_FloatN fabsfN(_FloatN x);
_FloatNx fabsfNx(_FloatNx x);
_DecimalN fabsdN(_DecimalN x);
_DecimalNx fabsdNx(_DecimalNx x);
_FloatN hypotfN(_FloatN x, _FloatN y);
_FloatNx hypotfNx(_FloatNx x, _FloatNx y);
_DecimalN hypotdN(_DecimalN x, _DecimalN y);
_DecimalNx hypotdNx(_DecimalNx x, _DecimalNx y);
_FloatN powfN(_FloatN x, _FloatN y);
_FloatNx powfNx(_FloatNx x, _FloatNx y);
_DecimalN powdN(_DecimalN x, _DecimalN y);
_DecimalNx powdNx(_DecimalNx x, _DecimalNx y);
_FloatN pownfN(_FloatN x, long long int n);
_FloatNx pownfNx(_FloatNx x, long long int n);
_DecimalN powndN(_DecimalN x, long long int n);
_DecimalNx powndNx(_DecimalNx x, long long int n);
_FloatN powrfN(_FloatN x, _FloatN y);
_FloatNx powrfNx(_FloatNx x, _FloatNx y);
_DecimalN powrdN(_DecimalN x, _DecimalN y);
_DecimalNx powrdNx(_DecimalNx x, _DecimalNx y);
_FloatN rootnfN(_FloatN x, long long int n);
_FloatNx rootnfNx(_FloatNx x, long long int n);
_DecimalN rootndN(_DecimalN x, long long int n);
_DecimalNx rootndNx(_DecimalNx x, long long int n);
_FloatN rsqrtfN(_FloatN x);
_FloatNx rsqrtfNx(_FloatNx x);
_DecimalN rsqrtdN(_DecimalN x);
_DecimalNx rsqrtdNx(_DecimalNx x);
_FloatN sqrtfN(_FloatN x);
_FloatNx sqrtfNx(_FloatNx x);
_DecimalN sqrtdN(_DecimalN x);
_DecimalNx sqrtdNx(_DecimalNx x);
```

7.12.8 Error and gamma functions

```c
_FloatN erffN(_FloatN x);
_FloatNx erffNx(_FloatNx x);
_DecimalN erfdN(_DecimalN x);
_DecimalNx erfdNx(_DecimalNx x);
_FloatN erfcfN(_FloatN x);
_FloatNx erfcfNx(_FloatNx x);
_DecimalN erfcdN(_DecimalN x);
_DecimalNx erfcdNx(_DecimalNx x);
_FloatN lgammafN(_FloatN x);
_FloatNx lgammafNx(_FloatNx x);
_DecimalN lgammadN(_DecimalN x);
_DecimalNx lgammadNx(_DecimalNx x);
_FloatN tgammafN(_FloatN x);
_FloatNx tgammafNx(_FloatNx x);
_DecimalN tgammadN(_DecimalN x);
_DecimalNx tgammadNx(_DecimalNx x);
```

7.12.9 Nearest integer functions

```c
_FloatN ceilfN(_FloatN x);
_FloatNx ceilfNx(_FloatNx x);
_DecimalN ceildN(_DecimalN x);
_DecimalNx ceildNx(_DecimalNx x);
_FloatN floorfN(_FloatN x);
_FloatNx floorfNx(_FloatNx x);
_DecimalN floordN(_DecimalN x);
_DecimalNx floordNx(_DecimalNx x);
_FloatN nearbyintfN(_FloatN x);
_FloatNx nearbyintfNx(_FloatNx x);
```
