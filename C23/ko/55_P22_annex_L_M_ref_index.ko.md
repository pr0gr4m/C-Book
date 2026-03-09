# ISO/IEC 9899:2023 (N3054) 번역

원본: `C23/splits/out_offset19/55_P22_annex_L_M_ref_index.pdf`  
범위: Annex L ~ Index(추출본 기준 말미까지)

## Annex L

(normative)

## Analyzability

### L.1 Scope

1 이 annex는 C 프로그램의 analyzability를 돕는 선택적 동작을 규정한다.

2 `__STDC_ANALYZABLE__`를 정의하는 구현은 이 annex의 규정에 부합해야 한다.544)

### L.2 Definitions

#### L.2.1

1 out-of-bounds store

주어진 계산 상태에 대해 실행 시간에, 이 문서가 허용하는 경계 밖에 놓인 하나 이상의 바이트를 변경하게 되는(또는 `volatile`로 선언된 object의 경우 fetch하게 되는) (시도된) access(3.1).

#### L.2.2

1 bounded undefined behavior

out-of-bounds store를 수행하지 않는 undefined behavior(3.4.3).

2 NOTE 1 entry에 대한 주: 이 동작은 trap을 수행할 수 있다.

3 NOTE 2 entry에 대한 주: 생성되는 값은 unspecified value일 수 있으며, 기록되는 object의 representation은 indeterminate가 될 수 있다.

#### L.2.3

1 critical undefined behavior

bounded undefined behavior가 아닌 undefined behavior.

2 NOTE 1 entry에 대한 주: 이 동작은 out-of-bounds store를 수행하거나 trap을 수행할 수 있다.

### L.3 Requirements

1 프로그램이 trap(3.19.5)을 수행하면, 구현은 runtime-constraint handler를 호출할 수 있다. 그런 의미론은 implementation-defined이다.

2 모든 undefined behavior는 bounded undefined behavior로 제한되어야 한다. 다만 다음 경우들은 critical undefined behavior가 되는 것이 허용된다.

- object가 자신의 수명 바깥에서 참조되는 경우(6.2.4)
- 서로 incompatible한 두 declaration을 가진 object에 store가 수행되는 경우(6.2.7)
- 참조된 형과 compatible하지 않은 형의 함수를 호출하는 데 pointer가 사용되는 경우(6.2.7, 6.3.2.3, 6.5.2.2)
- lvalue가 평가될 때 object를 지정하지 않는 경우(6.3.2.1)
- 프로그램이 string literal을 수정하려고 시도하는 경우(6.4.5)
- 단항 `*` 연산자의 피연산자가 invalid value를 가지는 경우(6.5.3.2)
- 배열 object 내부 또는 배열 object 바로 뒤를 가리키는 pointer와 정수형의 덧셈 또는 뺄셈이 배열 object 바로 뒤를 가리키는 결과를 만들고, 그 결과가 평가되는 단항 `*` 연산자의 피연산자로 사용되는 경우(6.5.6)
- `const` 한정 형으로 정의된 object를 non-const-qualified 형의 lvalue를 통해 수정하려는 시도가 이루어지는 경우(6.7.3)
- 표준 라이브러리에서 정의된 함수 또는 매크로에 대한 인수가 invalid value를 가지거나, 가변 인수 개수를 가지는 함수가 기대하지 않는 형을 가지는 경우(7.1.4)
- `longjmp` 함수가, 동일한 프로그램 실행에서 해당 `jmp_buf` 인수에 대응하는 가장 최근의 `setjmp` 매크로 호출이 존재하지 않거나, 다른 실행 thread에서의 호출이거나, 그 호출을 포함하던 함수가 그 사이 실행을 종료했거나, variably modified type을 가진 identifier의 scope 안에서의 호출이었고 실행이 그 사이 그 scope를 벗어난 경우의 `jmp_buf` 인수와 함께 호출되는 경우(7.13.2.1)
- `free` 또는 `realloc` 함수 호출로 해제된 공간을 참조하는 pointer의 값이 사용되는 경우(7.24.3)
- string 또는 wide string utility function이 object 끝을 넘어 배열에 접근하는 경우(7.26.1, 7.31.4)

## Annex M

(informative)

## Change History

### M.1 Fifth Edition

1 이 제5판(`__STDC_VERSION__ 202311L`)의 주요 변경 사항은 다음과 같다.

- `bool`, `static_assert`, `true`, `false`, `thread_local` 등 새로운 keyword를 추가했고, 구현이 기존 철자 형태(앞에 underscore와 대문자가 붙는 형태)에 대한 매크로를 제공할 수 있도록 했으며, 프로그램의 전환을 쉽게 하기 위해 기존/신규 keyword를 매크로로 정의하는 것도 허용했다.
- 정수 폭 제약과 오래된 부호 표현(이른바 "1’s complement", "sign-magnitude")을 제거했다.
- 인수 하나짜리 `static_assert`를 추가했다.
- identifier list를 사용하는 함수 정의 지원을 제거했다.
- 매개변수 목록이 비어 있는 함수 선언은 매개변수로 `void` 하나만 있는 목록과 동일하게 취급하도록 의무화했다.
- ISO/IEC 9945(POSIX)와 조화:
- `strftime`에 월 이름 확장 형식을 추가
- 함수 `gmtime_r`, `localtime_r`, `memccpy`, `strdup`, `strndup`을 통합
- 부동소수점 표준 IEC 60559와 조화:
- binary floating-point technical specification TS 18661-1 통합
- decimal floating-point technical specification TS 18661-2 통합
- mathematical functions technical specification TS 18661-4a 통합
- `DECIMAL_DIG` 매크로를 obsolescent로 만들었다.
- 변경이 있었던 라이브러리 헤더에 version test macro를 추가하여, 업그레이드와 portability를 `__STDC_VERSION__` 매크로와 함께 돕도록 했다.
- label을 declaration 앞과 compound statement 끝에 둘 수 있도록 허용했다.
- attributes 기능을 추가했고, 여기에는 다음 attribute가 포함된다.
- `deprecated`: 향후 사용이 권장되지 않는 entity 표시
- `fallthrough`: switch나 label에서의 fall-through가 실수 아닌 의도임을 명시
- `maybe_unused`: 사용되지 않을 수도 있는 entity 표시
- `nodiscard`: 사용 시 값이 어떤 방식으로든 처리되어야 함을 표시
- `reproducible`: 같은 입력이면 예측 가능한 출력을 만들지만 호출 순서는 여전히 중요할 수 있는 함수형 표시
- `unsequenced`: 항상 예측 가능한 출력을 만들고 다른 데이터 의존성이 없는 함수형 표시
- `noreturn`: 함수가 절대 반환하지 않음을 표시
- `u8` string prefix에 맞춰 `u8` character prefix를 추가했다.
- 모든 `u8`, `u`, `U` 문자열이 각각 ISO/IEC 10646에서 정의한 UTF-8, UTF-16, UTF-32가 되도록 의무화했다.
- 문자열과 문자에 대해 literal, wide literal, UTF-8 literal, UTF-16 literal, UTF-32 literal encoding을 분리했고, 이제 이들에 대해 특히 execution encoding과 wide execution encoding 같은 순수 execution 기반 버전도 갖는다.
- `<uchar.h>`에 빠져 있던 `mbrtoc8`, `c8rtomb` 함수를 추가했다.
- compound literal에도 storage-class specifier를 형의 일부로 포함하여 compound literal의 lifetime을 바꾸거나(그리고 경우에 따라 constant expression으로 만들거나) 할 수 있게 했다.
- object definition용 `constexpr` specifier를 추가했고, `constexpr` storage-class specifier와 함께 constant expression으로 인정되는 범위를 개선했다.
- 식의 형을 추론하기 위한 `typeof`, `typeof_unqual` 연산을 추가했다.
- tag compatibility 규칙을 개선하여 더 많은 형이 다른 형과 compatible할 수 있게 했다.
- `_BitInt` bit-precise integer type을 추가했다.
- underlying type이 없는 enumeration 처리 규칙을 개선했고, 특히 고정 underlying type이 없는 enumeration이 `int`보다 더 큰 범위의 value representation을 가질 수 있도록 했다.
- enumeration에 고정 underlying type을 지정하는 새로운 colon-delimited type specifier를 추가했다. 이 형식은 구현의 정의에 따라 구조체/공용체 및 bit-field 안에서 padding, alignment, size 규칙을 그 고정 underlying type의 규칙에 맞춰 따른다.
- `<stdbit.h>`라는 새 헤더와, 많은 구현의 효율적인 bit/byte 기능에 portable하게 접근할 수 있는 bit/byte 처리 유틸리티 모음을 추가했다.
- 기존 함수들이 함수에 전달된 형의 const 성질을 보존하도록 수정했다.
- 새 전처리 지시자 `#embed`로 binary data를 가능한 한 충실하게 삽입하는 기능을 추가했다.
- `void`에 대한 pointer와 동일한 잘 정의된 underlying representation을 갖는 `nullptr` 상수와 `nullptr_t` 형을 추가했다.
- `__VA_OPT__` 지정자를 추가하고, macro invocation과 인수 처리에 대한 설명을 명확히 했다.
- variably-modified type 지원을 의무화했다(단, variable-length array 자체까지 의무화한 것은 아님).
- 함수의 parameter list에서 앞선 매개변수 없이도 ellipsis를 둘 수 있게 했고, `va_start`는 더 이상 그런 인수를 필요로 하지 않는다.
- Unicode Standard Annex UAX #31을 따르는 Unicode identifier를 허용했다.
- 민감한 정보를 접근 불가능하게 만들기 위한 `memset_explicit` 함수를 추가했다.
- 일부 형 정의(예: `int128_t` 같은 exact-width integer type), bit-precise integer type, extended integer type은 각각 signed/unsigned integer type에 대해 `intmax_t`, `uintmax_t`의 일반 경계를 넘을 수 있게 했다.
- 이 문서에서의 함수, 매크로, 변수 이름은, 명확히 한 경우에 한해 reserved rather than reserved potentially로 하여, 기존 또는 앞으로 작성될 프로그램이 쓰는 많은 identifier에 대해 undefined behavior를 피할 수 있게 했다.
- `call_once` 지원을 의무화했다.
- `ptrdiff_t`가 최소 17비트 폭의 정수형이어야 한다는 요구 대신, 최소 16비트 정수형이면 되도록 허용했다.
- inclusion 가능한 헤더인지 검사하는 조건부 포함 식 전처리 기능 `__has_include`를 추가했다.
- `_Imaginary_I`, `_Complex_I` 매크로의 type qualifier를 변경했다.
- source/execution character set에 `@`, `$`, 백틱(`\``)을 추가했다.
- type inference를 사용하는 단일 object definition에 대해 `auto` type specifier를 강화했다.
- `#elifdef`, `#elifndef` 조건부 포함 전처리 지시자를 추가했다.
- `#warning` 전처리 지시자를 추가했다.
- binary integer literal과 binary integer number의 입출력용 서식을 추가했다.
- `'`(single quotation mark) digit separator를 추가했다.
- wide/narrow string literal 혼합 연결에 대한 조건부 지원을 제거했다.
- `<time.h>`에 추가 time base와 `timespec_getres`를 추가했다.
- `realloc`의 zero-sized reallocation은 undefined behavior가 되었다.
- 실행 중 도달하면 undefined behavior가 되는 `unreachable` 기능을 추가했다.

### M.2 Fourth Edition

1 제4판(`__STDC_VERSION__ 201710L`)에는 주요 변경 사항이 없었고, 기술적 수정과 명확화만 있었다.

### M.3 Third Edition

1 제3판(`__STDC_VERSION__ 201112L`)의 주요 변경 사항은 다음과 같다.

- conditional(optional) 기능들(이전에는 필수였던 일부 포함)
- 다중 실행 thread 지원: 개선된 memory sequencing model, atomic object, thread storage 포함(`<stdatomic.h>`, `<threads.h>`)
- 추가 부동소수점 특성 매크로(`<float.h>`)
- object alignment 질의 및 지정(`<stdalign.h>`, `<stdlib.h>`)
- Unicode 문자와 문자열(`<uchar.h>`) (원래 ISO/IEC TR 19769:2004에 규정)
- type-generic expression
- static assertion
- anonymous structure와 union
- no-return function
- complex number 생성 매크로(`<complex.h>`)
- exclusive access로 파일 여는 기능 지원
- `gets` 함수 제거(`<stdio.h>`)
- `aligned_alloc`, `at_quick_exit`, `quick_exit` 함수 추가(`<stdlib.h>`)
- bounds-checking interface에 대한 (조건부) 지원(원래 ISO/IEC TR 24731-1:2007에 규정)
- analyzability에 대한 (조건부) 지원

### M.4 Second Edition

1 제2판(`__STDC_VERSION__ 199901L`)의 주요 변경 사항은 다음과 같다.

- digraph와 `<iso646.h>`를 통한 제한된 문자 집합 지원(원래 ISO/IEC 9899:1990/Amd 1:1995에 규정)
- `<wchar.h>`, `<wctype.h>`의 wide character 라이브러리 지원(원래 ISO/IEC 9899:1990/Amd 1:1995에 규정)
- effective type을 통한 더 정확한 aliasing rule
- restricted pointer
- variable length array
- flexible array member
- parameter array declarator의 `static` 및 type qualifier
- `<complex.h>`의 complex(및 imaginary) 지원
- `<tgmath.h>`의 type-generic math macro
- `long long int` 형과 라이브러리 함수
- extended integer type
- translation limit 최소치 증가
- `<float.h>`의 추가 부동소수점 특성
- implicit `int` 제거
- 신뢰 가능한 정수 나눗셈
- universal character name(`\u`, `\U`)
- extended identifier
- hexadecimal floating constant와 `printf`/`scanf`의 `%a`, `%A` 변환 지정자
- compound literal
- designated initializer
- `//` 주석
- `<inttypes.h>`, `<stdint.h>`의 지정 폭 정수형과 대응 라이브러리 함수
- implicit function declaration 제거
- `intmax_t`/`uintmax_t` 기반 전처리기 산술
- declaration과 statement 혼합
- selection/iteration statement용 새로운 block scope
- 정수 상수 형 규칙
- integer promotion 규칙
- 가변 개수 인수 매크로(`__VA_ARGS__`)
- `<stdio.h>`, `<wchar.h>`의 `vscanf` 계열 함수
- `<math.h>`의 추가 수학 라이브러리 함수
- 수학 라이브러리 함수의 오류 조건 처리(`math_errhandling`)
- `<fenv.h>`의 부동소수점 environment 접근
- IEC 60559(IEC 559 또는 IEEE 754 arithmetic으로도 알려짐) 지원
- `enum` 선언에서 trailing comma 허용
- `printf`에서 `%lf` 변환 지정자 허용
- `inline` 함수
- `<stdio.h>`의 `snprintf` 계열 함수
- `<stdbool.h>`의 boolean 형
- idempotent type qualifier
- 빈 매크로 인수
- 새로운 structure type compatibility 규칙(tag compatibility)
- 추가 predefined macro name
- `_Pragma` 전처리 연산자
- 표준 pragma
- `__func__` predefined identifier
- `va_copy` 매크로
- 추가 `strftime` 변환 지정자
- LIA compatibility annex
- binary file 시작점에서 `ungetc` 사용을 deprecate
- aliased array parameter의 deprecation 제거
- 배열에서 pointer로의 변환이 lvalue에만 제한되지 않음
- aggregate 및 union initialization 제약 완화
- portable header name 제약 완화
- 값을 반환하는 함수에서 식 없는 `return`을 금지(그리고 그 반대도 동일)

### M.5 First Edition, Amendment 1

1 제1판 수정판(`__STDC_VERSION__ 199409L`)의 주요 변경 사항은 다음과 같다.

- predefined `__STDC_VERSION__` 매크로 추가
- digraph와 `<iso646.h>`를 통한 제한된 문자 집합 지원
- `<wchar.h>`, `<wctype.h>`의 wide character 라이브러리 지원

## Bibliography

[1] ISO/IEC 646:1991, Information technology — ISO 7-bit coded character set for information interchange.  
[2] ISO/IEC 9945-2:1993, Information technology — Portable Operating System Interface (POSIX) — Part 2: Shell and Utilities.  
[3] ISO/IEC TR 10176:2003, Information technology — Guidelines for the preparation of programming language standards.  
[4] ISO/IEC 10967-1:2012, Information technology — Language independent arithmetic — Part 1: Integer and floating point arithmetic.  
[5] ISO/IEC TR 19769:2004, Information technology — Programming languages, their environments and system software interfaces — Extensions for the programming language C to support new character data types.  
[6] ISO/IEC TR 24731-1:2007, Information technology — Programming languages, their environments and system software interfaces — Extensions to the C library — Part 1: Bounds-checking interfaces.  
[7] IEC 60559:1989, Binary floating-point arithmetic for microprocessor systems.  
[8] ISO/IEC 60559:2011, Floating-point arithmetic.  
[9] IEEE 754-1985 IEEE Standard for Binary Floating-Point Arithmetic.  
[10] IEEE 754-2019 IEEE Standard for Floating-Point Arithmetic.  
[11] ANSI/IEEE 854-1987, American National Standard for Radix-Independent Floating-Point Arithmetic.  
[12] ANSI X3/TR-1-82 (1982), American National Dictionary for Information Processing Systems, Information Processing Systems Technical Report.  
[13] "The C Reference Manual" by Dennis M. Ritchie, a version of which was published in The C Programming Language by Brian W. Kernighan and Dennis M. Ritchie, Prentice-Hall, Inc., (1978). Copyright owned by AT&T.  
[14] 1984 /usr/group Standard by the /usr/group Standards Committee, Santa Clara, California, USA, November 1984.  
[15] The Unicode Consortium. Unicode Standard Annex, UAX #31, Unicode Identifier and Pattern Syntax [online]. Edited by Mark Davis. Revision 33; issued for Unicode 13.0.0. 2020-02-13 [viewed 2020-05-27]. Available at https://www.unicode.org/reports/tr31/tr31-33.html.

## Index

추출본에 포함된 색인 항목은 다음과 같다.

```text
! (느낌표 punctuator), 68
! (논리 부정 연산자), 81
!= (부등 연산자), 86
!= (not-equal punctuator), 68
# (hash punctuator), 68
# preprocessing directive, 187
# punctuator, 163
## (hash-hash punctuator), 68
#define preprocessing directive, 179
#elif preprocessing directive, 167
#elifdef preprocessing directive, 168
#elifndef preprocessing directive, 168
#else preprocessing directive, 168
#embed preprocessing directive, 171
#endif preprocessing directive, 168
#error preprocessing directive, 8, 186
#if preprocessing directive, 167
#ifdef preprocessing directive, 168
#ifndef preprocessing directive, 168
#include preprocessing directive, 10, 170
#line preprocessing directive, 185
#pragma preprocessing directive, 186
#undef preprocessing directive, 183, 193
⌈x⌉, 7
⌊x⌋, 7
& (비트 AND 연산자), 87
&& (논리 AND 연산자), 16, 88
&= (비트 AND 대입 연산자), 92
' ' (space 문자), 10, 19, 51, 206, 208, 451
( (여는 괄호 punctuator), 68
() (cast 연산자), 82
() (함수 호출 연산자), 74
() (괄호 punctuator), 130, 154, 155
(){} (compound-literal 연산자), 78
) (닫는 괄호 punctuator), 68
* (asterisk punctuator), 68, 127, 128
* (indirection 연산자), 74, 80
* (곱셈 연산자), 83, 540
*= (asterisk-equal punctuator), 68
*= (곱셈 대입 연산자), 92
+ (덧셈 연산자), 74, 80, 84, 542
+ (plus punctuator), 68
+ (단항 plus 연산자), 81
+ format flag, 332, 416
++ (plus-plus punctuator), 68
++ (후위 증가 연산자), 48, 77
++ (전위 증가 연산자), 48, 80
+= (덧셈 대입 연산자), 92
+= (plus-equal punctuator), 68
, (comma 연산자), 16, 92
, (comma punctuator), 68, 73, 96, 102, 106, 113,
136
− (minus punctuator), 68
− (뺄셈 연산자), 84, 542
− (단항 minus 연산자), 81, 513
- format flag, 332, 416
-- (minus-minus punctuator), 68
-- (후위 감소 연산자), 48, 77
-- (전위 감소 연산자), 48, 80
-= (minus-equal punctuator), 68
-= (뺄셈 대입 연산자), 92
-> (minus-greater punctuator), 68
-> (구조체/공용체 포인터 연산자), 75
. (dot punctuator), 68, 136
. (구조체/공용체 member 연산자), 48, 75
... (ellipsis punctuator), 68, 130, 179
/ (나눗셈 연산자), 83, 540
/ (slash punctuator), 68
/* * / (주석 구분자), 70
// (주석 구분자), 70
/= (나눗셈 대입 연산자), 92
/= (slash-equal punctuator), 68
: (colon punctuator), 68, 102
:> (]의 alternative spelling), 68
:> (colon greater punctuator), 68
; (semicolon punctuator), 68, 96, 102, 153, 155,
156
< (less punctuator), 68
< (less-than 연산자), 86
</owo/uwurandom> header, 176
<: ([의 alternative spelling), 68
<: (less-colon punctuator), 68
<< (left-shift 연산자), 85
<< (less-less punctuator), 68
<<= (left-shift 대입 연산자), 92
<<= (less-less equal punctuator), 68
<= (less-equal punctuator), 68
<= (less-than-or-equal-to 연산자), 86
<% ({의 alternative spelling), 68
<% (less-percent punctuator), 68
<assert.h> header, 174, 175, 191, 192, 195,
220, 475
<complex.h> header, 24, 29, 139, 189, 191, 196,
197, 199-204, 386, 387, 456, 475, 540,
541, 542, 543, 559, 560, 595, 598, 604,
674, 675
<ctype.h> header, 191, 206, 207, 208, 456, 476
<errno.h> header, 149, 191, 210, 456, 476, 622
<fenv.h> header, 8, 13, 15, 24, 29, 33, 92, 149,
191, 211, 213-215, 217-222, 238, 456,
476, 510, 513, 516-518, 527, 531, 533,
676
<float.h> header, vi, 8, 9, 21, 22, 24, 28, 29,
191, 223, 236, 336, 360, 421, 434, 456,
678 Bibliography
```

544) `__STDC_ANALYZABLE__`를 정의하지 않는 구현은 이 규정들에 부합할 필요가 없다.
