# ISO/IEC 9899:2023 (N3054) 번역

원본: `C23/splits/out_offset19/49_P20_annex_I_J_part02.pdf`  
범위: Annex J.3.2(10) ~ J.6.1

## Annex J

(informative)

## Portability issues

### J.3 Implementation-defined behavior (계속)

#### J.3.2 Environment (계속)

1

(10) 프로그램 시작 시 `signal(sig, SIG_IGN);`에 해당하는 동작이 수행되는 signal들(7.14.1.1).

(11) `getenv` 함수가 사용하는 environment list에서 environment name의 집합과, 그 environment list를 변경하는 방법(7.24.4.6).

(12) `system` 함수가 string을 실행하는 방식(7.24.4.8).

#### J.3.3 Identifiers

1

(1) identifier에 나타날 수 있는 추가 multibyte 문자들과, 그것들이 universal character name에 대응하는 방식(6.4.2).

(2) identifier에서 유의미한 초기 문자 수(5.2.4.1, 6.4.2).

#### J.3.4 Characters

1

(1) byte의 bit 수(3.6).

(2) execution character set member들의 값(5.2.1).

(3) 표준 alphabetic escape sequence 각각에 대해 생성되는 execution character set member의 고유값(5.2.2).

(4) basic execution character set의 member가 아닌 문자를 저장한 `char` 객체의 값(6.2.5).

(5) `signed char`와 `unsigned char` 가운데 어느 쪽이 "plain" `char`와 동일한 range, representation, behavior를 갖는지(6.2.5, 6.3.1.1).

(6) execution character set 문자를 character constant 또는 string literal의 값으로 매핑하는 literal encoding(6.2.9, 6.4.4.4).

(7) execution character set 문자를 `wchar_t` character constant 또는 `wchar_t` string literal의 값으로 매핑하는 wide literal encoding(6.2.9, 6.4.4.4).

(8) source character set의 member를(character constant와 string literal 안에서) execution character set의 member로 매핑하는 방식(6.4.4.4, 5.1.1.2).

(9) 둘 이상의 문자를 포함하거나, single-byte execution character에 매핑되지 않는 문자 또는 escape sequence를 포함하는 integer character constant의 값(6.4.4.4).

(10) 둘 이상의 multibyte 문자를 포함하거나, extended execution character set의 여러 member로 매핑되는 단일 multibyte 문자를 포함하거나, extended execution character set에 표현되지 않는 multibyte 문자 또는 escape sequence를 포함하는 wide character constant의 값(6.4.4.4).

(11) extended execution character set member로 매핑되는 단일 multibyte 문자로 이루어진 wide character constant를 대응하는 wide character code로 변환할 때 사용되는 current locale(6.4.4.4).

(12) wide string literal을 대응하는 wide character code들로 변환할 때 사용되는 current locale(6.4.5).

(13) execution character set에 표현되지 않는 multibyte 문자 또는 escape sequence를 포함하는 string literal의 값(6.4.5).

(14) 대응하는 표준 encoding macro(`__STDC_ISO_10646__`, `__STDC_UTF_16__`, `__STDC_UTF_32__`)가 정의되지 않은 경우의 `wchar_t`, `char16_t`, `char32_t` 각각의 encoding(6.10.9.2).

#### J.3.5 Integers

1

(1) 구현에 존재하는 extended integer type들(6.2.5).

(2) precision이 같은 다른 extended integer type에 대한 extended integer type의 rank(6.3.1.1).

(3) 값이 그 type의 객체에 표현될 수 없을 때, integer를 signed integer type으로 변환한 결과 또는 그때 raise되는 signal(6.3.1.3).

(4) signed integer에 대한 일부 bitwise operation의 결과(6.5).

#### J.3.6 Floating-point

1

(1) floating-point 연산 및 `<math.h>`, `<complex.h>`에서 floating-point 결과를 반환하는 library function들의 정확도(5.2.4.2.2).

(2) `<stdio.h>`, `<stdlib.h>`, `<wchar.h>`의 library function이 수행하는 floating-point 내부 representation과 string representation 사이 변환의 정확도(5.2.4.2.2).

(3) 비표준 `FLT_ROUNDS` 값이 나타내는 반올림 동작(5.2.4.2.2).

(4) 비표준 음수 `FLT_EVAL_METHOD` 값이 나타내는 evaluation method(5.2.4.2.2).

(5) 비표준 음수 `DEC_EVAL_METHOD` 값이 나타내는 evaluation method(5.2.4.2.3).

(6) decimal floating type 지원 여부(6.2.5).

(7) 원래 값을 정확히 표현할 수 없는 floating-point number로 integer를 변환할 때의 반올림 방향(6.3.1.4).

(8) floating-point number를 더 좁은 floating-point number로 변환할 때의 반올림 방향(6.3.1.5).

(9) 특정 floating constant들에 대해, 가장 가까운 표현 가능한 값 또는 그에 바로 인접한 더 크거나 더 작은 표현 가능한 값을 어떻게 선택하는지(6.4.4.2).

(10) `FP_CONTRACT` pragma가 금지하지 않을 때 floating expression이 축약되는지 여부와 그 방식(6.5).

(11) `FENV_ACCESS` pragma의 기본 상태(7.6.1).

(12) 추가 floating-point exception, rounding mode, environment, classification과 그것들의 macro 이름(7.6, 7.12).

(13) `FP_CONTRACT` pragma의 기본 상태(7.12.2).

#### J.3.7 Arrays and pointers

1

(1) pointer를 integer로, 또는 그 반대로 변환한 결과(6.3.2.3).

(2) 같은 배열의 요소를 가리키는 두 pointer를 뺀 결과의 크기(6.5.6).

#### J.3.8 Hints

1

(1) `register` storage-class specifier 사용으로 주어진 제안이 얼마나 효력을 가지는지(6.7.1).

(2) `inline` function specifier 사용으로 주어진 제안이 얼마나 효력을 가지는지(6.7.4).

#### J.3.9 Structures, unions, enumerations, and bit-fields

1

(1) "plain" `int` bit-field를 `signed int` bit-field로 취급하는지, `unsigned int` bit-field로 취급하는지(6.7.2, 6.7.2.1).

(2) `bool`, `signed int`, `unsigned int`, bit-precise integer type 이외에 허용되는 bit-field type들(적절한 최대 폭과 함께)(6.7.2.1).

(3) bit-field에 atomic type이 허용되는지 여부(6.7.2.1).

(4) bit-field가 storage-unit 경계를 가로지를 수 있는지 여부(6.7.2.1).

(5) unit 내부에서 bit-field를 할당하는 순서(6.7.2.1).

(6) structure의 non-bit-field member들의 alignment(6.7.2.1). 이는 한 구현이 기록한 binary data를 다른 구현이 읽지 않는 한 대체로 문제가 되지 않는다.

(7) 고정 underlying type이 없는 각 enumerated type과 호환되는 integer type(6.7.2.2).

#### J.3.10 Qualifiers

1

(1) `volatile`-qualified type의 객체에 대한 access가 무엇으로 구성되는지(6.7.3).

#### J.3.11 Preprocessing directives

1

(1) `#pragma` directive 안에서 header name preprocessing token이 인식되는 위치(6.4, 6.4.7).

(2) 두 형태의 header name 안에 있는 sequence들이 header 또는 external source file name으로 매핑되는 방식(6.4.7).

(3) conditional inclusion을 제어하는 constant expression 안의 character constant 값이 execution character set에서의 같은 character constant 값과 일치하는지 여부(6.10.1).

(4) conditional inclusion을 제어하는 constant expression 안의 단일 문자 character constant 값이 음수가 될 수 있는지 여부(6.10.1).

(5) `< >`로 둘러싸인 포함 header를 검색하는 위치들과, 그 위치를 지정하거나 header를 식별하는 방법(6.10.2).

(6) `" "`로 둘러싸인 포함 header에서 이름 붙은 source file을 검색하는 방식(6.10.2).

(7) `#include` directive 안의 preprocessing token들(아마 macro expansion의 결과일 수도 있음)을 header name으로 결합하는 방법(6.10.2).

(8) `#include` 처리의 중첩 한계(6.10.2).

(9) `#` operator가 character constant 또는 string literal 안의 universal character name을 시작하는 `\` 문자 앞에 `\` 문자를 삽입하는지 여부(6.10.4.2).

(10) 인식되는 각 non-STDC `#pragma` directive의 동작(6.10.7).

(11) 각각 번역 날짜와 시간이 제공되지 않을 때 `__DATE__`와 `__TIME__`의 정의(6.10.9.1).

#### J.3.12 Library functions

1

(1) Clause 4가 요구하는 최소 집합 이외에, freestanding program에서 사용 가능한 library facility들(5.1.2.1).

(2) `assert` macro가 출력하는 diagnostic의 형식(7.2.1.1).

(3) `fegetexceptflag` 함수가 저장하는 floating-point status flag의 representation(7.6.4.2).

(4) `feraiseexcept` 함수가 `"overflow"` 또는 `"underflow"` floating-point exception 외에도 `"inexact"` floating-point exception을 raise하는지 여부(7.6.4.3).

(5) `setlocale` 함수의 두 번째 인수로 전달할 수 있는 `"C"`와 `""` 이외의 string들(7.11.1.1).

(6) `FLT_EVAL_METHOD` macro 값이 0보다 작을 때 `float_t`와 `double_t`에 대해 정의되는 type들(7.12).

(7) `DEC_EVAL_METHOD` macro 값이 0보다 작을 때 `_Decimal32_t`와 `_Decimal64_t`에 대해 정의되는 type들(7.12).

(8) 이 문서가 요구하는 것 이외의 mathematics function domain error(7.12.1).

(9) domain error 또는 pole error에서 mathematics function이 반환하는 값(7.12.1).

(10) underflow range error에서 mathematics function이 반환하는 값, 정수 expression `math_errhandling & MATH_ERRNO`가 0이 아닐 때 `errno`가 macro `ERANGE` 값으로 설정되는지 여부, 그리고 정수 expression `math_errhandling & MATH_ERREXCEPT`가 0이 아닐 때 `"underflow"` floating-point exception이 raise되는지 여부(7.12.1).

(11) `fmod` 함수의 두 번째 인수가 0일 때 domain error가 발생하는지, 아니면 0을 반환하는지 여부(7.12.10.1).

(12) `remainder` 함수의 두 번째 인수가 0일 때 domain error가 발생하는지, 아니면 0을 반환하는지 여부(7.12.10.2).

(13) `remquo` 함수가 quotient를 축소하는 데 사용하는 modulus의 base-2 logarithm(7.12.10.3).

(14) decimal floating type encoding의 byte order(7.12.16).

(15) `remquo` 함수의 두 번째 인수가 0일 때 domain error가 발생하는지, 아니면 0을 반환하는지 여부(7.12.10.3).

(16) signal handler 호출 전에 `signal(sig, SIG_DFL);`에 해당하는 동작이 수행되는지 여부, 그리고 그렇지 않다면 어떤 signal blocking이 수행되는지(7.14.1.1).

(17) 실행 환경이 big-endian도 little-endian도 아닐 때 `__STDC_ENDIAN_NATIVE__`의 값(7.18.2).

(18) macro `NULL`이 확장되는 null pointer constant(7.21).

(19) text stream의 마지막 줄에 종료 new-line 문자가 필요한지 여부(7.23.2).

(20) text stream에 new-line 문자 바로 앞에 기록된 space character들이 읽을 때 나타나는지 여부(7.23.2).

(21) binary stream에 기록된 데이터에 덧붙여질 수 있는 null character 수(7.23.2).

(22) append-mode stream의 file position indicator가 처음에 파일의 시작에 위치하는지, 끝에 위치하는지 여부(7.23.3).

(23) text stream에 대한 write가 그 지점을 넘어 연관 파일을 truncate하는지 여부(7.23.3).

(24) file buffering의 특성(7.23.3).

(25) 길이가 0인 파일이 실제로 존재하는지 여부(7.23.3).

(26) 유효한 file name을 구성하는 규칙(7.23.3).

(27) 같은 파일을 동시에 여러 번 열 수 있는지 여부(7.23.3).

(28) 파일 안 multibyte character에 사용되는 encoding의 성질과 선택(7.23.3).

(29) 열린 파일에 대한 `remove` 함수의 효과(7.23.4.1).

(30) `rename` 함수 호출 전에 새 이름의 파일이 존재할 때의 효과(7.23.4.2).

(31) 비정상 프로그램 종료 시 열려 있는 temporary file이 제거되는지 여부(7.23.4.3).

(32) 어떤 mode 변경이 허용되는지(있다면), 그리고 어떤 상황에서 허용되는지(7.23.5.4).

(33) infinity 또는 NaN을 출력하는 스타일과, NaN에 대해 출력되는 어떤 `n-char` 또는 `n-wchar` sequence의 의미(7.23.6.1, 7.31.2.1).

(34) `fprintf` 또는 `fwprintf` 함수에서 `%p` 변환의 출력(7.23.6.1, 7.31.2.1).

(35) `fscanf` 또는 `fwscanf` 함수에서 `%[` 변환의 scanlist 안에 있는 `-` 문자가, 첫 문자도 마지막 문자도 아니고 첫 문자가 `^`일 때 두 번째 문자도 아닐 경우의 해석(7.23.6.2, 7.31.2.1).

(36) `fscanf` 또는 `fwscanf` 함수에서 `%p` 변환이 매치하는 sequence 집합과, 대응 input item의 해석(7.23.6.2, 7.31.2.2).

(37) `fgetpos`, `fsetpos`, `ftell` 함수가 실패했을 때 macro `errno`에 설정하는 값(7.23.9.1, 7.23.9.3, 7.23.9.4).

(38) `strtod`, `strtof`, `strtold`, `wcstod`, `wcstof`, `wcstold` 함수에 의해 변환되는, NaN을 나타내는 string 안의 어떤 `n-char` 또는 `n-wchar` sequence의 의미(7.24.1.5, 7.31.4.1.2).

(39) `strtod`, `strtof`, `strtold`, `wcstod`, `wcstof`, `wcstold` 함수가 underflow 발생 시 `errno`를 `ERANGE`로 설정하는지 여부(7.24.1.5, 7.31.4.1.2).

(40) `strtod32`, `strtod64`, `strtod128`, `wcstod32`, `wcstod64`, `wcstod128` 함수에 의해 변환되는, NaN을 나타내는 string 안의 어떤 `d-char` 또는 `d-wchar` sequence의 의미(7.24.1.6, 7.31.4.1.3).

(41) `strtod32`, `strtod64`, `strtod128`, `wcstod32`, `wcstod64`, `wcstod128` 함수가 underflow 발생 시 `errno`를 `ERANGE`로 설정하는지 여부(7.24.1.6, 7.31.4.1.3).

(42) `calloc`, `malloc`, `realloc`, `aligned_alloc` 함수가 요청 크기가 0일 때 null pointer를 반환하는지, 아니면 할당된 객체에 대한 pointer를 반환하는지 여부(7.24.3).

(43) `abort` 또는 `_Exit` 함수가 호출될 때, 아직 기록되지 않은 buffered data가 있는 열린 stream을 flush하는지, 열린 stream을 닫는지, 또는 temporary file을 제거하는지 여부(7.24.4.1, 7.24.4.5).

(44) `abort`, `exit`, `_Exit`, `quick_exit` 함수가 host environment에 반환하는 termination status(7.24.4.1, 7.24.4.4, 7.24.4.5, 7.24.4.7).

(45) `system` 함수 인수가 null pointer가 아닐 때 반환하는 값(7.24.4.8).

(46) multibyte/wide character conversion function의 internal state가 thread-storage duration을 갖는지 여부와, 새로 생성된 thread에서의 초기값(7.24.7).

(47) `clock_t`와 `time_t`로 표현 가능한 time의 range와 precision(7.29).

(48) local time zone과 Daylight Saving Time(7.29.1).

(49) `TIME_MONOTONIC` 또는 `TIME_ACTIVE`가 지원되는 time base인지 여부(7.29.1).

(50) `TIME_THREAD_ACTIVE`가 지원되는 time base인지 여부(7.29.1, 7.28.1).

(51) `clock` 함수의 era(7.29.2.1).

(52) `TIME_UTC` epoch(7.29.2.6).

(53) `"C"` locale에서 `strftime`, `wcsftime` 함수의 `%Z` specifier에 대한 replacement string(7.29.3.5, 7.31.5.1).

(54) 내부 `mbstate_t` 객체가 thread storage duration을 갖는지 여부(7.30.1, 7.31.6.3, 7.31.6.4).

(55) `<math.h>`의 함수들이, 명시적으로 달리 지정되지 않는 한 IEC 60559 conformant implementation에서 rounding direction mode를 존중하는지 여부(F.10).

#### J.3.13 Architecture

1

(1) `<float.h>`, `<limits.h>`, `<stdint.h>` 헤더에 지정된 macro들에 할당되는 값 또는 expression(5.2.4.2, 7.22).

(2) automatic 또는 thread storage duration을 갖는 객체를, 그 객체와 연결된 thread가 아닌 다른 thread에서 간접 접근하려 할 때의 결과(6.2.4).

(3) 어떤 객체 안의 byte 수, 순서, encoding(이 문서에서 명시적으로 지정하지 않은 경우)(6.2.6.1).

(4) extended alignment가 지원되는지 여부와, 지원된다면 어떤 문맥에서 지원되는지(6.2.8).

(5) fundamental type에 대해 `alignof` expression이 반환하는 값 이외에 유효한 alignment value가 있는지 여부와, 있다면 그 값들(6.2.8).

(6) `sizeof`와 `alignof` operator 결과값(6.5.3.4).

### J.4 Locale-specific behavior

1 hosted environment의 다음 특성들은 locale-specific이며, 구현이 문서화해야 한다.

(1) basic character set을 넘어서는 source 및 execution character set의 추가 member들(5.2.1).

(2) basic character set을 넘어서는 execution character set 안의 추가 multibyte character의 존재, 의미, representation(5.2.1.1).

(3) multibyte character encoding에 사용되는 shift state(5.2.1.1).

(4) 연속된 printing character를 쓰는 방향(5.2.2).

(5) decimal-point character(7.1.1).

(6) printing character의 집합(7.4, 7.32.2).

(7) control character의 집합(7.4, 7.32.2).

(8) `isalpha`, `isblank`, `islower`, `ispunct`, `isspace`, `isupper`, `iswalpha`, `iswblank`, `iswlower`, `iswpunct`, `iswspace`, `iswupper` 함수가 검사하는 문자 집합(7.4.1.2, 7.4.1.3, 7.4.1.7, 7.4.1.9, 7.4.1.10, 7.4.1.11, 7.32.2.1.2, 7.32.2.1.3, 7.32.2.1.7, 7.32.2.1.9, 7.32.2.1.10, 7.32.2.1.11).

(9) native environment(7.11.1.1).

(10) numeric conversion function들이 받아들이는 추가 subject sequence(7.24.1, 7.31.4.1).

(11) execution character set의 collation sequence(7.26.4.3, 7.31.4.4.2).

(12) `strerror` 함수가 설정하는 error message string의 내용(7.26.6.3).

(13) 시간과 날짜의 형식(7.29.3.5, 7.31.5.1).

(14) `towctrans` 함수가 지원하는 character mapping(7.32.1).

(15) `iswctype` 함수가 지원하는 character classification(7.32.1).

### J.5 Common extensions

1 다음 확장들은 많은 시스템에서 널리 사용되지만, 모든 구현에 이식 가능한 것은 아니다. 엄격히 conforming한 프로그램이 유효하지 않게 될 수 있는 확장을 포함하면 그 구현은 nonconforming이 된다. 그런 확장의 예로는 새로운 keyword, standard header에 선언되는 추가 library function, 또는 underscore로 시작하지 않는 이름의 predefined macro가 있다.

#### J.5.1 Environment arguments

1 hosted environment에서 `main` 함수는 세 번째 인수 `char *envp[]`를 받는다. 이 인수는 `char`에 대한 pointer들의 null-terminated 배열을 가리키며, 각 pointer는 프로그램 실행 환경에 관한 정보를 제공하는 string을 가리킨다(5.1.2.2.1).

#### J.5.2 Specialized identifiers

1 basic source character set의 일부가 아닌 문자 가운데 underscore `_`, 문자, 숫자 이외의 문자(예: dollar sign `$`, 또는 국가 문자 집합의 문자)가 identifier에 나타날 수 있다(6.4.2).

#### J.5.3 Lengths and cases of identifiers

1 identifier의 모든 문자( external linkage 유무와 상관없이)가 유의미하다(6.4.2).

#### J.5.4 Scopes of identifiers

1 function identifier, 또는 declaration에 keyword `extern`이 들어 있는 객체의 identifier는 file scope를 갖는다(6.2.1).

#### J.5.5 Writable string literals

1 string literal은 수정 가능하다. 이 경우 동일한 string literal은 서로 다른 객체를 나타내어야 한다(6.4.5).

#### J.5.6 Other arithmetic types

1 `__int128`이나 `double double` 같은 추가 arithmetic type과, 그에 맞는 conversion이 정의될 수 있다(6.2.5, 6.3.1). 추가 floating type은 `long double`보다 더 넓은 range나 precision을 가질 수 있고, 다른 floating type expression 평가에 사용될 수 있으며, `float_t`나 `double_t`를 정의하는 데 사용될 수 있다. 추가 floating type은 `float`보다 더 작은 range나 precision을 가질 수도 있다.

#### J.5.7 Function pointer casts

1 object 또는 `void`에 대한 pointer는 function에 대한 pointer로 cast될 수 있으며, 이로써 데이터를 함수처럼 호출할 수 있다(6.5.4).

2 function에 대한 pointer는 object 또는 `void`에 대한 pointer로 cast될 수 있으며, 이로써 함수 내용을 검사하거나 수정할 수 있다(예: debugger)(6.5.4).

#### J.5.8 Extended bit-field types

1 bit-field는 `bool`, `unsigned int`, `signed int`, bit-precise integer type 이외의 type으로도 선언될 수 있으며, 적절한 최대 폭을 가진다(6.7.2.1).

#### J.5.9 The `fortran` keyword

1 `fortran` function specifier는 함수 선언에서 사용되어, FORTRAN에 적합한 호출을 생성하거나 외부 이름에 대해 다른 representation을 생성해야 함을 나타낼 수 있다(6.7.4).

#### J.5.10 The `asm` keyword

1 `asm` keyword는 assembly language를 translator output에 직접 삽입하는 데 사용될 수 있다(6.8). 가장 흔한 구현은 다음 형태의 statement이다.

```c
asm ( character-string-literal );
```

#### J.5.11 Type inference

1 type이 추론되는 declaration(6.7.9)은 추가로 pointer declarator와 function declarator를 받아들일 수 있으며, 둘 이상의 declarator를 가질 수도 있다.

#### J.5.12 Multiple external definitions

1 객체 identifier에 대해 keyword `extern`을 명시적으로 사용했는지 여부와 상관없이 external definition이 둘 이상 존재할 수 있다. 정의들이 서로 다르거나 둘 이상이 초기화되어 있으면 동작은 undefined이다(6.9.2).

#### J.5.13 Predefined macro names

1 번역과 실행 환경을 설명하는, underscore로 시작하지 않는 macro name들이 번역 시작 전에 구현에 의해 정의될 수 있다(6.10.9).

#### J.5.14 Floating-point status flags

1 `atexit` 함수에 등록된 함수들에 대한 모든 호출이 끝난 뒤 정상 종료 시점에 floating-point status flag가 하나라도 설정되어 있으면(7.24.4.4 참조), 구현은 그 사실을 나타내는 어떤 diagnostic를 `stderr` stream에 기록한다. 단 그 stream이 아직 열려 있어야 한다.

#### J.5.15 Extra arguments for signal handlers

1 특정 signal에 대한 handler는 signal number 외에 추가 인수와 함께 호출될 수 있다(7.14.1.1).

#### J.5.16 Additional stream types and file-opening modes

1 파일에서 stream으로의 추가 매핑이 지원될 수 있다(7.23.2).

2 `fopen` 함수의 `mode` 인수에 문자를 덧붙여 추가 file-opening mode를 지정할 수 있다(7.23.5.3).

#### J.5.17 Defined file position indicator

1 text stream에 대한 `ungetc` 또는 `ungetwc` 함수의 각 성공적인 호출은, 호출 전에 그 값이 0이었던 경우를 제외하고 file position indicator를 감소시킨다(7.23.7.10, 7.31.3.10).

#### J.5.18 Math error reporting

1 `<complex.h>`와 `<math.h>`에 선언된 함수들은, `errno`를 설정하거나 floating-point exception을 raise하는 대신 또는 그에 더해 `SIGFPE`를 raise하여 error를 보고할 수 있다(7.3, 7.12).

### J.6 Reserved identifiers and keywords

1 많은 identifier preprocessing token이 regular clause나 appendix에서 translation phase 3 이후 특정 목적에 사용된다. 이 문서에서의 설명과 다른 목적으로 이들을 사용하는 것은, 비록 그 사용이 규범적으로 허용되는 문맥이라 하더라도, 코드의 portability에 영향을 줄 수 있으므로 피해야 한다.

#### J.6.1 Rule based identifiers

1 다음 40개의 regular expression은, 이 문서의 어떤 clause에 의해 체계적으로 reserved되는 identifier를 특징짓는다.

```text
atomic_[a-z][a-zA-Z0-9_]*
ATOMIC_[A-Z][a-zA-Z0-9_]*
_[a-zA-Z_][a-zA-Z0-9_]*
cnd_[a-z][a-zA-Z0-9_]*
cr_[a-z][a-zA-Z0-9_]*
DBL_[A-Z][a-zA-Z0-9_]*
DEC128_[A-Z][a-zA-Z0-9_]*
DEC32_[A-Z][a-zA-Z0-9_]*
DEC64_[A-Z][a-zA-Z0-9_]*
DEC_[A-Z][a-zA-Z0-9_]*
E[0-9A-Z][a-zA-Z0-9_]*
FE_[A-Z][a-zA-Z0-9_]*
FLT_[A-Z][a-zA-Z0-9_]*
FP_[A-Z][a-zA-Z0-9_]*
INT[a-zA-Z0-9_]*_C
INT[a-zA-Z0-9_]*_MAX
INT[a-zA-Z0-9_]*_MIN
int[a-zA-Z0-9_]*_t
INT[a-zA-Z0-9_]*_WIDTH
is[a-z][a-zA-Z0-9_]*
LC_[A-Z][a-zA-Z0-9_]*
LDBL_[A-Z][a-zA-Z0-9_]*
MATH_[A-Z][a-zA-Z0-9_]*
mem[a-z][a-zA-Z0-9_]*
mtx_[a-z][a-zA-Z0-9_]*
PRI[a-zX][a-zA-Z0-9_]*
SCN[a-zX][a-zA-Z0-9_]*
SIG[A-Z][a-zA-Z0-9_]*
SIG_[A-Z][a-zA-Z0-9_]*
stdc_[a-zA-Z0-9_]*
str[a-z][a-zA-Z0-9_]*
thrd_[a-z][a-zA-Z0-9_]*
TIME_[A-Z][a-zA-Z0-9_]*
to[a-z][a-zA-Z0-9_]*
tss_[a-z][a-zA-Z0-9_]*
UINT[a-zA-Z0-9_]*_C
UINT[a-zA-Z0-9_]*_MAX
uint[a-zA-Z0-9_]*_t
UINT[a-zA-Z0-9_]*_WIDTH
wcs[a-z][a-zA-Z0-9_]*
```

2 다음 794개의 identifier 또는 keyword는 이 패턴들과 일치하며, 이 문서가 특정 의미를 부여한다. 이 파일 구간에 포함된 항목은 다음과 같다.

```text
_Alignas
__alignas_is_defined
_Alignof
__alignof_is_defined
_Atomic
atomic_bool
ATOMIC_BOOL_LOCK_FREE
atomic_char
atomic_char16_t
ATOMIC_CHAR16_T_LOCK_FREE
atomic_char32_t
ATOMIC_CHAR32_T_LOCK_FREE
atomic_char8_t
ATOMIC_CHAR8_T_LOCK_FREE
ATOMIC_CHAR_LOCK_FREE
atomic_compare_exchange_strong
atomic_compare_exchange_strong_explicit
atomic_compare_exchange_weak
atomic_compare_exchange_weak_explicit
atomic_exchange
atomic_exchange_explicit
atomic_fetch_
atomic_fetch_add
atomic_fetch_add_explicit
atomic_fetch_and
atomic_fetch_and_explicit
atomic_fetch_or
atomic_fetch_or_explicit
atomic_fetch_sub
atomic_fetch_sub_explicit
atomic_fetch_xor
atomic_fetch_xor_explicit
atomic_flag
atomic_flag_clear
atomic_flag_clear_explicit
ATOMIC_FLAG_INIT
atomic_flag_test_and_set
atomic_flag_test_and_set_explicit
atomic_init
atomic_int
atomic_int_fast16_t
atomic_int_fast32_t
atomic_int_fast64_t
atomic_int_fast8_t
atomic_int_least16_t
atomic_int_least32_t
atomic_int_least64_t
atomic_int_least8_t
ATOMIC_INT_LOCK_FREE
atomic_intmax_t
atomic_intptr_t
atomic_is_lock_free
atomic_llong
ATOMIC_LLONG_LOCK_FREE
atomic_load
atomic_load_explicit
atomic_long
ATOMIC_LONG_LOCK_FREE
ATOMIC_POINTER_LOCK_FREE
atomic_ptrdiff_t
atomic_schar
atomic_short
ATOMIC_SHORT_LOCK_FREE
atomic_signal_fence
atomic_size_t
atomic_store
atomic_store_explicit
atomic_thread_fence
atomic_uchar
atomic_uint
atomic_uint_fast16_t
atomic_uint_fast32_t
atomic_uint_fast64_t
atomic_uint_fast8_t
atomic_uint_least16_t
atomic_uint_least32_t
atomic_uint_least64_t
atomic_uint_least8_t
atomic_uintmax_t
atomic_uintptr_t
atomic_ullong
atomic_ulong
atomic_ushort
ATOMIC_VAR_INIT
atomic_wchar_t
ATOMIC_WCHAR_T_LOCK_FREE
_BitInt
_Bool
__bool_true_false_are_defined
cnd_broadcast
cnd_destroy
cnd_init
cnd_signal
cnd_t
cnd_timedwait
cnd_wait
_Complex
_Complex_I
__cplusplus
__DATE__
DBL_DECIMAL_DIG
DBL_DIG
DBL_EPSILON
DBL_HAS_SUBNORM
DBL_IS_IEC_60559
DBL_MANT_DIG
DBL_MAX
DBL_MAX_10_EXP
DBL_MAX_EXP
DBL_MIN
DBL_MIN_10_EXP
DBL_MIN_EXP
DBL_NORM_MAX
DBL_SNAN
DBL_TRUE_MIN
DEC128_EPSILON
DEC128_MANT_DIG
DEC128_MAX
DEC128_MAX_EXP
DEC128_MIN
DEC128_MIN_EXP
DEC128_SNAN
DEC128_TRUE_MIN
DEC32_EPSILON
DEC32_MANT_DIG
DEC32_MAX
DEC32_MAX_EXP
DEC32_MIN
DEC32_MIN_EXP
DEC32_SNAN
DEC32_TRUE_MIN
DEC64_EPSILON
DEC64_MANT_DIG
DEC64_MAX
DEC64_MAX_EXP
DEC64_MIN
DEC64_MIN_EXP
DEC64_SNAN
DEC64_TRUE_MIN
DEC_EVAL_METHOD
_Decimal
_Decimal128
_Decimal128x
_Decimal32
_Decimal32_t
_Decimal64
_Decimal64_t
_Decimal64x
_DECIMAL_DIG
DEC_INFINITY
DEC_NAN
__deprecated__
_DIG
EDOM
EILSEQ
EOF
EOL
_EPSILON
ERANGE
_Exit
EXIT_FAILURE
EXIT_SUCCESS
_EXT__
__fallthrough__
FE_ALL_EXCEPT
FE_DEC_DOWNWARD
FE_DEC_DYNAMIC
FE_DEC_TONEAREST
FE_DEC_TONEARESTFROMZERO
FE_DEC_TOWARDZERO
FE_DEC_UPWARD
FE_DFL_ENV
FE_DFL_MODE
FE_DIVBYZERO
FE_DOWNWARD
FE_DYNAMIC
FE_INEXACT
FE_INVALID
FE_OVERFLOW
FE_SNANS_ALWAYS_SIGNAL
FE_TONEAREST
FE_TONEARESTFROMZERO
FE_TOWARDZERO
FE_UNDERFLOW
FE_UPWARD
__FILE__
_Float
_Float128
_Float128_t
_Float128x
_Float16
_Float16_t
_Float32
_Float32_t
_Float32x
_Float64
_Float64_t
_Float64x
FLT_DECIMAL_DIG
FLT_DIG
FLT_EPSILON
FLT_EVAL_METHOD
FLT_HAS_SUBNORM
FLT_IS_IEC_60559
FLT_MANT_DIG
FLT_MAX
FLT_MAX_10_EXP
FLT_MAX_EXP
FLT_MIN
FLT_MIN_10_EXP
FLT_MIN_EXP
FLT_NORM_MAX
FLT_RADIX
FLT_ROUNDS
FLT_SNAN
FLT_TRUE_MIN
FP_CONTRACT
FP_FAST_D
FP_FAST_D32ADDD128
FP_FAST_D32ADDD64
FP_FAST_D32DIVD128
FP_FAST_D32DIVD64
FP_FAST_D32FMAD128
FP_FAST_D32FMAD64
FP_FAST_D32MULD128
FP_FAST_D32MULD64
FP_FAST_D32SQRTD128
FP_FAST_D32SQRTD64
FP_FAST_D32SUBD128
FP_FAST_D32SUBD64
FP_FAST_D64ADDD128
FP_FAST_D64DIVD128
FP_FAST_D64FMAD128
FP_FAST_D64MULD128
FP_FAST_D64SQRTD128
FP_FAST_D64SUBD128
FP_FAST_DADDL
FP_FAST_DDIVL
FP_FAST_DFMAL
FP_FAST_DMULL
FP_FAST_DSQRTL
FP_FAST_DSUBL
FP_FAST_F
FP_FAST_FADD
FP_FAST_FADDL
FP_FAST_FDIV
FP_FAST_FDIVL
FP_FAST_FFMA
FP_FAST_FFMAL
FP_FAST_FMA
FP_FAST_FMAD
FP_FAST_FMAD128
FP_FAST_FMAD32
FP_FAST_FMAD64
FP_FAST_FMAF
FP_FAST_FMAL
FP_FAST_FMUL
FP_FAST_FMULL
FP_FAST_FSQRT
FP_FAST_FSQRTL
FP_FAST_FSUB
FP_FAST_FSUBL
FP_ILOGB0
FP_ILOGBNAN
FP_INFINITE
FP_INT_DOWNWARD
FP_INT_TONEAREST
FP_INT_TONEARESTFROMZERO
FP_INT_TOWARDZERO
FP_INT_UPWARD
FP_LLOGB0
FP_LLOGBNAN
FP_NAN
FP_NORMAL
FP_SUBNORMAL
FP_ZERO
__func__
_Generic
__has_c_attribute
__has_embed
__has_include
__if_empty__
_Imaginary
_Imaginary_I
INT16_C
INT16_MAX
INT16_MIN
int16_t
INT16_WIDTH
INT32_C
INT32_MAX
INT32_MIN
int32_t
INT32_WIDTH
INT64_C
INT64_MAX
INT64_MIN
int64_t
INT64_WIDTH
INT8_C
INT8_MAX
INT8_MIN
int8_t
INT8_WIDTH
int_fast16_t
int_fast32_t
int_fast64_t
int_fast8_t
int_least16_t
int_least32_t
int_least64_t
int_least8_t
INT_MAX
INTMAX_C
INTMAX_MAX
INTMAX_MIN
intmax_t
INTMAX_WIDTH
INT_MIN
INTPTR_MAX
INTPTR_MIN
intptr_t
INTPTR_WIDTH
INT_WIDTH
_IOFBF
_IOLBF
_IONBF
isalnum
isalpha
isblank
iscanonical
iscntrl
isdigit
iseqsig
isfinite
isgraph
isgreater
isgreaterequal
isinf
isless
islessequal
islessgreater
islower
isnan
isnormal
isprint
ispunct
issignaling
isspace
issubnormal
isunordered
isupper
iswalnum
iswalpha
iswblank
iswcntrl
iswctype
iswdigit
iswgraph
iswlower
iswprint
iswpunct
iswspace
iswupper
iswxdigit
isxdigit
iszero
LC_ALL
LC_COLLATE
LC_CTYPE
LC_MONETARY
LC_NUMERIC
stdc_first_leading_zeroui
stdc_first_leading_zeroul
stdc_first_leading_zeroull
stdc_first_leading_zerous
stdc_first_trailing_one
stdc_first_trailing_oneuc
stdc_first_trailing_oneui
stdc_first_trailing_oneul
stdc_first_trailing_oneull
stdc_first_trailing_oneus
stdc_first_trailing_zero
stdc_first_trailing_zerouc
stdc_first_trailing_zeroui
stdc_first_trailing_zeroul
stdc_first_trailing_zeroull
stdc_first_trailing_zerous
stdc_has_single_bit
stdc_has_single_bituc
stdc_has_single_bitui
stdc_has_single_bitul
stdc_has_single_bitull
stdc_has_single_bitus
__STDC_HOSTED__
__STDC_IEC_559__
__STDC_IEC_559_COMPLEX__
__STDC_IEC_60559_BFP__
__STDC_IEC_60559_COMPLEX__
__STDC_IEC_60559_DFP__
__STDC_IEC_60559_TYPES__
__STDC_ISO_10646__
stdc_leading_ones
stdc_leading_onesuc
stdc_leading_onesui
stdc_leading_onesul
stdc_leading_onesull
stdc_leading_onesus
stdc_leading_zeros
stdc_leading_zerosuc
stdc_leading_zerosui
stdc_leading_zerosul
stdc_leading_zerosull
stdc_leading_zerosus
__STDC_LIB_EXT1__
__STDC_MB_MIGHT_NEQ_WC__
__STDC_NO_ATOMICS__
__STDC_NO_COMPLEX__
__STDC_NO_THREADS__
__STDC_NO_VLA__
stdc_trailing_ones
stdc_trailing_onesuc
stdc_trailing_onesui
stdc_trailing_onesul
stdc_trailing_onesull
stdc_trailing_onesus
stdc_trailing_zeros
stdc_trailing_zerosuc
stdc_trailing_zerosui
stdc_trailing_zerosul
stdc_trailing_zerosull
stdc_trailing_zerosus
__STDC_UTF_16__
__STDC_UTF_32__
__STDC_VERSION__
__STDC_VERSION_FENV_H__
__STDC_VERSION_MATH_H__
__STDC_VERSION_STDINT_H__
__STDC_VERSION_STDLIB_H__
__STDC_VERSION_TGMATH_H__
__STDC_VERSION_TIME_H__
__STDC_WANT_IEC_60559_
__STDC_WANT_IEC_60559_EXT__
__STDC_WANT_IEC_60559_TYPES_EXT__
__STDC_WANT_LIB_EXT1__
strcat
strcat_s
strchr
strcmp
strcoll
strcpy
strcpy_s
strcspn
strdup
strerror
strerrorlen_s
strerror_s
strfromd
strfromd128
strfromd32
strfromd64
strfromencbind
strfromencdecd
strfromencf
strfromencf128
strfromf
strfroml
strftime
strlen
strncat
strncat_s
strncmp
strncpy
strncpy_s
strndup
strnlen_s
strpbrk
strrchr
strspn
strstr
strto
strtod
strtod128
strtod32
strtod64
strtoencbind
strtoencdecd
strtoencf
strtof
strtoimax
strtok
strtok_s
strtol
strtold
strtoll
strtoul
strtoull
strtoumax
struct
strxfrm
__suffix__
thrd_busy
thrd_create
thrd_current
thrd_detach
thrd_equal
thrd_error
thrd_exit
thrd_join
thrd_nomem
thrd_sleep
thrd_start_t
thrd_success
thrd_t
thrd_timedout
thrd_yield
_Thread_local
__TIME__
TIME_ACTIVE
TIME_MONOTONIC
TIME_THREAD_ACTIVE
TIME_UTC
tolower
totalorder
totalorderd
totalorderd128
totalorderd32
totalorderd64
totalorderf
totalorderl
totalordermag
totalordermagd
totalordermagd128
totalordermagd32
totalordermagd64
totalordermagf
totalordermagl
toupper
towctrans
towlower
towupper
_TRUE_MIN
tss_create
tss_delete
tss_dtor_t
tss_get
tss_set
tss_t
UINT16_C
UINT16_MAX
uint16_t
UINT16_WIDTH
UINT32_C
UINT32_MAX
uint32_t
UINT32_WIDTH
UINT64_C
UINT64_MAX
uint64_t
UINT64_WIDTH
UINT8_C
UINT8_MAX
uint8_t
UINT8_WIDTH
uint_fast16_t
uint_fast32_t
uint_fast64_t
uint_fast8_t
uint_least16_t
uint_least32_t
uint_least64_t
uint_least8_t
UINT_MAX
UINTMAX_C
UINTMAX_MAX
uintmax_t
UINTMAX_WIDTH
UINTPTR_MAX
uintptr_t
UINTPTR_WIDTH
UINT_WIDTH
__unsequenced__
__VA_ARGS__
__VA_OPT__
wcscat
wcscat_s
```
