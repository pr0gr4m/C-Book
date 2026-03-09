# ISO/IEC 9899:2023 (N3054) 번역

원본: `C23/splits/out_offset19/43_P19_annex_F_H_part01.pdf`  
범위: Annex F.1 ~ F.10.1.13

## Annex F

(normative)

## IEC 60559 부동소수점 산술

### F.1 Introduction

1 이 부속서는 IEC 60559 부동소수점 표준에 대한 C 언어 지원을 규정한다. IEC 60559 부동소수점 표준은 구체적으로 `Floating-point arithmetic`(ISO/IEC 60559:2020)이며, `IEEE Standard for Floating-Point Arithmetic`(IEEE 754-2019)로도 지정된다. 이하에서 IEC 60559는 보통 IEC 60559 연산, IEC 60559 형식 등과 같이 부동소수점 표준을 가리킨다.

2 IEC 60559 부동소수점 표준은 IEC 60559:2011(IEEE 754-2008)의 소규모 개정판이다. IEC 60559:2011은 IEC 60559:1989(IEEE 754-1985)에 대한 대규모 개정판으로, 2진 부동소수점 산술뿐 아니라 10진 부동소수점 산술도 규정했다.

3 `__STDC_IEC_60559_BFP__`를 `202311L`로 정의하는 구현은 2진 부동소수점 산술에 관해 이 부속서의 규정에 적합해야 하며, 또한 `__STDC_IEC_559__`를 `1`로 정의해야 한다.435)

4 `__STDC_IEC_60559_DFP__`를 `202311L`로 정의하는 구현은 이 부속서의 다음 세부절에 있는 10진 부동소수점 산술 규정에 적합해야 한다.

- F.2.1 Infinities and NaNs
- F.3 Operations
- F.4 Floating to integer conversions
- F.6 The return statement
- F.7 Contracted expressions
- F.8 Floating-point environment
- F.9 Optimization
- F.10 Mathematics `<math.h>` and `<tgmath.h>`

이 적합성 요구사항을 규정하는 목적상, 위 세부절에서 언급하는 매크로, 함수, 값은 모두 10진 부동소수점 형에 대응하는 매크로, 함수, 값으로 이해한다. 마찬가지로 "rounding direction mode"는 10진 부동소수점 산술의 반올림 방향 모드를 뜻하는 것으로 이해한다.

5 C 언어와 IEC 60559 사이의 대응이 명시된 경우, 달리 서술하지 않는 한 IEC 60559가 규정한 동작을 참조에 의해 채택한다.

### F.2 Types

1 C의 부동 형은 다음과 같이 IEC 60559 형식과 대응한다.

- `float` 형은 IEC 60559 `binary32` 형식에 대응한다.
- `double` 형은 IEC 60559 `binary64` 형식에 대응한다.
- `long double` 형은 IEC 60559 `binary128` 형식에 대응하고, 그렇지 않으면 IEC 60559 `binary64-extended` 형식에,436) 그것도 아니면 비 IEC 60559 확장 형식에, 그것도 아니면 IEC 60559 `binary64` 형식에 대응한다.

`long double` 형에 사용되는 비 IEC 60559 확장 형식은 IEC 60559 `binary64`보다 더 높은 정밀도를 가져야 하며, 적어도 IEC 60559 `binary64`와 같은 범위를 가져야 한다.437) `FLT_ROUNDS`의 값은 구현이 지원하는 모든 IEC 60559 형에 적용되지만, 비 IEC 60559 형에까지 적용될 필요는 없다.

Recommended practice

2 `long double` 형은 IEC 60559 `binary128` 형식에 대응하는 것이 바람직하며, 그렇지 않으면 IEC 60559 `binary64-extended` 형식에 대응하는 것이 바람직하다.

#### F.2.1 Infinities and NaNs

1 음의 무한대와 양의 무한대는 IEC 60559 형식에서 표현 가능하므로, 모든 실수는 표현 가능한 값의 범위 안에 있다(5.2.4.2.2).

2 `<float.h>`의 `NAN`과 `INFINITY` 매크로, 그리고 `<math.h>`의 `nan` 함수들은 IEC 60559 quiet NaN과 무한대를 지시하는 값을 제공한다. `<float.h>`의 `FLT_SNAN`, `DBL_SNAN`, `LDBL_SNAN` 매크로는 IEC 60559 signaling NaN을 지시하는 값을 제공한다.

3 이 부속서는 IEC 60559가 규정하는 signaling NaN의 완전한 지원을 요구하지는 않는다. 이 부속서에서 별도로 한정하지 않고 사용하는 NaN이라는 용어는 quiet NaN을 뜻한다. signaling NaN에 대한 규정이 제공되지 않은 경우, signaling NaN의 동작은 implementation-defined이다(IEC 60559 quiet NaN으로 취급하거나 IEC 60559 signaling NaN으로 취급한다).438)

4 "invalid" 부동소수점 예외를 발생시키는 임의의 연산자 또는 `<math.h>` 함수는, 결과가 부동 형이라면, 달리 명시하지 않는 한 quiet NaN을 반환해야 한다.

5 IEC 60559가 규정하는 signaling NaN 지원을 위해, 구현은 다음 권장 관행을 따르는 것이 좋다.

Recommended practice

6 달리 명시하지 않는 한, signaling NaN을 입력으로 받는 모든 부동소수점 연산자, `<math.h>` 함수, 또는 매크로는 "invalid" 부동소수점 예외를 발생시키는 것이 바람직하다.

7 주 1 어떤 함수들은 quiet NaN 인수를 전파하지 않는다. 예를 들어 `hypot(x, y)`는 `x` 또는 `y`가 무한대이고 다른 하나가 quiet NaN이면 무한대를 반환한다. 이 세부절의 권장 관행은 그런 함수들(및 다른 함수들)이 signaling NaN 인수를 받으면 "invalid" 부동소수점 예외를 발생시켜야 함을 규정하며, 이는 이런 경우 quiet NaN을 반환한다는 뜻도 된다.

8 `<fenv.h>` 헤더는, 그리고 오직 그 경우에만, 구현이 이 세부절의 권장 관행을 따른다면 `FE_SNANS_ALWAYS_SIGNAL` 매크로를 정의한다. 정의되어 있다면 `FE_SNANS_ALWAYS_SIGNAL`은 정수 상수 `1`로 확장된다.

### F.3 Operations

1 C의 연산자, 함수, 함수형 매크로는 다음 표와 같이 IEC 60559가 규정한 연산을 제공한다. 표에서 C 함수는 형 접미사 없는 함수 이름으로 나타낸다. C 기능의 규정은 나열된 절들에 있다. 달리 서술하지 않는 한, C 규정은 IEC 60559와 일치하도록 의도되어 있다.

```text
IEC 60559 operation                  C operation                          Clause
roundToIntegralTiesToEven            roundeven                           7.12.9.8, F.10.6.8
roundToIntegralTiesAway              round                               7.12.9.6, F.10.6.6
roundToIntegralTowardZero            trunc                               7.12.9.9, F.10.6.9
roundToIntegralTowardPositive        ceil                                7.12.9.1, F.10.6.1
roundToIntegralTowardNegative        floor                               7.12.9.2, F.10.6.2
roundToIntegralExact                 rint                                7.12.9.4, F.10.6.4
nextUp                               nextup                              7.12.11.5, F.10.8.5
nextDown                             nextdown                            7.12.11.6, F.10.8.6
getPayload                           getpayload                          F.10.13.1
setPayload                           setpayload                          F.10.13.2
setPayloadSignaling                  setpayloadsig                       F.10.13.3
quantize                             quantize                            7.12.15.1
sameQuantum                          samequantum                         7.12.15.2
quantum                              quantum                             7.12.15.3
encodeDecimal                        encodedec                           7.12.16.1
decodeDecimal                        decodedec                           7.12.16.2
encodeBinary                         encodebin                           7.12.16.3
decodeBinary                         decodebin                           7.12.16.4
remainder                            remainder, remquo                   7.12.10.2, F.10.7.2, 7.12.10.3, F.10.7.3
maximum                              fmaximum                            7.12.12.4, F.10.9.4
minimum                              fminimum                            7.12.12.5, F.10.9.4
maximumMagnitude                     fmaximum_mag                        7.12.12.6, F.10.9.4
minimumMagnitude                     fminimum_mag                        7.12.12.7, F.10.9.4
maximumNumber                        fmaximum_num                        7.12.12.8, F.10.9.5
minimumNumber                        fminimum_num                        7.12.12.9, F.10.9.5
maximumMagnitudeNumber               fmaximum_mag_num                    7.12.12.10, F.10.9.5
minimumMagnitudeNumber               fminimum_mag_num                    7.12.12.11, F.10.9.5
scaleB                               scalbn, scalbln                     7.12.6.19, F.10.3.19
logB                                 logb, ilogb, llogb                  7.12.6.17, F.10.3.17, 7.12.6.8, F.10.3.8, 7.12.6.10, F.10.3.10
addition                             +, fadd, faddl, daddl              6.5.6, 7.12.14.1, F.10.11
subtraction                          -, fsub, fsubl, dsubl              6.5.6, 7.12.14.2, F.10.11
multiplication                       *, fmul, fmull, dmull              6.5.5, 7.12.14.3, F.10.11
division                             /, fdiv, fdivl, ddivl              6.5.5, 7.12.14.4, F.10.11
squareRoot                           sqrt, fsqrt, fsqrtl, dsqrtl        7.12.7.10, F.10.4.10, 7.12.14.6, F.10.11
fusedMultiplyAdd                     fma, ffma, ffmal, dfmal            7.12.13.1, F.10.10.1, 7.12.14.5, F.10.11
convertFromInt                       cast and implicit conversion        6.3.1.4, 6.5.4
convertToIntegerTiesToEven           fromfp, ufromfp                    7.12.9.10, F.10.6.10
convertToIntegerTowardZero           fromfp, ufromfp                    7.12.9.10, F.10.6.10
convertToIntegerTowardPositive       fromfp, ufromfp                    7.12.9.10, F.10.6.10
convertToIntegerTowardNegative       fromfp, ufromfp                    7.12.9.10, F.10.6.10
convertToIntegerTiesToAway           fromfp, ufromfp, lround, llround   7.12.9.10, F.10.6.10, 7.12.9.7, F.10.6.7
convertToIntegerExactTiesToEven      fromfpx, ufromfpx                  7.12.9.11, F.10.6.11
convertToIntegerExactTowardZero      fromfpx, ufromfpx                  7.12.9.11, F.10.6.11
convertToIntegerExactTowardPositive  fromfpx, ufromfpx                  7.12.9.11, F.10.6.11
convertToIntegerExactTowardNegative  fromfpx, ufromfpx                  7.12.9.11, F.10.6.11
convertToIntegerExactTiesToAway      fromfpx, ufromfpx                  7.12.9.11, F.10.6.11
convertFormat - different formats    cast and implicit conversions       6.3.1.5, 6.5.4
convertFormat - same format          canonicalize                        7.12.11.7, F.10.8.7
convertFromDecimalCharacter          strtod, wcstod, scanf, wscanf,      7.24.1.5, 7.31.4.1.2, 7.23.6.4, 7.31.2.12, F.5
                                     decimal floating constants
convertToDecimalCharacter            printf, wprintf, strfromd           7.23.6.3, 7.31.2.11, 7.24.1.3, F.5
convertFromHexCharacter              strtod, wcstod, scanf, wscanf,      7.24.1.5, 7.31.4.1.2, 7.23.6.4, 7.31.2.12, F.5
                                     hexadecimal floating constants
convertToHexCharacter                printf, wprintf, strfromd           7.23.6.3, 7.31.2.11, 7.24.1.3, F.5
copy                                 memcpy, memmove, +(x)               7.26.2.1, 7.26.2.3
negate                               -(x)                                6.5.3.3
abs                                  fabs                                7.12.7.3, F.10.4.3
copySign                             copysign                            7.12.11.1, F.10.8.1
compareQuietEqual                    ==                                  6.5.9, F.9.3
compareQuietNotEqual                 !=                                  6.5.9, F.9.3
compareSignalingEqual                iseqsig                            7.12.17.7, F.10.14.1
compareSignalingGreater              >                                   6.5.8, F.9.3
compareSignalingGreaterEqual         >=                                  6.5.8, F.9.3
compareSignalingLess                 <                                   6.5.8, F.9.3
compareSignalingLessEqual            <=                                  6.5.8, F.9.3
compareSignalingNotEqual             !iseqsig(x)                         7.12.17.7, F.10.14.1
compareSignalingNotGreater           !(x > y)                            6.5.8, F.9.3
compareSignalingLessUnordered        !(x >= y)                           6.5.8, F.9.3
compareSignalingNotLess              !(x < y)                            6.5.8, F.9.3
compareSignalingGreaterUnordered     !(x <= y)                           6.5.8, F.9.3
compareQuietGreater                  isgreater                           7.12.17.1
compareQuietGreaterEqual             isgreaterequal                      7.12.17.2
compareQuietLess                     isless                              7.12.17.3
compareQuietLessEqual                islessequal                         7.12.17.4
compareQuietUnordered                isunordered                         7.12.17.6
compareQuietNotGreater               !isgreater(x, y)                    7.12.17.1
compareQuietLessUnordered            !isgreaterequal(x, y)               7.12.17.2
compareQuietNotLess                  !isless(x, y)                       7.12.17.3
compareQuietGreaterUnordered         !islessequal(x, y)                  7.12.17.4
compareQuietOrdered                  !isunordered(x, y)                  7.12.17.6
class                                fpclassify, signbit, issignaling    7.12.3.1, 7.12.3.7, 7.12.3.8
isSignMinus                          signbit                             7.12.3.7
isNormal                             isnormal                            7.12.3.6
isFinite                             isfinite                            7.12.3.3
isZero                               iszero                              7.12.3.10
isSubnormal                          issubnormal                         7.12.3.9
isInfinite                           isinf                               7.12.3.4
isNaN                                isnan                               7.12.3.5
isSignaling                          issignaling                         7.12.3.8
isCanonical                          iscanonical                         7.12.3.2
radix                                FLT_RADIX                           5.2.4.2.2
totalOrder                           totalorder                          F.10.12.1
totalOrderMag                        totalordermag                       F.10.12.2
lowerFlags                           feclearexcept                       7.6.4.1
raiseFlags                           fesetexcept                         7.6.4.4
testFlags                            fetestexcept                        7.6.4.7
testSavedFlags                       fetestexceptflag                    7.6.4.6
restoreFlags                         fesetexceptflag                     7.6.4.5
saveAllFlags                         fegetexceptflag                     7.6.4.2
getBinaryRoundingDirection           fegetround                          7.6.5.2
setBinaryRoundingDirection           fesetround                          7.6.5.5
saveModes                            fegetmode                           7.6.5.1
restoreModes                         fesetmode                           7.6.5.4
defaultModes                         fesetmode(FE_DFL_MODE)             7.6.5.4, 7.6
```

2 IEC 60559가 같은 기수(radix)를 갖는 서로 다른 형식의 피연산자에 대해서도 일부 연산을 제공하도록 요구하는 사항은, C의 usual arithmetic conversions(6.3.1.8)과 함수 호출 인수 변환(6.5.2.2)에 의해 충족된다. 예를 들어 다음 연산들은 `float f`와 `double d`를 입력으로 받아 `long double` 결과를 생성한다.

```c
(long double)f * d
powl(f, d)
```

3 `fmin`과 `fmax` 함수는 `fminimum_num`과 `fmaximum_num`으로 대체되었다. `fmin`과 `fmax` 함수는 (폐기된) IEC 60559:2011이 규정한 `minNum`과 `maxNum` 연산을 제공한다.

4 동일 형식에 대한 C 대입(6.5.16)과 "대입에 의한 것처럼" 수행되는 변환이 IEC 60559 `convertFormat` 연산인지 `copy` 연산인지439)는, `<fenv.h>`가 `FE_SNANS_ALWAYS_SIGNAL` 매크로(F.2.1)를 정의하더라도 implementation-defined이다. `return` 문의 반환 식이 반환형의 부동소수점 형식으로 평가되는 경우, 반환 식의 결과에 `convertFormat` 연산을 적용하는지도 implementation-defined이다.

5 단항 `+`와 `-` 연산자는 피연산자가 signaling NaN이라 하더라도 부동소수점 예외를 발생시키지 않는다.

6 C의 분류 매크로 `fpclassify`, `iscanonical`, `isfinite`, `isinf`, `isnan`, `isnormal`, `issignaling`, `issubnormal`, `iszero`, `signbit`는, 인수가 그 의미론적 형의 형식에 있을 때, 위 표에 나타낸 IEC 60559 연산을 제공한다. 이들 매크로는 인수가 signaling NaN이어도 부동소수점 예외를 발생시키지 않는다.

7 IEC 60559의 `isSignMinus` 연산을 제공하는 `signbit` 매크로는, 인수 값의 부호를 그 값 표현의 sign bit로 판정한다. 이는 IEC 60559에서 일반적으로 해석하지 않는 sign bit를 가진 NaN을 포함한 모든 값에 적용된다.

8 C의 `nearbyint` 함수들(7.12.9.3, F.10.6.3)은 (폐기된) ANSI/IEEE 854의 부록에서 권장한 `nearbyinteger` 함수를 제공한다.

9 C의 `nextafter`(7.12.11.3, F.10.8.3)와 `nexttoward`(7.12.11.4, F.10.8.4) 함수는 (폐기된) IEC 60559:1989의 부록에서 권장한 `nextafter` 함수를 제공한다. 다만 signed zero를 더 잘 다루기 위한 작은 변경이 있다.

10 `fegetround`, `fesetround` 함수 및 `FENV_ROUND` pragma와 함께 사용되는 매크로 `FE_DOWNWARD`, `FE_TONEAREST`, `FE_TONEARESTFROMZERO`, `FE_TOWARDZERO`, `FE_UPWARD`(7.6)는 각각 2진 부동소수점 산술에 대한 IEC 60559의 반올림 방향 속성 `roundTowardNegative`, `roundTiesToEven`, `roundTiesToAway`, `roundTowardZero`, `roundTowardPositive`를 나타낸다. 2진 부동소수점 산술에 대해 `roundTiesToAway` 속성을 지원하는 것, 따라서 `FE_TONEARESTFROMZERO` 매크로를 지원하는 것은 선택 사항이다.

11 C의 `fegetenv`(7.6.6.1), `feholdexcept`(7.6.6.2), `fesetenv`(7.6.6.3), `feupdateenv`(7.6.6.4) 함수는 IEC 60559 상태 플래그와 동적 제어 모드로 이루어진 동적 부동소수점 환경을 관리하는 기능을 제공한다.

12 IEC 60559는 피연산자 형식과 결과 형식이 지정된 연산을 요구한다. 따라서 IEC 60559 연산에 대응되는 수학 함수들(위 표 참조)은 인수 또는 결과에 있는 여분의 범위와 정밀도를 제거해야 한다.

13 IEC 60559는 결과를 피연산자와 같은 형식 및 더 넓은 형식으로 반올림하는 연산을, 더 좁은 형식으로 반올림하는 연산과 함께 요구한다(7.12.14 참조). 평가 형식이 의미론적 형(5.2.4.2.2)보다 넓은 연산자(`+`, `-`, `*`, `/`)는, 주어진 형식의 결과를 얻기 위해 추가 반올림 오차를 일으킬 수 있는 cast가 필요할 수 있으므로, IEEE 60559 연산 일부를 지원하지 못할 수 있다. 더 좁은 형으로 결과를 반올림하는 함수들(7.12.14)은, 내장 연산자와 cast만으로는 제공되지 않는 경우에, 같은 형식과 더 넓은 형식(그리고 더 좁은 형식)으로 결과를 반올림하는 IEC 60559 연산을 제공한다. 예를 들어 `ddivl(x, y)`는 평가 방식과 무관하게 `float x`를 `float y`로 나누어 올바르게 반올림된 `double` 나눗셈을 계산한다.

14 `remquo` 라이브러리 함수의 10진 버전은 제공되지 않는다. (`decimalremainder` 함수들이 IEC 60559가 정의한 `remainder` 연산을 제공한다.)

15 `convertFormat` 연산에 대한 대응은 IEC 60559 형식들 사이의 모든 변환에 적용된다. 따라서 Annex F에 적합한 구현에서는, 10진 부동 형과 IEC 60559 형식을 갖는 표준 부동 형 사이의 변환이 올바르게 반올림되며 IEC 60559가 규정한 대로 부동소수점 예외를 발생시킨다.

16 IEC 60559는 `convertFromHexCharacter`와 `convertToHexCharacter` 연산을 2진 부동소수점 산술에 대해서만 규정한다.

17 정수 상수 `10`은 10진 부동소수점 산술에 대해 IEC 60559가 정의한 `radix` 연산을 제공한다.

18 `fe_dec_getround`(7.6.5.3)와 `fe_dec_setround`(7.6.5.6) 함수는 10진 부동소수점 산술에 대해 IEC 60559가 정의한 `getDecimalRoundingDirection`과 `setDecimalRoundingDirection` 연산을 제공한다. `fe_dec_getround`, `fe_dec_setround` 함수와 `FENV_DEC_ROUND` pragma와 함께 사용되는 `FE_DEC_DOWNWARD`, `FE_DEC_TONEAREST`, `FE_DEC_TONEARESTFROMZERO`, `FE_DEC_TOWARDZERO`, `FE_DEC_UPWARD` 매크로(7.6)는 각각 10진 부동소수점 산술에 대한 IEC 60559의 반올림 방향 속성 `roundTowardNegative`, `roundTiesToEven`, `roundTiesToAway`, `roundTowardZero`, `roundTowardPositive`를 나타낸다.

19 `llquantexpdN` 함수들(7.12.15.4)은 정수 significand를 갖는 것으로 본 10진수에 대해, IEC 60559가 정의한 (quantum) 지수 `q`를 계산한다.

20 다음 표의 C 함수들은 IEC 60559가 권장하는 수학 연산에 대응한다. 그러나 IEC 60559가 자기 연산에 대해 규정하는 올바른 반올림은, 표의 C 함수들에 대해서는 요구되지 않는다. 7.33.8은 IEC 60559 수학 연산과 완전히 일치하는 함수들을 위해 (잠재적으로) `cr_` 접두 이름을 예약한다. 표에서 C 함수는 형 접미사 없는 함수 이름으로 나타낸다.

```text
IEC 60559 operation   C function   Clause
exp                   exp          7.12.6.1, F.10.3.1
expm1                 expm1        7.12.6.6, F.10.3.6
exp2                  exp2         7.12.6.4, F.10.3.4
exp2m1                exp2m1       7.12.6.5, F.10.3.5
exp10                 exp10        7.12.6.2, F.10.3.2
exp10m1               exp10m1      7.12.6.3, F.10.3.3
log                   log          7.12.6.11, F.10.3.11
log2                  log2         7.12.6.15, F.10.3.15
log10                 log10        7.12.6.12, F.10.3.12
logp1                 log1p, logp1 7.12.6.14, F.10.3.14
log2p1                log2p1       7.12.6.16, F.10.3.16
log10p1               log10p1      7.12.6.13, F.10.3.13
hypot                 hypot        7.12.7.4, F.10.4.4
rSqrt                 rsqrt        7.12.7.9, F.10.4.9
compound              compoundn    7.12.7.2, F.10.4.2
rootn                 rootn        7.12.7.8, F.10.4.8
pown                  pown         7.12.7.6, F.10.4.6
pow                   pow          7.12.7.5, F.10.4.5
powr                  powr         7.12.7.7, F.10.4.7
sin                   sin          7.12.4.6, F.10.1.6
cos                   cos          7.12.4.5, F.10.1.5
tan                   tan          7.12.4.7, F.10.1.7
sinPi                 sinpi        7.12.4.13, F.10.1.13
cosPi                 cospi        7.12.4.12, F.10.1.12
tanPi                 tanpi        7.12.4.14, F.10.1.14
asinPi                asinpi       7.12.4.9, F.10.1.9
acosPi                acospi       7.12.4.8, F.10.1.8
atanPi                atanpi       7.12.4.10, F.10.1.10
atan2Pi               atan2pi      7.12.4.11, F.10.1.11
asin                  asin         7.12.4.2, F.10.1.2
acos                  acos         7.12.4.1, F.10.1.1
atan                  atan         7.12.4.3, F.10.1.3
atan2                 atan2        7.12.4.4, F.10.1.4
sinh                  sinh         7.12.5.5, F.10.2.5
cosh                  cosh         7.12.5.4, F.10.2.4
tanh                  tanh         7.12.5.6, F.10.2.6
asinh                 asinh        7.12.5.2, F.10.2.2
acosh                 acosh        7.12.5.1, F.10.2.1
atanh                 atanh        7.12.5.3, F.10.2.3
```

### F.4 Floating to integer conversion

1 정수형이 `bool`이면 6.3.1.2가 적용되며, 부동소수점 값이 signaling NaN이 아닌 경우 변환은 부동소수점 예외를 발생시키지 않는다. 그렇지 않고, 부동소수점 값이 무한대이거나 NaN이거나, 그 정수부가 대상 정수형의 범위를 넘으면 "invalid" 부동소수점 예외가 발생하고 결과 값은 unspecified이다. 그 밖의 경우 결과 값은 6.3.1.4에 따라 정해진다. 정수형 범위를 넘지 않는 정수값 부동소수점 값을 변환할 때는 부동소수점 예외가 발생하지 않는다. 비정수 부동소수점 값을 변환할 때 "inexact" 부동소수점 예외가 발생하는지는 unspecified이다.440)

### F.5 Conversions between binary floating types and decimal character sequences

1 `<float.h>` 헤더는, 그리고 오직 그 경우에만, 소스 파일에서 `<float.h>`가 처음 포함되는 지점에 `__STDC_WANT_IEC_60559_EXT__`가 매크로로 정의되어 있다면 `CR_DECIMAL_DIG` 매크로를 정의한다. 정의되어 있다면 `CR_DECIMAL_DIG`는 조건부 식 포함 전처리 지시문에 사용할 수 있는 정수 상수 식으로 확장되며, 그 값은 지원되는 모든 IEC 60559 2진 형식과 유효한 10진 숫자 `CR_DECIMAL_DIG`개 이하를 갖는 문자 시퀀스 사이의 변환이 올바르게 반올림되도록 하는 수이다. `CR_DECIMAL_DIG`의 값은, IEC 60559 2진 형식에 대한 `T_DECIMAL_DIG` 매크로들 중 최댓값을 `M`이라 할 때, 적어도 `M + 3`이어야 한다. 구현이 모든 유효 자릿수 개수에 대해 정확한 반올림을 수행한다면, `CR_DECIMAL_DIG`는 `UINTMAX_MAX` 매크로의 값을 가져야 한다.

2 IEC 60559 2진 형식을 갖는 형에서 `CR_DECIMAL_DIG`보다 많은 유효 10진 숫자를 가진 문자 시퀀스로 변환할 때는, `CR_DECIMAL_DIG`자리까지 올바르게 반올림한 뒤 오른쪽에 0을 채워야 한다.

3 `CR_DECIMAL_DIG`보다 많은 유효 10진 숫자를 가진 문자 시퀀스에서 IEC 60559 2진 형식을 갖는 형으로 변환할 때는, 적용 가능한 반올림 방향에 따라 먼저 `CR_DECIMAL_DIG` 유효 숫자를 가진 중간 문자 시퀀스로 올바르게 반올림하고, 그 중간 결과(`CR_DECIMAL_DIG` 유효 숫자를 가짐)를 대상 형으로 다시 올바르게 반올림해야 한다. 두 변환 중 하나라도 부정확하면 "inexact" 부동소수점 예외가 한 번 발생한다.441) (두 번째 변환은 "overflow" 또는 "underflow" 부동소수점 예외를 발생시킬 수 있다.)

4 이 세부절의 규정은 IEC 60559 2진 형식과 10진 문자 시퀀스 사이의 변환이 관련된 모든 권장 관행을 따르도록 보장한다. 또한 적어도 `T_DECIMAL_DIG`개의 숫자를 가진 10진 문자 시퀀스로 IEC 60559 형식에서 변환한 다음, 최근접 반올림을 사용해 다시 되돌릴 때 항등 함수가 되도록 보장한다. 여기서 `T`는 그 형식의 매크로 접두사다.

5 `strtod`처럼 문자 시퀀스를 부동 형으로 변환하는 함수들은 반올림 방향을 따른다. 따라서 반올림 방향이 위쪽 또는 아래쪽일 수 있다면, 구현은 마이너스 부호가 붙은 시퀀스를 부호 없는 시퀀스를 변환한 결과에 단순히 음수를 취하는 방식으로 변환할 수 없다.

6 주 1 IEC 60559는, 한 자리 문자 문자열로 변환할 때 `roundTiesToEven`을 사용하고 두 후보의 최하위 자릿수가 모두 홀수인 경우, 더 큰 크기의 값을 만들어야 한다고 규정한다. 예를 들어 `9.5e2`의 가장 가까운 이웃이 `9.e2`와 `1.e3`인 경우가 이에 해당하며, 둘 다 significand 부분에 홀수 한 자리만 가진다.

### F.6 The return statement

반환 식이 반환형과 다른 부동소수점 형식에서 평가된다면, 그 식은 함수의 반환형으로 "대입에 의한 것처럼"442) 변환되고, 그 결과 값이 호출자에게 반환된다.

### F.7 Contracted expressions

1 contracted expression은 한 번 올바르게 반올림되며, 무한대, NaN, signed zero, subnormal, 반올림 방향을 IEC 60559가 다루는 기본 산술 연산과 일관된 방식으로 처리한다.

Recommended practice

2 contracted expression은 부동소수점 예외를 기본 산술 연산과 대체로 일관된 방식으로 발생시키는 것이 바람직하다.

### F.8 Floating-point environment

1 `<fenv.h>`에 정의된 부동소수점 환경은 IEC 60559 부동소수점 예외 상태 플래그와 반올림 방향 제어 모드를 포함한다. 또한 구현이 확장으로 제공하는 다른 부동소수점 상태나 모드도 포함할 수 있다.443)

2 이 부속서는 IEC 60559의 선택적 alternate exception handling 지원은 포함하지 않는다. 이 부속서의 규정은 IEC 60559의 기본 예외 처리를 가정한다. 즉, 플래그가 설정되고, 기본 결과가 전달되며, 실행은 계속된다. 구현은 확장으로 alternate exception handling을 제공할 수 있다.

#### F.8.1 Environment management

1 IEC 60559는 부동소수점 연산이 암묵적으로 부동소수점 예외 상태 플래그를 올리고, 반올림 제어 모드를 명시적으로 설정하여 부동소수점 연산 결과에 영향을 줄 수 있도록 요구한다. 이런 부동소수점 상태의 변화는 sequence point를 존중하는 부수 효과로 취급된다.444)

#### F.8.2 Translation

1 번역 중에는, 지정된 곳에서 상수 반올림 방향 모드(7.6.2)가 적용된다. 그 밖의 번역 시점에는 IEC 60559 기본 모드가 적용된다.

- 반올림 방향 모드는 최근접 반올림이다.
- 반올림 정밀도 모드(지원된다면)는 결과가 단축되지 않도록 설정된다.
- trapping 또는 stopping(지원된다면)은 모든 부동소수점 예외에 대해 비활성화된다.

Recommended practice

2 구현은 "inexact"를 제외한 각 번역 시점 부동소수점 예외에 대해 진단 메시지를 출력하는 것이 바람직하며,445) 그 후 프로그램 번역을 계속 진행하는 것이 바람직하다.

#### F.8.3 Execution

1 프로그램 시작 시, 동적 부동소수점 환경은 IEC 60559가 정하는 대로 초기화된다.

- 모든 부동소수점 예외 상태 플래그는 클리어된다.
- 동적 반올림 방향 모드는 최근접 반올림이다.
- 동적 반올림 정밀도 모드(지원된다면)는 결과가 단축되지 않도록 설정된다.
- trapping 또는 stopping(지원된다면)은 모든 부동소수점 예외에 대해 비활성화된다.

#### F.8.4 Constant expressions

1 정적 또는 스레드 저장 기간을 갖는 객체의 initializer 안에 있는 것이 아닌, 부동 형의 산술 상수 식은 실행 중에 평가되는 것처럼 취급된다. 따라서 동작 중인 부동소수점 제어 모드의 영향을 받으며, IEC 60559가 요구하는 대로 부동소수점 예외를 발생시킨다(`FENV_ACCESS` pragma의 상태가 `"on"`인 경우).446)

2 예

```c
#include <fenv.h>
#pragma STDC FENV_ACCESS ON
void f(void)
{
    float w[] = { 0.0/0.0 }; // 예외를 발생시킨다
    static float x = 0.0/0.0; // 예외를 발생시키지 않는다
    float y = 0.0/0.0; // 예외를 발생시킨다
    double z = 0.0/0.0; // 예외를 발생시킨다
    /* ... */
}
```

3 정적 초기화의 경우 나눗셈은 번역 시점에 수행되므로 (실행 시점의) 부동소수점 예외를 발생시키지 않는다. 반면 세 개의 자동 초기화에서는 invalid 나눗셈이 실행 시점에 발생한다.

#### F.8.5 Initialization

1 자동 초기화를 위한 모든 계산은 실행 시점에 수행되는 것처럼 취급된다. 따라서 동작 중인 모드의 영향을 받고 IEC 60559가 요구하는 대로 부동소수점 예외를 발생시킨다(`FENV_ACCESS` pragma의 상태가 `"on"`인 경우). 정적 또는 스레드 저장 기간을 가진 객체의 초기화를 위한 모든 계산은 번역 시점에 수행되는 것처럼 취급된다.

2 예

```c
#include <fenv.h>
#pragma STDC FENV_ACCESS ON
void f(void)
{
    float u[] = { 1.1e75 }; // 예외를 발생시킨다
    static float v = 1.1e75; // 예외를 발생시키지 않는다
    float w = 1.1e75; // 예외를 발생시킨다
    double x = 1.1e75; // 예외를 발생시킬 수 있다
    float y = 1.1e75f; // 예외를 발생시킬 수 있다
    long double z = 1.1e75; // 예외를 발생시키지 않는다
    /* ... */
}
```

3 `v`의 정적 초기화는 계산이 번역 시점에 수행되므로 (실행 시점의) 부동소수점 예외를 발생시키지 않는다. `u`와 `w`의 자동 초기화는 더 넓은 값 `1.1e75`를 실행 시점에 `float`로 변환해야 하므로 부동소수점 예외를 발생시킨다. `x`와 `y`의 자동 초기화도 실행 시점 변환을 수반한다. 그러나 어떤 식 평가 방식에서는 그 변환이 더 좁은 형식으로의 변환이 아니어서, 그 경우 부동소수점 예외가 발생하지 않는다.447) `z`의 자동 초기화도 실행 시점 변환을 수반하지만 더 좁은 형식으로의 변환이 아니므로 부동소수점 예외가 발생하지 않는다. `1.1e75`와 `1.1e75f` 부동 상수를 내부 표현으로 변환하는 일은 모든 경우에 번역 시점에 일어난다는 점에 유의하라.

#### F.8.6 Changing the environment

1 6.5에서 정의한 연산들과 표준 라이브러리에 대해 정의된 함수 및 매크로들은, 자신들의 규정이 가리키는 그대로(IEC 60559 적합성 포함) 부동소수점 상태 플래그와 제어 모드를 변경한다. 그 밖의 경우에는 플래그나 모드를(사용자가 감지할 수 있는 방식으로) 변경하지 않는다.

2 `<fenv.h>`의 `feraiseexcept` 함수 인수가 나타내는 부동소수점 예외들에 "overflow"와 "inexact"가 모두 포함되어 있으면, "overflow"가 "inexact"보다 먼저 발생한다. 마찬가지로, "underflow"와 "inexact"가 모두 포함되어 있으면 "underflow"가 "inexact"보다 먼저 발생한다.

### F.9 Optimization

1 이 절은 IEC 60559가 규정한 동작을 훼손할 수 있는 코드 변환과, 그렇지 않은 변환을 식별한다.

#### F.9.1 Global transformations

1 부동소수점 산술 연산과 외부 함수 호출은 최적화가 존중해야 하는 부수 효과를 수반할 수 있다. 적어도 `FENV_ACCESS` pragma의 상태가 `"on"`인 경우는 그러하다. 부동소수점 환경의 플래그와 모드는 전역 변수처럼 간주할 수 있으며, 부동소수점 연산(`+`, `*` 등)은 암묵적으로 모드를 읽고 플래그를 쓴다.

2 부수 효과에 대한 우려는 코드 이동과 겉보기에 쓸모없는 코드 제거를 막을 수 있다. 예를 들어

```c
#include <fenv.h>
#pragma STDC FENV_ACCESS ON
void f(double x)
{
    /* ... */
    for (i = 0; i < n; i++) x + 1;
    /* ... */
}
```

에서 `x+1`은 부동소수점 예외를 발생시킬 수 있으므로 제거할 수 없다. 또한 루프 본문이 아예 실행되지 않을 수도 있으므로(`0 >= n`일 수 있음), `x+1`을 루프 밖으로 이동시킬 수도 없다. 물론 구현이 이런 까다로운 경우를 배제할 수 있다면 그런 최적화는 유효하다.

3 이 규정은 부동소수점 예외의 순서나 발생 횟수에 대한 정보를 유지하는 trap handler 지원을 요구하지 않는다. 따라서 함수 호출 사이에서는 부동소수점 예외가 정확할 필요가 없다. 즉, 실제 예외 발생 순서와 횟수(1회를 초과하는 경우)는 소스 코드가 표현한 것과 달라질 수 있다. 따라서 앞의 루프는 다음처럼 취급될 수 있다.

```c
if (0 < n) x + 1;
```

#### F.9.2 Expression transformations

1 유효한 식 변환은 수치 값을 보존해야 한다.

2 아래의 동치 관계는 표준 부동 형의 식에 적용된다.

- `x/2` 와 `x * 0.5`
  유사하게 부정확한 상수를 수반하는 변환은 일반적으로 동치 식을 만들지 않지만, 상수가 정확하다면 이런 변환은 IEC 60559 기계 및 완전 반올림을 수행하는 다른 기계에서 가능하다.
- `1 * x`, `x/1`, `x`
  이 식들은 동치로 간주할 수 있다(IEC 60559 기계 등을 포함).448)
- `x/x` 와 `1.0`
  `x`가 0, 무한대, NaN일 수 있다면 동치가 아니다.
- `x - y`, `x + (-y)`, `(-y) + x`
  이 식들은 동치이다(IEC 60559 기계 등을 포함).
- `x - y` 와 `-(y - x)`
  동치가 아니다. `1 - 1`은 `+0`이지만 `-(1 - 1)`은 `-0`이기 때문이다(기본 반올림 방향에서).449)
- `x - x` 와 `0.0`
  `x`가 NaN이거나 무한대이면 동치가 아니다.
- `0 * x` 와 `0.0`
  `x`가 NaN, 무한대, 또는 `-0`이면 동치가 아니다.
- `x + 0` 와 `x`
  `x`가 `-0`이면 동치가 아니다. `(-0) + (+0)`은 기본 반올림 방향에서 `-0`이 아니라 `+0`을 만들기 때문이다.
- `x - 0` 와 `x`
  `(+0) - (+0)`은 반올림이 아래쪽(음의 무한대 방향)일 때 `-0`을 만들고, 그 밖에는 `+0`을 만든다. 그리고 `(-0) - (+0)`은 항상 `-0`을 만든다. 따라서 `FENV_ACCESS` pragma의 상태가 `"off"`여서 기본 반올림을 약속한다면, `x`가 0일 수 있더라도 구현은 `x - 0`을 `x`로 치환할 수 있다.
- `-x` 와 `0 - x`
  `x`가 `+0`이면 동치가 아니다. `-(+0)`은 `-0`을 만들지만, `0 - (+0)`은 (`rounding downward`가 아닌 한) `+0`을 만들기 때문이다.

3 10진 부동 형의 식에 대해서는, 변환이 수치 값뿐 아니라 quantum exponent도 보존해야 한다(5.2.4.2.3).

4 예 `1. * x == x`는 10진 부동소수점 식 `x`에 대해서는 유효하지만, `1.0 * x == x`는 유효하지 않다.

```text
1. * 12.34  = (+1, 1, 0)   * (+1, 1234, -2)  yields (+1, 1234, -2)   = 12.34
1.0 * 12.34 = (+1, 10, -1) * (+1, 1234, -2)  yields (+1, 12340, -3)  = 12.340
```

둘째 경우에는 인수 `12.34`와 결과 `12.340`의 quantum exponent가 다르므로, `1.0 * x`와 `x`가 동치 식이 아님을 보여준다.

#### F.9.3 Relational operators

1 `x != x == false`
  `x`가 NaN이면 `x != x` 식은 참이다.

`x == x == true`
  `x`가 NaN이면 `x == x` 식은 거짓이다.

`x < y == isless(x, y)` (마찬가지로 `<=`, `>`, `>=`에 대해서도)
  값은 같지만, `x` 또는 `y`가 NaN이고 `FENV_ACCESS` pragma의 상태가 `"on"`일 때의 부수 효과 때문에 이 식들은 동치가 아니다. 이 변환은 순서 없는 경우에 대해 "invalid" 부동소수점 예외를 일으키기 위해 추가 코드가 필요한 경우 바람직할 수 있지만, `FENV_ACCESS` pragma의 상태가 `"off"`인 경우에만 수행할 수 있다.

관계 연산자의 의미는 유지되어야 한다. 여기에는 소스 코드가 표현한 대로 순서 없는 경우를 처리하는 것도 포함된다.

2 예

```c
// a와 b가 unordered이면 g를 호출하고 "invalid"를 발생시킨다
if (a < b)
    f();
else
    g();
```

이는 다음과 동치가 아니다.

```c
// a와 b가 unordered이면 f를 호출하고 "invalid"를 발생시킨다
if (a >= b)
    g();
else
    f();
```

또한 다음과도 동치가 아니다.

```c
// a와 b가 unordered이면 "invalid"를 발생시키지 않고 f를 호출한다
if (isgreaterequal(a, b))
    g();
else
    f();
```

그리고 `FENV_ACCESS` pragma의 상태가 `"off"`가 아닌 한, 다음과도 동치가 아니다.

```c
// a와 b가 unordered이면 "invalid"를 발생시키지 않고 g를 호출한다
if (isless(a, b))
    f();
else
    g();
```

그러나 다음과는 동치이다.

```c
if (!(a < b))
    g();
else
    f();
```

#### F.9.4 Constant arithmetic

1 `FENV_ACCESS` pragma의 상태가 `"on"`인 곳에서는, 구현은 실행 시점 상수 산술이 발생시키는 부동소수점 예외를 존중해야 한다(F.8.4 및 F.8.5 참조). 부동소수점 예외를 발생시키지 않는 상수 연산은 번역 중 접을 수 있다. 다만 `FENV_ACCESS` pragma의 상태가 `"on"`이면, 반올림 방향을 아래쪽으로 바꾸었을 때 결과의 부호가 달라지지 않음을 추가로 확인해야 하며,450) 동적 반올림 정밀도 모드를 지원하는 구현은 그 연산 결과를 해당 연산의 의미론적 형으로 변환할 때도 부동소수점 예외가 발생하지 않음을 추가로 보장해야 한다.

### F.10 Mathematics `<math.h>` and `<tgmath.h>`

1 이 세부절은 IEC 60559 구현에 특히 적합한 `<math.h>`와 `<tgmath.h>` 기능의 규정을 담고 있다.

2 표준 C 매크로 `HUGE_VAL`과 그것의 `float`, `long double` 대응물인 `HUGE_VALF`, `HUGE_VALL`은 값이 양의 무한대인 식으로 확장된다.

3 `<math.h>`의 단일 인수 함수 `f` 중 수학적 대응 함수가 대칭(even)인 경우, 함수의 (유효한) 정의역 안에 있는 모든 `x`와 모든 반올림 모드에 대해 `f(-x)`는 `f(x)`이다. 수학적 대응 함수가 반대칭(odd)인 단일 인수 함수 `f`에 대해서는, IEC 60559 반올림 모드 `roundTiesToEven`, `roundTiesToAway`, `roundTowardZero` 및 함수의 (유효한) 정의역 안에 있는 모든 `x`에 대해 `f(-x)`는 `-f(x)`이다. `atan2`와 `atan2pi` 함수는 첫 번째 인수에 대해 홀함수이다.

4 `<math.h>` 함수들의 특수한 경우는 IEC 60559에 의해 직접 또는 간접적으로 다뤄진다. IEC 60559가 직접 규정하는 함수들은 F.3에 식별되어 있다. `<math.h>`의 다른 함수들은 무한대, NaN, signed zero, subnormal, 그리고(`FENV_ACCESS` pragma 상태가 `"on"`인 경우) 부동소수점 상태 플래그를 IEC 60559 연산과 일관된 방식으로 처리한다.

5 식 `math_errhandling & MATH_ERREXCEPT`는 0이 아닌 값으로 평가되어야 한다.

6 IEC 60559의 연산에 대응되는 함수들(F.3)은 반올림 동작과 부동소수점 예외를 포함해 IEC 60559에 의해 완전히 규정된다.

7 "invalid"와 "divide-by-zero" 부동소수점 예외는 이 부속서의 뒤이은 세부절들에서 규정한 대로 발생한다.

8 "overflow" 부동소수점 예외는, 유한 값이지만 크기가 너무 큰 값을 대신하여 무한대가 반환되거나, 또는 반올림 방향 때문에 최대 크기의 유한 수가 반환될 때마다 발생한다.

9 "underflow" 부동소수점 예외는 계산된 결과가 tiny451)이고 반환된 결과가 부정확할 때마다 발생한다.

10 F.3의 "Operation binding" 표에 없는 라이브러리 함수들이 "inexact" 부동소수점 예외를 발생시키는지, 또는 언제 발생시키는지는 달리 명시하지 않는 한 unspecified이다.

11 F.3의 "Operation binding" 표에 없는 라이브러리 함수들이 가짜(spurious) "underflow" 부동소수점 예외를 발생시키는지, 또는 언제 발생시키는지는 이 부속서가 규정하지 않는다.452)

12 F.8.6에서 암시하듯이, 라이브러리 함수들은 가짜 "invalid", "overflow", "divide-by-zero" 부동소수점 예외를(사용자가 감지할 수 있는 방식으로) 발생시키지 않는다.

13 F.3의 "Operation binding" 표에 없는 함수들이 반올림 방향 모드를 따르는지는, 달리 명시하지 않는 한 implementation-defined이다.

14 NaN 인수를 가진 함수들은 달리 명시하지 않는 한 NaN 결과를 반환하고 부동소수점 예외를 발생시키지 않는다.

15 다음 세부절의 규정은 `<math.h>`의 정의에 덧붙여 적용된다. 함수군에 대해서는 대표 함수 하나만 보여 주더라도 규정은 그 함수군 전체에 적용된다. 달리 규정하지 않는 한, 인수와 결과 양쪽에 기호 `±`가 나타나는 경우 결과는 인수와 같은 부호를 가진다.

Recommended practice

16 IEC 60559는 F.3의 IEC 60559 권장 연산 표에 있는 연산들에 대해 올바른 반올림을 규정하며, 그로써 대칭성, 단조성, 주기성과 같은 유용한 수학적 성질을 보존한다. (잠재적으로) 예약된 `cr_` 접두 이름(7.33.8)을 가진 대응 함수들도 마찬가지다. 그러나 표의 C 함수들에는 올바른 반올림이 요구되지 않지만, 구현은 여전히 가능한 한 많은 유용한 수학적 성질을 보존해야 한다.

17 하나 이상의 NaN 인수를 가진 함수가 NaN 결과를 반환한다면, 그 결과는 부호를 제외하면(필요한 형 변환 후) NaN 인수들 중 하나와 같은 것이 바람직하다.

#### F.10.1 Trigonometric functions

##### F.10.1.1 The acos functions

1

- `acos(1)`은 `+0`을 반환한다.
- `|x| > 1`일 때 `acos(x)`는 NaN을 반환하고 "invalid" 부동소수점 예외를 발생시킨다.

##### F.10.1.2 The asin functions

1

- `asin(±0)`은 `±0`을 반환한다.
- `|x| > 1`일 때 `asin(x)`는 NaN을 반환하고 "invalid" 부동소수점 예외를 발생시킨다.

##### F.10.1.3 The atan functions

1

- `atan(±0)`은 `±0`을 반환한다.
- `atan(±∞)`는 `±pi/2`를 반환한다.

##### F.10.1.4 The atan2 functions

1

- `atan2(±0, -0)`은 `±pi`를 반환한다.453)
- `atan2(±0, +0)`은 `±0`을 반환한다.
- `atan2(±0, x)`는 `x < 0`이면 `±pi`를 반환한다.
- `atan2(±0, x)`는 `x > 0`이면 `±0`을 반환한다.
- `atan2(y, ±0)`는 `y < 0`이면 `-pi/2`를 반환한다.
- `atan2(y, ±0)`는 `y > 0`이면 `+pi/2`를 반환한다.
- `atan2(±y, -∞)`는 유한한 `y > 0`에 대해 `±pi`를 반환한다.
- `atan2(±y, +∞)`는 유한한 `y > 0`에 대해 `±0`을 반환한다.
- `atan2(±∞, x)`는 유한한 `x`에 대해 `±pi/2`를 반환한다.
- `atan2(±∞, -∞)`는 `±3pi/4`를 반환한다.
- `atan2(±∞, +∞)`는 `±pi/4`를 반환한다.

##### F.10.1.5 The cos functions

1

- `cos(±0)`은 `1`을 반환한다.
- `cos(±∞)`는 NaN을 반환하고 "invalid" 부동소수점 예외를 발생시킨다.

##### F.10.1.6 The sin functions

1

- `sin(±0)`은 `±0`을 반환한다.
- `sin(±∞)`는 NaN을 반환하고 "invalid" 부동소수점 예외를 발생시킨다.

##### F.10.1.7 The tan functions

1

- `tan(±0)`은 `±0`을 반환한다.
- `tan(±∞)`는 NaN을 반환하고 "invalid" 부동소수점 예외를 발생시킨다.

##### F.10.1.8 The acospi functions

1

- `acospi(+1)`은 `+0`을 반환한다.
- `|x| > 1`일 때 `acospi(x)`는 NaN을 반환하고 "invalid" 부동소수점 예외를 발생시킨다.

##### F.10.1.9 The asinpi functions

1

- `asinpi(±0)`은 `±0`을 반환한다.
- `|x| > 1`일 때 `asinpi(x)`는 NaN을 반환하고 "invalid" 부동소수점 예외를 발생시킨다.

##### F.10.1.10 The atanpi functions

1

- `atanpi(±0)`은 `±0`을 반환한다.
- `atanpi(±∞)`는 `±1/2`를 반환한다.

##### F.10.1.11 The atan2pi functions

1

- `atan2pi(±0, -0)`은 `±1`을 반환한다.454)
- `atan2pi(±0, +0)`은 `±0`을 반환한다.
- `atan2pi(±0, x)`는 `x < 0`이면 `±1`을 반환한다.
- `atan2pi(±0, x)`는 `x > 0`이면 `±0`을 반환한다.
- `atan2pi(y, ±0)`는 `y < 0`이면 `-1/2`를 반환한다.
- `atan2pi(y, ±0)`는 `y > 0`이면 `+1/2`를 반환한다.
- `atan2pi(±y, -∞)`는 유한한 `y > 0`에 대해 `±1`을 반환한다.
- `atan2pi(±y, +∞)`는 유한한 `y > 0`에 대해 `±0`을 반환한다.
- `atan2pi(±∞, x)`는 유한한 `x`에 대해 `±1/2`를 반환한다.
- `atan2pi(±∞, -∞)`는 `±3/4`를 반환한다.
- `atan2pi(±∞, +∞)`는 `±1/4`를 반환한다.

##### F.10.1.12 The cospi functions

1

- `cospi(±0)`은 `1`을 반환한다.
- 정수 `n`에 대해 `cospi(n + 1/2)`는 `+0`을 반환한다.
- `cospi(±∞)`는 NaN을 반환하고 "invalid" 부동소수점 예외를 발생시킨다.

##### F.10.1.13 The sinpi functions

1

- `sinpi(±0)`은 `±0`을 반환한다.
- 양의 정수 `n`에 대해 `sinpi(±n)`은 `±0`을 반환한다.
- `sinpi(±∞)`는 NaN을 반환하고 "invalid" 부동소수점 예외를 발생시킨다.

435) `__STDC_IEC_60559_BFP__`와 `__STDC_IEC_559__` 어느 것도 정의하지 않는 구현은 이 규정에 적합할 필요가 없다. 새 코드에서는 이 부속서 적합성을 검사하기 위해 폐기 예정 매크로 `__STDC_IEC_559__`를 사용하지 않는 것이 좋다.

436) IEC 60559 `binary64-extended` 형식에는 흔히 쓰이는 80비트 IEC 60559 형식이 포함된다.

437) 비 IEC 60559 `long double` 형은 그 값 집합이 모든 `double` 값을 포함하므로, 무한대와 NaN을 제공해야 한다.

438) IEC 60559 산술 연산이 만들어 내는 NaN은 항상 quiet NaN이므로, 산술의 닫힘성에는 quiet NaN(과 무한대)만으로 충분하다.

439) 원본과 대상 형식이 같을 때 `convertFormat` 연산은 `copy` 연산과 다르다. `convertFormat` 연산은 signaling NaN 입력에 대해 "invalid" 부동소수점 예외를 발생시키고, non-canonical 인코딩을 전파하지 않는다.

440) IEC 60559는 암묵적 부동소수점-정수 변환이 범위 안의 비정수 값에 대해 "inexact" 부동소수점 예외를 발생시키도록 권장한다. 이 차이가 중요한 경우, 라이브러리 함수를 사용해서 그런 변환을 "inexact" 예외를 발생시키거나 발생시키지 않는 방식으로 수행할 수 있다. `<math.h>`의 `fromfp`, `ufromfp`, `fromfpx`, `ufromfpx`, `rint`, `lrint`, `llrint`, `nearbyint`를 보라.

441) 중간 변환은 첫 `CR_DECIMAL_DIG`자리 이후의 모든 입력 숫자가 `0`인 경우에만 정확하다.

442) 대입은 여분의 범위와 정밀도를 제거한다.

443) 동적 반올림 정밀도 모드와 trap enablement 모드는 그런 확장의 예이다.

444) `FENV_ACCESS` pragma의 상태가 `"off"`이면, 구현은 동적 부동소수점 제어 모드가 기본값이고 부동소수점 상태 플래그는 검사되지 않는다고 자유롭게 가정할 수 있으며, 그 결과 특정 최적화가 가능해진다(F.9 참조).

445) 부동 상수는 번역 시점에 적절한 내부 표현으로 변환되므로, 그 변환은 상수 또는 기본 반올림 모드를 따르며 실행 시점 부동소수점 예외를 발생시키지 않는다(`FENV_ACCESS` pragma의 상태가 `"on"`인 경우에도 마찬가지다). 예를 들어 `strtod` 같은 라이브러리 함수는 숫자 문자열의 실행 시점 변환을 제공한다.

446) `FENV_ACCESS` pragma의 상태가 `"on"`이면 `1.0/3.0` 같은 부정확한 식의 결과는 실행 시점에 설정된 반올림 모드의 영향을 받으며, `0.0/0.0`이나 `1.0/0.0` 같은 식은 실행 시점 부동소수점 예외를 발생시킨다. 프로그래머는 예를 들어 `const static double one_third = 1.0/3.0;`와 같은 정적 초기화를 통해 번역 시점 평가의 효율을 얻을 수 있다.

447) `float_t`와 `double_t` 변수를 사용하면 번역 시점 계산이 일어날 가능성이 높아진다. 예를 들어 자동 초기화 `double_t x = 1.1e75;`는 식 평가 방식과 무관하게 번역 시점에 수행될 수 있다.

448) 구현은 산술 연산자를 제거하는 이러한 변환 및 기타 변환들을 무효화하는 비필수 기능을 가질 수 있다. 예로는 signaling NaN에 대한 엄격한 지원(선택 기능)과 alternate exception handling(이 규정에 포함되지 않음)이 있다.

449) IEC 60559는 특정 불연속점들에 걸쳐 수학적 항등식을 보존하기 위해 signed zero를 규정한다. 예로 `1/(1/±∞)`는 `±∞`이고, 복소수 `z`에 대해 `conj(csqrt(z))`는 `csqrt(conj(z))`이다.

450) `0-0`은 반올림 방향이 아래쪽일 때에만 `+0` 대신 `-0`을 만든다.

451) tiny는 일반적으로 subnormal 범위의 크기를 가짐을 뜻한다. tininess를 검출하는 세부사항은 IEC 60559를 보라.

452) 의도는, 가짜 "underflow"와 "inexact" 부동소수점 예외는 그것들을 피하는 비용이 지나치게 큰 경우에만 발생시키는 것이다. 7.12.1은 `math_errhandling & MATH_ERREXCEPT`가 0이 아니면 underflow range error가 발생하는 경우가 아니고서는 "underflow" 부동소수점 예외를 발생시키지 않아야 한다고 규정한다.

453) `atan2(0, 0)`은 "invalid" 부동소수점 예외를 발생시키지 않으며, `atan2(y, 0)`도 "divide-by-zero" 부동소수점 예외를 발생시키지 않는다.

454) `atan2pi(0, 0)`은 "invalid" 부동소수점 예외를 발생시키지 않으며, `atan2pi(y, 0)`도 "divide-by-zero" 부동소수점 예외를 발생시키지 않는다.
