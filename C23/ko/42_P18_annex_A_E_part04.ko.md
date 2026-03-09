# ISO/IEC 9899:2023 (N3054) 번역

원본: `C23/splits/out_offset19/42_P18_annex_A_E_part04.pdf`  
범위: Annex D ~ Annex E.9

## Annex D

(informative)

## 식별자를 위한 universal character name

1 이 세부절은 UAX #31("Unicode Identifier and Pattern Syntax")의 요구사항을 C에 적용할 때 어떤 선택을 했는지, 그리고 그 요구사항이 C에 어떻게 적용되거나 적용되지 않는지를 설명한다. UAX #31에 대해 C는 "Default Identifiers"(D.1)와 "Equivalent Normalized Identifiers"(D.4) 요구사항을 충족함으로써 적합하다. 아래에 나열된 다른 요구사항들은 선택하지 않은 대안이거나 C에는 적용되지 않는다.

### D.1 Default Identifiers

1 UAX #31은 Unicode Character Database인 UAX #44의 속성에 기반한 식별자의 기본 구문을 지정한다. 일반 구문은 다음과 같다.

```text
<Identifier> := <Start> <Continue>* (<Medial> <Continue>+)*
```

여기서 `<Start>`는 `XID_Start` 속성을 가지며, `<Continue>`는 `XID_Continue` 속성을 가지고, `<Medial>`은 continue 문자들 사이에 허용되는 문자 목록이다. C에서는 허용되는 Start 문자 집합에 문자 `U+005F`, LOW LINE, 즉 `_`를 추가하고, Medial 집합은 비어 있으며, Continue 문자는 변경하지 않는다. UAX #31에서 사용하는 문법으로 쓰면 다음과 같다.

```text
<Identifier> := <Start> <Continue>*
<Start> := XID_Start + U+005F
<Continue> := <Start> + XID_Continue
```

이는 C 문법(6.4.2.1)에서 설명되며, 거기서는 `identifier`가 `identifier-start` 또는 `identifier` 다음에 오는 `identifier-continue`로 구성된다.

#### D.1.1 Restricted Format Characters

1 UAX #31의 구현이 `ZERO WIDTH JOINER` 또는 `ZERO WIDTH NON-JOINER` 같은 format character를 허용하려면, 이를 허용하는 profile을 정의하거나 어떤 조합이 허용되는지를 정확히 기술해야 한다.

2 C는 식별자 안에 format character를 허용하지 않으므로, 이 요구사항은 적용되지 않는다.

#### D.1.2 Stable Identifiers

1 UAX #31의 구현은 식별자가 Unicode Standard의 버전을 가로질러 안정적임을 보장하도록 선택할 수 있다. 한 문자열이 어떤 시점에 식별자 자격을 갖추면, 이후의 모든 버전에서도 계속 그러하다는 뜻이다.

2 C는 이런 보장을 하지 않는다. 다만 UAX #31이 `XID_Start`와 `XID_Continue` 속성의 안정성을 보장하는 범위까지는 예외다.

### D.2 Immutable Identifiers

1 구현은 식별자에 허용되는 code point 집합을 영구적으로 고정함으로써, 식별자 집합이 결코 바뀌지 않음을 보장하도록 선택할 수 있다.

2 C는 이런 보장을 하도록 선택하지 않는다. Unicode에 새로운 script가 추가되면, 그 script에 속한 추가 문자들이 식별자에서 사용 가능해질 수 있다.

### D.3 `Pattern_White_Space`와 `Pattern_Syntax` 문자

1 UAX #31은 정규식이나 숫자 형식처럼 문자 패턴을 사용하거나 해석하는 언어가, Unicode 속성으로 그 구문을 어떻게 기술할 수 있는지 설명한다.

2 C는 언어 자체의 일부로 이를 다루지 않고, 그런 패턴 사용은 라이브러리 구성요소에 맡긴다. 따라서 이 요구사항은 C에 적용되지 않는다.

### D.4 Equivalent Normalized Identifiers

1 UAX #31은 구현이 식별자를 어떻게 비교하고 어떤 경우 동등하다고 간주하는지를 기술할 것을 요구한다.

2 C는 식별자가 Normalization Form C여야 한다고 요구하므로, NFC 아래에서 동일하게 비교되는 식별자는 동등하다. 이는 6.4.2에서 설명한다.

### D.5 Equivalent Case-Insensitive Identifiers

1 C는 식별자 비교에서 대소문자를 구별하며, 어떤 case folding도 수행하지 않는다. 따라서 이 요구사항은 C에 적용되지 않는다.

### D.6 Filtered Normalized Identifiers

1 정규화에서 제외되는 문자가 있다면, UAX #31은 그 제외 사항을 정확히 명세할 것을 요구한다.

2 C는 그런 제외를 두지 않는다.

### D.7 Filtered Case-Insensitive Identifiers

1 C 식별자는 대소문자를 구별하므로, 이 요구사항은 적용되지 않는다.

### D.8 Hashtag Identifiers

1 C에는 hashtag가 없으므로, 이 요구사항은 적용되지 않는다.

## Annex E

(informative)

## 구현 한계

1 헤더 `<limits.h>`의 내용은 아래와 같다. 이 값들은 모두 조건부 식 포함 전처리 지시문에서 사용하기에 적합한 상수 식이어야 한다. 각 구성요소는 5.2.4.2.1에서 더 설명한다.

2 다음 매크로들에 대해서는, 제시된 최솟값을 implementation-defined 값으로 대체해야 한다.

```text
#define BOOL_WIDTH 1
#define CHAR_BIT 8
#define USHRT_WIDTH 16
#define UINT_WIDTH 16
#define ULONG_WIDTH 32
#define ULLONG_WIDTH 64
#define BITINT_MAXWIDTH ULLONG_WIDTH // 최소한 unsigned long long만큼 커야 함
#define MB_LEN_MAX 1
```

3 다음 매크로들에 대해서는, 제시된 최소 크기값을 위 매크로들로부터 유도되는 같은 부호의 implementation-defined 크기값으로 대체해야 한다.434)

```text
#define BOOL_MAX 1 // 2^BOOL_WIDTH - 1
#define CHAR_MAX UCHAR_MAX or SCHAR_MAX
#define CHAR_MIN 0 or SCHAR_MIN
#define CHAR_WIDTH 8 // CHAR_BIT
#define INT_MAX +32767 // 2^(INT_WIDTH - 1) - 1
#define INT_MIN -32768 // -2^(INT_WIDTH - 1)
#define INT_WIDTH 16 // UINT_WIDTH
#define LONG_MAX +2147483647 // 2^(LONG_WIDTH - 1) - 1
#define LONG_MIN -2147483648 // -2^(LONG_WIDTH - 1)
#define LONG_WIDTH 32 // ULONG_WIDTH
#define LLONG_MAX +9223372036854775807 // 2^(LLONG_WIDTH - 1) - 1
#define LLONG_MIN -9223372036854775808 // -2^(LLONG_WIDTH - 1)
#define LLONG_WIDTH 64 // ULLONG_WIDTH
#define SCHAR_MAX +127 // 2^(SCHAR_WIDTH - 1) - 1
#define SCHAR_MIN -128 // -2^(SCHAR_WIDTH - 1)
#define SCHAR_WIDTH 8 // CHAR_BIT
#define SHRT_MAX +32767 // 2^(SHRT_WIDTH - 1) - 1
#define SHRT_MIN -32768 // -2^(SHRT_WIDTH - 1)
#define UCHAR_MAX 255 // 2^UCHAR_WIDTH - 1
#define UCHAR_WIDTH 8 // CHAR_BIT
#define USHRT_MAX 65535 // 2^USHRT_WIDTH - 1
#define UINT_MAX 65535 // 2^UINT_WIDTH - 1
#define ULONG_MAX 4294967295 // 2^ULONG_WIDTH - 1
#define ULLONG_MAX 18446744073709551615 // 2^ULLONG_WIDTH - 1
```

4 헤더 `<float.h>`의 내용은 아래와 같다. `FLT_ROUNDS`를 제외한 모든 정수 값은 `#if` 전처리 지시문에서 사용하기에 적합한 상수 식이어야 하며, 모든 부동소수점 값은 상수 식이어야 한다. 각 구성요소는 5.2.4.2.2와 5.2.4.2.3에서 더 설명한다.

5 다음 목록의 값들은 implementation-defined 식으로 대체해야 한다.

```text
#define FLT_EVAL_METHOD
#define FLT_ROUNDS
#ifdef __STDC_IEC_60559_DFP__
#define DEC_EVAL_METHOD
#endif
```

434) 부호 있는 정수형의 최솟값에 대해서는, 같은 형의 십진 정수 리터럴 앞에 마이너스 부호를 붙인 형태로 구성된 식이 존재하지 않는다. 표에 있는 수치는 값의 크기를 가리키기 위한 것일 뿐이며, 이 매크로들에 사용할 수 있는 적절한 식을 나타내는 것은 아니다.

6 다음 목록의 값들은, 제시된 값 이상인 절대값을 가지며 같은 부호를 갖는 implementation-defined 상수 식으로 대체해야 한다.

```text
#define DBL_DECIMAL_DIG 10
#define DBL_DIG 10
#define DBL_MANT_DIG
#define DBL_MAX_10_EXP +37
#define DBL_MAX_EXP
#define DBL_MIN_10_EXP -37
#define DBL_MIN_EXP
#define DECIMAL_DIG 10
#define FLT_DECIMAL_DIG 6
#define FLT_DIG 6
#define FLT_MANT_DIG
#define FLT_MAX_10_EXP +37
#define FLT_MAX_EXP
#define FLT_MIN_10_EXP -37
#define FLT_MIN_EXP
#define FLT_RADIX 2
#define LDBL_DECIMAL_DIG 10
#define LDBL_DIG 10
#define LDBL_MANT_DIG
#define LDBL_MAX_10_EXP +37
#define LDBL_MAX_EXP
#define LDBL_MIN_10_EXP -37
#define LDBL_MIN_EXP
```

7 다음 목록의 값들은, 제시된 값 이상인 값을 갖는 implementation-defined 상수 식으로 대체해야 한다.

```text
#define DBL_MAX 1E+37
#define DBL_NORM_MAX 1E+37
#define FLT_MAX 1E+37
#define FLT_NORM_MAX 1E+37
#define LDBL_MAX 1E+37
#define LDBL_NORM_MAX 1E+37
```

8 다음 목록의 값들은, 제시된 값 이하의 양수 값을 갖는 implementation-defined 상수 식으로 대체해야 한다.

```text
#define DBL_EPSILON 1E-9
#define DBL_MIN 1E-37
#define FLT_EPSILON 1E-5
#define FLT_MIN 1E-37
#define LDBL_EPSILON 1E-9
#define LDBL_MIN 1E-37
```

9 구현이 decimal floating type을 지원한다면, 다음 매크로들은 그 형들의 매개변수를 정확한 값으로 제공한다.

```text
#ifdef __STDC_IEC_60559_DFP__
#define DEC32_EPSILON 1E-6DF
#define DEC32_MANT_DIG 7
#define DEC32_MAX 9.999999E96DF
#define DEC32_MAX_EXP 97
#define DEC32_MIN 1E-95DF
#define DEC32_MIN_EXP -94
#define DEC32_TRUE_MIN 0.000001E-95DF
#define DEC64_EPSILON 1E-15DD
#define DEC64_MANT_DIG 16
#define DEC64_MAX 9.999999999999999E384DD
#define DEC64_MAX_EXP 385
#define DEC64_MIN 1E-383DD
#define DEC64_MIN_EXP -382
#define DEC64_TRUE_MIN 0.000000000000001E-383DD
#define DEC128_EPSILON 1E-33DL
#define DEC128_MANT_DIG 34
#define DEC128_MAX 9.999999999999999999999999999999999E6144DL
#define DEC128_MAX_EXP 6145
#define DEC128_MIN 1E-6143DL
#define DEC128_MIN_EXP -6142
#define DEC128_TRUE_MIN 0.000000000000000000000000000000001E-6143DL
#endif
```
