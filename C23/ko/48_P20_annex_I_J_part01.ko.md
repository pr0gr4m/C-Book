# ISO/IEC 9899:2023 (N3054) 번역

원본: `C23/splits/out_offset19/48_P20_annex_I_J_part01.pdf`  
범위: Annex I ~ Annex J.3.2

## Annex I

(informative)

## Common warnings

1 구현은 이 문서의 일부로 지정되지는 않았지만, 많은 상황에서 경고를 생성할 수 있다. 다음은 더 흔한 상황들 가운데 일부이다.

2

- 함수 프로토타입에 새로운 `struct` 또는 `union` type이 나타난다(6.2.1, 6.7.2.3).
- automatic storage duration을 갖는 객체의 초기화가 있는 block 안으로 점프한다(6.2.4).
- `long int`나 `double`을 `int`에 대입하거나, `void`에 대한 포인터를 character type 이외의 타입에 대한 포인터에 대입하는 경우처럼 암묵적 narrowing conversion이 발생한다(6.3).
- hexadecimal floating constant를 그 평가 형식에서 정확히 표현할 수 없다(6.4.4.2).
- integer character constant에 둘 이상의 문자가 들어 있거나, wide character constant에 둘 이상의 multibyte 문자가 들어 있다(6.4.4.4).
- 주석 안에서 문자 `/*`가 발견된다(6.4.7).
- "unordered" binary operator(쉼표, `&&`, `||` 제외)의 한 피연산자에서 어떤 lvalue에 side effect를 발생시키고, 다른 피연산자에서 동일한 lvalue에 side effect를 발생시키거나 그 값을 접근한다(6.5).
- 객체가 정의되었지만 사용되지 않는다(6.7).
- 열거형 객체에, 그 타입의 member인 enumeration constant, 같은 타입의 enumeration object, 또는 같은 enumerated type을 반환하는 함수의 값에 의한 대입 이외의 방식으로 값이 주어진다(6.7.2.2).
- aggregate가 부분적으로만 중괄호를 사용하는 초기화를 가진다(6.7.8).
- 도달할 수 없는 statement가 있다(6.8).
- 겉보기에 아무 효과도 없는 statement가 있다(6.8).
- selection statement의 controlling expression으로 constant expression이 사용된다(6.8.4).
- preprocessing group을 건너뛰는 동안 잘못 형성된 preprocessing group이 발견된다(6.10.1).
- 인식할 수 없는 `#pragma` directive가 발견된다(6.10.7).

## Annex J

(informative)

## Portability issues

1 이 annex는 이 문서에 나타나는 portability 관련 정보 일부를 모아 둔다.

### J.1 Unspecified behavior

1 다음은 unspecified이다.

(1) static initialization의 방식과 시점(5.1.2).

(2) `main`의 반환형이 `int`와 호환되지 않을 때 hosted environment에 반환되는 종료 상태(5.1.2.2.3).

(3) abstract machine의 처리가 signal 수신으로 중단되었을 때, lock-free atomic object도 아니고 `volatile sig_atomic_t`형도 아닌 객체의 값과 부동소수점 환경의 상태(5.1.2.3).

(4) active position이 줄의 마지막 위치에 있을 때 printing character를 쓰면 display device가 어떻게 동작하는지(5.2.2).

(5) active position이 줄의 처음 위치에 있을 때 backspace character를 쓰면 display device가 어떻게 동작하는지(5.2.2).

(6) active position이 마지막으로 정의된 horizontal tab 위치에 도달했거나 이를 지났을 때 horizontal tab character를 쓰면 display device가 어떻게 동작하는지(5.2.2).

(7) active position이 마지막으로 정의된 vertical tab 위치에 도달했거나 이를 지났을 때 vertical tab character를 쓰면 display device가 어떻게 동작하는지(5.2.2).

(8) universal character name에 대응하지 않는 extended source character가 external identifier의 유의미한 초기 문자 수 계산에 어떻게 반영되는지(5.2.4.1).

(9) type의 representation에 관한 많은 측면(6.2.6).

(10) structure나 union에 값을 저장할 때 padding byte의 값(6.2.6.1).

(11) union의 마지막으로 저장된 member 이외의 member에 대응하는 byte들의 값(6.2.6.1).

(12) 하나의 값에 대해 object representation이 둘 이상인 객체에 값을 저장할 때 사용되는 representation(6.2.6.1).

(13) integer representation의 모든 padding bit의 값(6.2.6.2).

(14) 두 string literal이 서로 다른 배열을 생성하는지 여부(6.4.5).

(15) subexpression의 평가 순서와 side effect 발생 순서. 단 function-call `()`, `&&`, `||`, `?:`, comma operator에 대해 지정된 경우는 제외한다(6.5).

(16) function call에서 function designator, 인수, 인수 내부 subexpression이 평가되는 순서(6.5.2.2).

(17) compound literal initialization list expression 사이의 side effect 순서(6.5.2.5).

(18) assignment operator의 피연산자들이 평가되는 순서(6.5.16).

(19) bit-field를 담기 위해 할당된 addressable storage unit의 alignment(6.7.2.1).

(20) `inline` 함수 호출이 `inline` 정의를 사용하는지, external definition을 사용하는지(6.7.4).

(21) size expression이 `sizeof` operator의 피연산자 일부일 때, 그 size expression의 값 변경이 operator 결과에 영향을 주지 않는 경우 size expression이 평가되는지 여부(6.7.6.2).

(22) initializer 안의 initialization list expression들 사이에서 side effect가 발생하는 순서(6.7.10).

(23) function parameter를 위한 storage layout(6.9.1).

(24) 완전히 확장된 macro replacement list의 마지막 preprocessing token이 function-like macro name이고, source file의 다음 preprocessing token이 `(`이며, 그 macro의 완전 확장 결과가 다시 첫 번째 macro의 이름으로 끝나고 source file의 다음 preprocessing token이 다시 `(`일 때, 이를 nested replacement로 볼지 여부(6.10.4).

(25) macro substitution 중 `#` 및 `##` 연산이 평가되는 순서(6.10.4.2, 6.10.4.3).

(26) 여러 physical line에 걸친 preprocessing token, 특히 `__LINE__`의 line number(6.10.5).

(27) 여러 physical line에 걸친 preprocessing directive의 line number(6.10.5).

(28) 여러 physical 또는 logical line에 걸친 macro invocation의 line number(6.10.5).

(29) `#line __LINE__` 형태 directive 다음 줄의 line number(6.10.5).

(30) `FENV_ACCESS "off"`로 번역된 프로그램 부분에서 `"on"`으로 번역된 부분으로 실행이 넘어갈 때 floating-point status flag의 상태(7.6.1).

(31) `feraiseexcept`가 floating-point exception을 raise하는 순서. 단 F.8.6에서 달리 말한 경우는 제외한다(7.6.4.3).

(32) `math_errhandling`이 macro인지 external linkage를 갖는 identifier인지(7.12).

(33) 지정된 값이 부동소수점 수가 아닐 때 `frexp` 함수의 결과(7.12.6.7).

(34) 올바른 값이 반환형의 범위를 벗어날 때 `ilogb` 함수의 수치 결과(7.12.6.8, F.10.3.8).

(35) 값이 범위를 벗어날 때 반올림 결과(7.12.9.5, 7.12.9.7, F.10.6.5).

(36) `y`가 0일 때 `remquo` 함수가 `quo`가 가리키는 객체에 저장하는 값(7.12.10.3).

(37) semantic type보다 넓은 format으로 표현된 comparison macro 인수가 semantic type으로 변환되는지 여부(7.12.17).

(38) `setjmp`가 macro인지 external linkage를 갖는 identifier인지(7.13).

(39) `va_copy`와 `va_end`가 macro인지 external linkage를 갖는 identifier인지(7.16.1).

(40) 비정규화 부동소수점 수를 `a` 또는 `A` conversion specifier로 출력할 때 소수점 앞 hexadecimal digit(7.23.6.1, 7.31.2.1).

(41) text stream에 대해 `ungetc`, 또는 어떤 stream에 대해서든 `ungetwc`를 성공적으로 호출한 뒤, push-back된 문자가 모두 읽히거나 폐기될 때까지의 file position indicator 값(7.23.7.10, 7.31.3.10).

(42) `fgetpos` 함수가 저장하는 값의 세부 사항(7.23.9.1).

(43) text stream에 대해 `ftell` 함수가 반환하는 값의 세부 사항(7.23.9.4).

(44) `strtod`, `strtof`, `strtold`, `wcstod`, `wcstof`, `wcstold` 함수가 minus sign이 붙은 시퀀스를 직접 음수로 변환하는지, 아니면 대응하는 unsigned sequence를 변환한 결과에 음수를 취하는 방식인지(7.24.1.5, 7.31.4.1.2).

(45) 연속된 `calloc`, `malloc`, `realloc`, `aligned_alloc` 호출로 할당된 storage의 순서와 연속성(7.24.3).

(46) `calloc`, `malloc`, `realloc`, `aligned_alloc`에 0 byte를 요청했을 때, 성공한 호출이 할당하는 storage 양(7.24.3).

(47) `exit` 함수가 호출되기 전에 일어나지 않은 `atexit` 함수 호출이 성공하는지 여부(7.24.4.2).

(48) `quick_exit` 함수가 호출되기 전에 일어나지 않은 `at_quick_exit` 함수 호출이 성공하는지 여부(7.24.4.3).

(49) `bsearch` 함수가 동등하다고 비교되는 두 원소 중 어느 것을 매치하는지(7.24.5.1).

(50) `qsort` 함수로 정렬된 배열에서 동등하다고 비교되는 두 원소의 순서(7.24.5.2).

(51) `thrd_exit`가 destructor를 호출하는 순서(7.28.5.5).

(52) 다른 thread가 destructor를 실행하는 동안 key에 대해 `tss_delete`를 호출하면, 그 thread에서 그 key와 연관된 destructor 호출 횟수에 영향을 주는지 여부(7.28.6.2).

(53) `time` 함수가 반환하는 calendar time의 encoding(7.29.2.5).

(54) 변환 중인 time value 가운데 하나라도 정상 범위를 벗어나면 `strftime` 또는 `wcsftime` 함수가 저장하는 문자들(7.29.3.5, 7.31.5.1).

(55) 7.31.2 또는 7.31.5의 함수 형식 문자열에 extended character set의 member에 대응하지 않는 `wchar_t` 값이 나타나고, 지정된 의미론이 그 값을 `wcrtomb`로 처리하도록 요구하지 않을 때 encoding error가 발생하는지 여부(7.31.1).

(56) encoding error 발생 후의 conversion state(7.31.6.3.2, 7.31.6.3.3, 7.31.6.4.1, 7.31.6.4.2, 7.30.1.1, 7.30.1.2, 7.30.1.3, 7.30.1.4, 7.30.1.5, 7.30.1.6).

(57) IEC 60559 floating to integer conversion 중 `"invalid"` floating-point exception이 raise될 때의 결과값(F.4).

(58) 정수가 아닌 IEC 60559 floating value를 integer로 변환할 때 `"inexact"` floating-point exception이 raise되는지 여부(F.4).

(59) IEC 60559 conformant implementation에서 `<math.h>`의 library function이 `"inexact"` floating-point exception을 raise하는지 여부와 그 시점(F.10).

(60) IEC 60559 conformant implementation에서 `<math.h>`의 library function이 부당한 `"underflow"` floating-point exception을 raise하는지 여부와 그 시점(F.10).

(61) NaN 또는 infinity에 대해 `frexp`가 저장하는 exponent 값(F.10.3.7).

(62) 반올림된 값이 반환형의 범위를 벗어날 때 `lrint`, `llrint`, `lround`, `llround` 함수가 반환하는 수치 결과(F.10.6.5, F.10.6.7).

(63) IEC 60559 compatible implementation에서 특정 special case에 대한 여러 math function의 complex result 중 한 부분의 부호(G.6.1.1, G.6.2.2, G.6.2.3, G.6.2.4, G.6.2.5, G.6.2.6, G.6.3.1, G.6.4.2).

### J.2 Undefined behavior

1 다음 상황에서는 동작이 undefined이다.

(1) constraint 밖에 나타나는 `"shall"` 또는 `"shall not"` 요구사항을 위반하는 경우(Clause 4).

(2) 비어 있지 않은 source file이, 바로 앞이 backslash 문자가 아닌 new-line 문자로 끝나지 않거나 partial preprocessing token 또는 comment로 끝나는 경우(5.1.1.2).

(3) token concatenation이 universal character name 문법에 맞는 character sequence를 만들어 내는 경우(5.1.1.2).

(4) hosted environment의 프로그램이 지정된 형태 중 하나로 `main` 함수를 정의하지 않는 경우(5.1.2.2.1).

(5) 프로그램 실행에 data race가 포함되는 경우(5.1.2.4).

(6) basic source character set에 속하지 않는 문자가 source file에서 발견되는데, identifier, character constant, string literal, header name, comment, 또는 token으로 변환되지 않는 preprocessing token 안이 아닌 경우(5.2.1).

(7) identifier, comment, string literal, character constant, header name에 잘못된 multibyte character가 포함되거나 initial shift state에서 시작하고 끝나지 않는 경우(5.2.1.1).

(8) 같은 identifier가 같은 translation unit 안에서 internal linkage와 external linkage를 모두 갖는 경우(6.2.2).

(9) 객체의 lifetime 밖에서 그 객체를 참조하는 경우(6.2.4).

(10) lifetime이 끝난 객체를 가리키는 pointer의 값을 사용하는 경우(6.2.4).

(11) automatic storage duration을 갖는 객체가 indeterminate representation을 가진 상태에서 그 값을 사용하는 경우(6.2.4, 6.7.10, 6.8).

(12) character type이 아닌 lvalue expression으로 non-value representation을 읽는 경우(6.2.6.1).

(13) character type이 아닌 lvalue expression을 사용하여 객체의 일부를 수정하는 side effect가 non-value representation을 만들어 내는 경우(6.2.6.1).

(14) 같은 object 또는 function에 대한 두 declaration이 호환되지 않는 type을 지정하는 경우(6.2.7).

(15) 크기를 지정하는 expression이 평가되지 않는 variable length array type으로부터 composite type을 형성해야 하는 프로그램인 경우(6.2.7).

(16) 정수형으로의 변환 또는 정수형에서의 변환이 표현 가능한 범위를 벗어난 값을 만들어 내는 경우(6.3.1.4).

(17) 한 real floating type을 다른 형으로 demotion했을 때 표현 가능한 범위를 벗어난 값을 만들어 내는 경우(6.3.1.5).

(18) 평가된 lvalue가 객체를 지시하지 않는 경우(6.3.2.1).

(19) 불완전형을 갖는 non-array lvalue가, 지시된 객체의 값이 필요한 문맥에서 사용되는 경우(6.3.2.1).

(20) `register` storage class로 선언될 수도 있었던 automatic storage duration 객체를 지시하는 lvalue가, 그 객체가 초기화되지 않았는데도 지시된 객체의 값이 필요한 문맥에서 사용되는 경우(6.3.2.1).

(21) array type의 lvalue가 배열의 첫 요소를 가리키는 pointer로 변환되는데, 그 array object가 `register` storage class를 갖는 경우(6.3.2.1).

(22) `void` expression의 값을 사용하려 하거나, `void` expression에 대해 암묵적 또는 명시적 변환(`void`로의 변환 제외)을 적용하는 경우(6.3.2.2).

(23) pointer를 integer type으로 변환했을 때 표현 가능한 범위를 벗어난 값을 만들어 내는 경우(6.3.2.3).

(24) 두 pointer type 사이의 변환이 alignment가 잘못된 결과를 만들어 내는 경우(6.3.2.3).

(25) 참조된 type과 호환되지 않는 type의 함수를 호출하는 데 pointer를 사용하는 경우(6.3.2.3).

(26) tokenization 중 logical source line에서 짝이 맞지 않는 `'` 또는 `"` 문자를 만나는 경우(6.4).

(27) reserved keyword token을 translation phase 7 또는 8에서 keyword 이외의 목적으로 사용하는 경우(6.4.1).

(28) identifier 안의 universal character name이 encoding이 지정된 범위 가운데 하나에 속하는 문자를 가리키지 않는 경우(6.4.2.1).

(29) identifier의 첫 문자가 숫자를 가리키는 universal character name인 경우(6.4.2.1).

(30) 두 identifier가 중요하지 않은 문자만 다르고 나머지는 같은 경우(6.4.2.1).

(31) identifier `__func__`를 명시적으로 선언하는 경우(6.4.2.2).

(32) string literal을 수정하려고 하는 경우(6.4.5).

(33) header name preprocessing token에서 `<`와 `>` 사이에 문자 `'`, `\`, `"`, `//`, `/*`가 나타나거나, `"` 사이에 문자 `'`, `\`, `//`, `/*`가 나타나는 경우(6.4.7).

(34) scalar object에 대한 side effect가, 같은 scalar object에 대한 다른 side effect 또는 그 scalar object의 값을 사용하는 value computation과 unsequenced 관계인 경우(6.5).

(35) expression 평가 중 exceptional condition이 발생하는 경우(6.5).

(36) 객체의 저장된 값을 허용되는 type의 lvalue가 아닌 다른 방식으로 접근하는 경우(6.5).

(37) 호출된 함수를 나타내는 expression이 가리키는 type과 호환되지 않는 type으로 함수가 정의된 경우(6.5.2.2).

(38) atomic structure 또는 union의 member에 접근하는 경우(6.5.2.3).

(39) 단항 `*` operator의 피연산자가 잘못된 값을 갖는 경우(6.5.3.2).

(40) pointer를 integer type이나 pointer type 이외의 형으로 변환하는 경우(6.5.4).

(41) `/` 또는 `%` operator의 두 번째 피연산자 값이 0인 경우(6.5.5).

(42) 몫 `a/b`를 표현할 수 없는 경우, `a/b`와 `a%b` 둘 다의 동작(6.5.5).

(43) 배열 객체 내부 또는 그 바로 뒤를 가리키는 pointer와 정수형의 덧셈 또는 뺄셈이, 같은 배열 객체 내부 또는 그 바로 뒤를 가리키지 않는 결과를 만드는 경우(6.5.6).

(44) 배열 객체 내부 또는 그 바로 뒤를 가리키는 pointer와 정수형의 덧셈 또는 뺄셈이, 배열 바로 뒤를 가리키는 결과를 만들고 그 결과를 평가되는 단항 `*` operator의 피연산자로 사용하는 경우(6.5.6).

(45) 같은 배열 객체 내부 또는 그 바로 뒤를 가리키지 않는 pointer끼리 뺄셈하는 경우(6.5.6).

(46) 배열 첨자가 범위를 벗어나는 경우. 선언이 `int a[4][5]`일 때 lvalue expression `a[1][7]`처럼, 겉보기에는 객체에 접근 가능해 보여도 마찬가지다(6.5.6).

(47) 두 pointer를 뺀 결과가 `ptrdiff_t`형 객체에 표현 가능하지 않은 경우(6.5.6).

(48) expression을 음수만큼, 또는 promoted expression의 폭 이상만큼 shift하는 경우(6.5.7).

(49) signed promoted type의 expression을 left-shift하는데, expression 값이 음수이거나 shift 결과가 promoted type으로 표현될 수 없는 경우(6.5.7).

(50) 같은 aggregate 또는 union을 가리키지 않는 pointer들(또는 같은 배열의 바로 뒤를 가리키는 경우)이 relational operator로 비교되는 경우(6.5.8).

(51) 객체를 부정확하게 겹치는 객체에 대입하거나, 호환되지 않는 type의 정확히 겹치는 객체에 대입하는 경우(6.5.16.1).

(52) integer constant expression이어야 하는 expression이 integer type이 아니거나, 피연산자가 integer constant, enumeration constant, character constant, predefined constant, 결과가 integer constant인 `sizeof` expression, `alignof` expression, 또는 즉시 cast된 floating constant가 아니거나, (`sizeof`와 `alignof`의 피연산자 안을 제외하고) arithmetic type을 integer type으로 변환하는 것 이외의 cast를 포함하는 경우(6.6).

(53) initializer 안의 constant expression이 arithmetic constant expression, null pointer constant, address constant, 또는 complete object type에 대한 address constant에 integer constant expression을 더하거나 뺀 값 가운데 하나가 아니거나, 그렇게 평가되지 않는 경우(6.6).

(54) arithmetic constant expression이 arithmetic type이 아니거나, 피연산자가 integer constant, floating constant, enumeration constant, character constant, predefined constant, 결과가 integer constant인 `sizeof` expression, 또는 `alignof` expression이 아니거나, (`sizeof` 또는 `alignof`의 피연산자 안을 제외하고) arithmetic type을 arithmetic type으로 변환하는 것 이외의 cast를 포함하는 경우(6.6).

(55) 주소 상수를 만드는 과정에서 array-subscript `[]`, member-access `.` 또는 `->`, address `&`, indirection `*` operator, 또는 pointer cast를 통해 객체의 값에 접근하는 경우(6.6).

(56) linkage가 없는 객체 identifier가 선언되는데, 그 declarator 뒤 또는 initializer가 있는 경우 init-declarator 뒤에서 그 객체의 type이 불완전형인 경우(6.7).

(57) block scope에서 `extern` 이외의 explicit storage-class specifier를 갖는 함수가 선언되는 경우(6.7.1).

(58) structure 또는 union이 named member 하나 없이 정의되는 경우. anonymous structure와 union을 통해 간접 지정된 member도 포함한다(6.7.2.1).

(59) referenced object가 해당 flexible array member에 대해 어떤 element도 제공하지 않을 때, 그 structure의 flexible array member에 접근하거나 그 바로 뒤를 가리키는 pointer를 생성하려는 경우(6.7.2.1).

(60) complete type이 필요할 때, 불완전한 structure 또는 union type이 같은 scope 안에서 내용을 정의하는 동일 tag의 다른 declaration로 완성되지 않는 경우(6.7.2.3).

(61) `const` 한정 type으로 정의된 객체를 non-`const` 한정 type의 lvalue를 통해 수정하려는 경우(6.7.3).

(62) `volatile` 한정 type으로 정의된 객체를 non-`volatile` 한정 type의 lvalue를 통해 참조하려는 경우(6.7.3).

(63) function type의 specification이 어떤 type qualifier라도 포함하는 경우(6.7.3).

(64) 호환되어야 하는 두 qualified type이 호환 가능한 type의 동일한 qualifier 버전을 갖지 않는 경우(6.7.3).

(65) 수정된 객체가 `const`-qualified type에 대한 `restrict`-qualified pointer를 통해 접근되거나, 둘 다 같은 객체에 기반하지 않은 `restrict`-qualified pointer와 다른 pointer를 통해 접근되는 경우(6.7.3.1).

(66) `restrict`-qualified pointer에, 다른 restricted pointer에 기반한 값을 대입하는데, 그 관련 block이 이 pointer의 관련 block보다 먼저 실행을 시작하지도 않았고 대입 전에 끝나지도 않은 경우(6.7.3.1).

(67) external linkage를 갖는 함수가 `inline` function specifier로 선언되지만, 같은 translation unit에서 그 함수가 정의되지 않는 경우(6.7.4).

(68) `_Noreturn` function specifier로 선언된 함수가 caller로 반환하는 경우(6.7.4).

(69) 객체 정의에 alignment specifier가 있는데, 그 객체의 다른 declaration이 다른 alignment specifier를 갖는 경우(6.7.5).

(70) 서로 다른 translation unit에 있는 객체 declaration들이 서로 다른 alignment specifier를 갖는 경우(6.7.5).

(71) 호환되어야 하는 두 pointer type이 동일하게 한정되지 않았거나, compatible type에 대한 pointer가 아닌 경우(6.7.6.1).

(72) array declaration의 size expression이 constant expression이 아니고, 프로그램 실행 시 0 이하의 값으로 평가되는 경우(6.7.6.2).

(73) 두 array type이 호환되어야 하는 문맥에서, element type이 호환되지 않거나 size specifier가 서로 다른 값으로 평가되는 경우(6.7.6.2).

(74) array parameter declaration이 `[`와 `]` 사이에 keyword `static`을 포함하는데, 대응하는 argument가 지정된 개수 이상의 element를 가진 배열의 첫 element에 대한 접근을 제공하지 않는 경우(6.7.6.3).

(75) storage-class specifier 또는 type qualifier가 function parameter type list의 keyword `void`를 수식하는 경우(6.7.6.3).

(76) 두 function type이 호환되어야 하는 문맥에서, 반환형이 호환되지 않거나 parameter들이 ellipsis terminator의 사용 또는 parameter 개수와 type( parameter type list가 없을 때는 default argument promotion 이후 기준)에 대해 일치하지 않는 경우(6.7.6.3).

(77) type이 추론되는 declaration이 pointer, array, 또는 function declarator를 포함하는 경우(6.7.9).

(78) type이 추론되는 declaration이 declarator를 하나도 포함하지 않거나 둘 이상 포함하는 경우(6.7.9).

(79) structure 또는 union의 unnamed member 값을 사용하는 경우(6.7.10).

(80) scalar의 initializer가 단일 expression도 아니고 braces로 둘러싸인 단일 expression도 아닌 경우(6.7.10).

(81) automatic storage duration을 갖는 structure 또는 union 객체의 initializer가 initializer list도 아니고, compatible structure 또는 union type을 갖는 단일 expression도 아닌 경우(6.7.10).

(82) string literal로 초기화되는 array를 제외한 aggregate 또는 union의 initializer가, 그 element 또는 member를 위한 braces로 둘러싸인 initializer list가 아닌 경우(6.7.10).

(83) asserted property를 가지지 않는 function definition이, `unsequenced` 또는 `reproducible` attribute를 가진 type의 function declaration 또는 function pointer에 의해 호출되는 경우(6.7.12.7).

(84) external linkage를 갖는 identifier가 사용되지만, 프로그램 안에 그 identifier에 대한 정확히 하나의 external definition이 존재하지 않거나, 그 identifier가 사용되지 않는데 여러 external definition이 존재하는 경우(6.9).

(85) 가변 인수를 받는 함수가 ellipsis 표기로 끝나는 parameter type list 없이 정의되는 경우(6.9.1).

(86) 함수를 끝내는 `}`에 도달하고, caller가 그 함수 호출의 값을 사용하는 경우(6.9.1).

(87) internal linkage와 incomplete type을 갖는 객체 identifier가 tentative definition으로 선언되는 경우(6.9.2).

(88) non-directive preprocessing directive가 실행되는 경우(6.10).

(89) `defined` token이 `#if` 또는 `#elif` preprocessing directive의 확장 과정에서 생성되거나, unary operator `defined`의 사용이 macro replacement 전에 지정된 두 형태 가운데 어느 것과도 맞지 않는 경우(6.10.1).

(90) 확장 후의 `#include` preprocessing directive가 두 가지 header name 형식 가운데 어느 것과도 맞지 않는 경우(6.10.2).

(91) `#include` preprocessing directive 안의 character sequence가 문자로 시작하지 않는 경우(6.10.2).

(92) macro argument 목록 안에, 그렇지 않았다면 preprocessing directive로 동작했을 preprocessing token sequence가 존재하는 경우(6.10.4).

(93) preprocessing operator `#`의 결과가 유효한 character string literal이 아닌 경우(6.10.4.2).

(94) preprocessing operator `##`의 결과가 유효한 preprocessing token이 아닌 경우(6.10.4.3).

(95) 확장 후의 `#line` preprocessing directive가 잘 정의된 두 형태 가운데 어느 것과도 맞지 않거나, 그 digit sequence가 0 또는 2147483647보다 큰 수를 지정하는 경우(6.10.5).

(96) 번역 실패나 다른 undefined behavior를 일으킨다고 문서화된 non-STDC `#pragma` preprocessing directive를 만나는 경우(6.10.7).

(97) `#pragma STDC` preprocessing directive가 잘 정의된 형태 가운데 어느 것과도 맞지 않는 경우(6.10.7).

(98) predefined macro의 이름이나 identifier `defined`가 `#define` 또는 `#undef` preprocessing directive의 대상이 되는 경우(6.10.9).

(99) 명시적으로 허용된 경우(`memmove` 등)를 제외하고, library function을 사용해 객체를 겹치는 객체로 복사하려는 경우(Clause 7).

(100) implementation의 일부로 제공되지 않은 파일이, standard header 가운데 하나와 같은 이름으로 included source file 탐색 대상 standard location에 놓이는 경우(7.1.2).

(101) external declaration 또는 definition 안에서 header가 include되는 경우(7.1.2).

(102) 어떤 standard header에 의해 선언되거나 정의된다고 지정된 function, object, type, macro를, 그것을 선언하거나 정의하는 header를 include하기 전에 사용하는 경우(7.1.2).

(103) keyword와 같은 이름의 macro가 정의된 상태에서 standard header를 include하는 경우(7.1.2).

(104) 프로그램이 standard header를 거치지 않고 library function을 직접 선언하려 하지만, 그 declaration이 external linkage를 갖지 않는 경우(7.1.2).

(105) 7.1.4에서 허용한 경우를 제외하고, 프로그램이 reserved identifier를 선언하거나 정의하는 경우(7.1.3).

(106) 이름이 underscore 뒤에 uppercase letter 또는 another underscore로 시작하는 macro의 정의를 프로그램이 제거하는 경우(7.1.3).

(107) library function의 인수가 잘못된 값을 가지거나, variable number of arguments를 받는 함수가 예상하지 않은 type을 갖는 경우(7.1.4).

(108) library function의 array parameter에 전달된 pointer가, 모든 address computation과 object access가 유효하도록 하는 값을 갖지 않는 경우(7.1.4).

(109) 실제 함수에 접근하려고 `assert`의 macro definition을 억제하는 경우(7.2).

(110) `assert` macro의 인수가 scalar type이 아닌 경우(7.2).

(111) `CX_LIMITED_RANGE`, `FENV_ACCESS`, `FP_CONTRACT` pragma를 모든 external declaration 바깥이나 compound statement 내부의 모든 명시적 declaration과 statement 앞 이외의 문맥에서 사용하는 경우(7.3.4, 7.6.1, 7.12.2).

(112) character handling function의 인수 값이 `EOF` 값과 같지도 않고 `unsigned char`로 표현 가능하지도 않은 경우(7.4).

(113) 실제 객체에 접근하려고 `errno`의 macro definition을 억제하거나, 프로그램이 `errno`라는 이름의 identifier를 정의하는 경우(7.5).

(114) 프로그램 일부가 floating-point status flag를 검사하거나, floating-point control mode를 설정하거나, non-default mode setting 아래에서 실행되는데, `FENV_ACCESS` pragma 상태 `"off"`로 번역된 경우(7.6.1).

(115) floating-point status flag에 접근하는 함수들 가운데 하나에 전달하는 exception-mask 인수가, floating-point exception macro들의 bitwise OR로 얻은 값이 아닌 0이 아닌 값을 갖는 경우(7.6.4).

(116) `fegetexceptflag` 호출로 제공된 대응 `fexcept_t` 객체 값에 지정되지 않았던 floating-point status flag를 설정하는 데 `fesetexceptflag` 함수를 사용하는 경우(7.6.4.5).

(117) `fesetenv` 또는 `feupdateenv`의 인수가 `fegetenv` 또는 `feholdexcept` 호출로 설정된 객체도 아니고 environment macro도 아닌 경우(7.6.6.3, 7.6.6.4).

(118) integer arithmetic 또는 conversion function의 결과값이 표현될 수 없는 경우(7.8.2.1, 7.8.2.2, 7.8.2.3, 7.8.2.4, 7.24.6.1, 7.24.6.2, 7.24.1).

(119) 프로그램이 `setlocale` 함수가 반환한 값이 가리키는 string을 수정하는 경우(7.11.1.1).

(120) `setlocale` 함수가 반환한 pointer를 이후의 함수 호출 뒤에, 또는 호출한 thread가 종료된 뒤에 사용하는 경우(7.11.1.1).

(121) 프로그램이 `localeconv` 함수가 반환한 값이 가리키는 structure를 수정하는 경우(7.11.2.1).

(122) `math_errhandling`의 macro definition을 억제하거나, 프로그램이 `math_errhandling`이라는 이름의 identifier를 정의하는 경우(7.12).

(123) floating-point classification 또는 comparison macro의 인수가 real floating type이 아닌 경우(7.12.3, 7.12.17).

(124) 실제 함수에 접근하려고 `setjmp`의 macro definition을 억제하거나, 프로그램이 `setjmp`라는 이름의 external identifier를 정의하는 경우(7.13).

(125) 허용된 문맥 이외에서 `setjmp` macro 호출이 일어나는 경우(7.13.2.1).

(126) 존재하지 않는 environment를 복원하기 위해 `longjmp` 함수가 호출되는 경우(7.13.2.1).

(127) `longjmp` 이후, 대응하는 `setjmp` macro 호출을 포함하는 함수에 지역적인 automatic storage duration 객체 가운데 `volatile` 한정이 없고, `setjmp` 호출과 `longjmp` 호출 사이에 값이 바뀐 객체의 값을 접근하려는 경우(7.13.2.1).

(128) 잘못된 signal handler function pointer를 프로그램이 지정하는 경우(7.14.1.1).

(129) signal이 computational exception에 해당했는데 signal handler가 return하는 경우(7.14.1.1).

(130) `SIGFPE`, `SIGILL`, `SIGSEGV`, 또는 computational exception에 해당하는 다른 implementation-defined value에 응답하여 호출된 signal handler가 return하는 경우(7.14.1.1).

(131) `abort` 또는 `raise` 함수 호출의 결과로 signal이 발생했고, signal handler가 `raise` 함수를 호출하는 경우(7.14.1.1).

(132) `abort` 또는 `raise` 호출의 결과가 아닌 signal이 발생했고, 대응하는 signal handler가 `volatile sig_atomic_t`로 선언된 객체에 값을 대입하는 경우를 제외하고 lock-free atomic object가 아닌 static 또는 thread storage duration 객체를 참조하거나, `abort`, `_Exit`, `quick_exit`, `<stdatomic.h>`의 함수들(명시적으로 달리 규정한 경우 제외, atomic 인수가 lock-free일 때), 어떤 atomic 인수에 대해서든 `atomic_is_lock_free`, 또는 동일 signal number에 대한 `signal` 함수 이외의 어떤 standard library function이라도 호출하는 경우(7.14.1.1).

(133) `abort` 또는 `raise` 호출의 결과가 아닌 signal이 발생했고, 대응 signal handler가 `signal` 함수 호출에서 `SIG_ERR`를 얻은 뒤에 `errno` 값을 참조하는 경우(7.14.1.1).

(134) asynchronous signal handler가 signal을 생성하는 경우(7.14.1.1).

(135) multi-threaded program에서 `signal` 함수를 사용하는 경우(7.14.1.1).

(136) variable number of arguments를 받는 함수가, 적절히 선언되고 초기화된 `va_list` 객체를 통하지 않거나 `va_start` macro 호출 전에 가변 인수에 접근하려는 경우(7.16, 7.16.1.1, 7.16.1.4).

(137) `va_arg` macro가, 같은 parameter로 `va_arg` macro를 호출한 함수에 전달된 parameter `ap`를 사용해 다시 호출되는 경우(7.16).

(138) 실제 함수에 접근하려고 `va_start`, `va_arg`, `va_copy`, `va_end`의 macro definition을 억제하거나, 프로그램이 `va_copy` 또는 `va_end`라는 이름의 external identifier를 정의하는 경우(7.16.1).

(139) 같은 함수에서 `va_start` 또는 `va_copy` macro 호출에 대응하는 `va_end` macro 호출이 없거나 그 반대인 경우(7.16.1, 7.16.1.2, 7.16.1.3, 7.16.1.4).

(140) `va_arg` macro의 type parameter가, 그 type의 객체에 대한 pointer를 단순히 `*`를 postfix하는 방식으로 얻을 수 없는 경우(7.16.1.1).

(141) 실제 다음 인수가 없는데 `va_arg` macro가 호출되거나, 몇몇 예외를 제외하고 지정한 type이 실제 다음 인수의 promoted type과 호환되지 않는 경우(7.16.1.1).

(142) 정수 expression 형태의 null pointer constant를 `...` 함수 인수로 사용한 뒤, 이를 `void *`나 `char *`로 해석하는 경우(7.16.1.1).

(143) `va_end` macro 호출 없이, 이미 `va_copy` 또는 `va_start`로 초기화된 `va_list`를 다시 초기화하기 위해 `va_copy` 또는 `va_start`를 호출하는 경우(7.16.1.2, 7.16.1.4).

(144) 실제 함수에 접근하려고 generic function의 macro definition을 억제하는 경우(7.17.1, 7.18).

(145) `offsetof` macro의 type parameter가 새로운 type을 정의하는 경우(7.21).

(146) 프로그램 실행이 `unreachable()` macro 호출에 도달하는 경우(7.21.1).

(147) non-null pointer의 byte를 임의로 복사하거나 바꾸거나, 또는 그 pointer로부터 `nullptr_t` 객체로 복사한 뒤 그 객체를 읽는 경우(7.21.2).

(148) `offsetof` macro의 member-designator parameter가, type parameter에 대해 `.` operator의 올바른 오른쪽 피연산자가 아니거나 bit-field를 가리키는 경우(7.21).

(149) integer-constant macro의 인수가 decimal, octal, hexadecimal constant가 아니거나, 대응하는 type의 한계를 넘는 값을 갖는 경우(7.22.4).

(150) byte input/output function을 wide-oriented stream에 적용하거나, wide character input/output function을 byte-oriented stream에 적용하는 경우(7.23.2).

(151) wide-oriented stream에 가장 최근에 기록된 wide character를 넘어서는 파일의 어떤 부분이라도 사용하는 경우(7.23.2).

(152) 연관된 파일이 닫힌 뒤에 `FILE` 객체에 대한 pointer 값을 사용하는 경우(7.23.3).

(153) `fflush` 함수의 stream이 input stream을 가리키거나, 가장 최근 연산이 input이었던 update stream을 가리키는 경우(7.23.5.2).

(154) `fopen` 함수 호출에서 `mode` 인수가 가리키는 string이 지정된 character sequence 가운데 하나와 정확히 일치하지 않는 경우(7.23.5.3).

(155) update stream에 대한 output 연산 뒤에 `fflush` 또는 file positioning function 호출 없이 input 연산이 이어지거나, update stream에 대한 input 연산 뒤에 file positioning function 호출을 사이에 두고 output 연산이 이어지는 경우(7.23.5.3).

(156) `setvbuf` 함수 호출에 제공한 배열의 내용을 사용하려는 경우(7.23.5.6).

(157) formatted input/output function 가운데 하나를 호출할 때 format에 비해 인수가 부족하거나, 인수의 type이 적절하지 않은 경우(7.23.6.1, 7.23.6.2, 7.31.2.1, 7.31.2.2).

(158) formatted input/output function 가운데 하나 또는 `strftime`, `wcsftime`의 호출에서 format이 initial shift state에서 시작하고 끝나는 유효한 multibyte character sequence가 아닌 경우(7.23.6.1, 7.23.6.2, 7.29.3.5, 7.31.2.1, 7.31.2.2, 7.31.5.1).

(159) formatted output function 가운데 하나의 호출에서, 설명되지 않은 conversion specifier에 precision이 나타나는 경우(7.23.6.1, 7.31.2.1).

(160) formatted output function의 conversion specification이 argument-supplied field width 또는 precision을 나타내기 위해 asterisk를 사용하는데, 대응하는 인수가 제공되지 않는 경우(7.23.6.1, 7.31.2.1).

(161) formatted output function의 conversion specification이 설명되지 않은 conversion specifier와 함께 `#` 또는 `0` flag를 사용하는 경우(7.23.6.1, 7.31.2.1).

(162) formatted input/output function 가운데 하나의 conversion specification이, 설명되지 않은 conversion specifier와 함께 length modifier를 사용하는 경우(7.23.6.1, 7.23.6.2, 7.31.2.1, 7.31.2.2).

(163) formatted output function 가운데 하나에서 `s` conversion specifier를 만났는데, 인수에 null terminator가 없는 경우. 단 precision이 지정되어 null termination이 필요 없을 때는 제외한다(7.23.6.1, 7.31.2.1).

(164) formatted input/output function 가운데 하나의 `n` conversion specification이 flag, assignment-suppressing character, field width, precision 가운데 하나라도 포함하는 경우(7.23.6.1, 7.23.6.2, 7.31.2.1, 7.31.2.2).

(165) formatted input/output function 가운데 하나에서 `%` conversion specifier를 만났는데, complete conversion specification이 정확히 `%%`가 아닌 경우(7.23.6.1, 7.23.6.2, 7.31.2.1, 7.31.2.2).

(166) formatted input/output function 가운데 하나, 또는 `strftime`, `wcsftime` 함수의 format에서 잘못된 conversion specification을 발견하는 경우(7.23.6.1, 7.23.6.2, 7.29.3.5, 7.31.2.1, 7.31.2.2, 7.31.5.1).

(167) formatted output function이 전송한 문자 또는 wide character 수(또는 배열에 기록했거나 기록했을 수가)가 `INT_MAX`보다 큰 경우(7.23.6.1, 7.31.2.1).

(168) formatted input function이 대입한 input item 수가 `INT_MAX`보다 큰 경우(7.23.6.2, 7.31.2.2).

(169) formatted input function 가운데 하나에 의한 변환 결과가 대응 객체에 표현될 수 없거나, 받는 객체가 적절한 type을 갖지 않는 경우(7.23.6.2, 7.31.2.2).

(170) formatted input function 가운데 하나에서 `c`, `s`, 또는 `[` conversion specifier를 만났는데, 대응 인수가 가리키는 배열이 입력 시퀀스( `s` 또는 `[`이면 null terminator 포함)를 수용할 만큼 충분히 크지 않은 경우(7.23.6.2, 7.31.2.2).

(171) formatted input function 가운데 하나에서 `l` qualifier가 붙은 `c`, `s`, 또는 `[` conversion specifier를 만났는데, 입력이 initial shift state에서 시작하는 유효한 multibyte character sequence가 아닌 경우(7.23.6.2, 7.31.2.2).

(172) formatted input function 가운데 하나에서 `%p` 변환에 대한 input item이 같은 프로그램 실행 중 앞서 변환된 값이 아닌 경우(7.23.6.2, 7.31.2.2).

(173) `vfprintf`, `vfscanf`, `vprintf`, `vscanf`, `vsnprintf`, `vsprintf`, `vsscanf`, `vfwprintf`, `vfwscanf`, `vswprintf`, `vswscanf`, `vwprintf`, `vwscanf` 함수가 잘못 초기화된 `va_list` 인수로 호출되거나, 함수가 반환한 뒤에도(`va_end` 호출은 제외) 그 인수를 사용하는 경우(7.23.6.8, 7.23.6.9, 7.23.6.10, 7.23.6.11, 7.23.6.12, 7.23.6.13, 7.23.6.14, 7.31.2.5, 7.31.2.6, 7.31.2.7, 7.31.2.8, 7.31.2.9, 7.31.2.10).

(174) `fgets` 또는 `fgetws` 함수 호출에 제공한 배열의 내용을, read error가 발생한 뒤 사용하는 경우(7.23.7.2, 7.31.3.2).

(175) binary stream의 file position indicator를, 호출 전 값이 0이었던 상태에서 `ungetc`를 호출한 뒤 사용하는 경우(7.23.7.10).

(176) `fread` 또는 `fwrite` 함수 호출 중 error가 발생한 뒤 stream의 file position indicator를 사용하는 경우(7.23.8.1, 7.23.8.2).

(177) `fread` 함수 호출로 부분적으로 읽힌 element를 사용하는 경우(7.23.8.1).

(178) text stream에 대해 `fseek` 함수를 nonzero offset으로 호출하는데, 그 offset이 같은 파일에 연결된 stream에 대한 이전의 성공적인 `ftell` 호출이 반환한 값이 아니거나 `whence`가 `SEEK_SET`이 아닌 경우(7.23.9.2).

(179) 같은 파일에 연결된 stream에 대한 이전의 성공적인 `fgetpos` 호출이 반환하지 않은 위치를 설정하기 위해 `fsetpos`를 호출하는 경우(7.23.9.3).

(180) requested size가 0인 `calloc`, `malloc`, `realloc`, `aligned_alloc` 호출이 반환한 non-null pointer를 객체 접근에 사용하는 경우(7.24.3).

(181) `free` 또는 `realloc` 호출로 해제된 공간을 참조하는 pointer의 값을 사용하는 경우(7.24.3).

(182) `free` 또는 `realloc` 함수의 pointer 인수가 이전에 memory management function이 반환한 pointer와 일치하지 않거나, 그 공간이 이미 `free` 또는 `realloc` 호출로 해제된 경우(7.24.3.3, 7.24.3.7).

(183) `malloc` 함수가 할당한 객체의 값을 사용하는 경우(7.24.3.6).

(184) `realloc` 함수가 할당한 새 객체에서, 이전 객체 크기를 넘어서는 새 byte의 값을 사용하는 경우(7.24.3.7).

(185) 프로그램이 `exit` 또는 `quick_exit` 함수를 둘 이상 호출하거나, 두 함수를 모두 호출하는 경우(7.24.4.4, 7.24.4.7).

(186) `atexit` 또는 `at_quick_exit` 함수에 등록된 함수를 호출하는 도중, 등록 함수의 호출을 종료시키는 `longjmp` 함수 호출이 이루어지는 경우(7.24.4.4, 7.24.4.7).

(187) `getenv` 또는 `strerror` 함수가 설정한 string을 프로그램이 수정하는 경우(7.24.4.6, 7.26.6.3).

(188) `quick_exit` 함수가 실행 중일 때 signal이 raise되는 경우(7.24.4.7).

(189) `system` 함수를 통해 command를 실행하면서, 종료나 다른 undefined behavior를 유발한다고 문서화된 방식으로 실행하는 경우(7.24.4.8).

(190) searching 또는 sorting utility function이 잘못된 pointer 인수로 호출되는 경우. element 수가 0이어도 마찬가지다(7.24.5).

(191) searching 또는 sorting utility function이 호출하는 comparison function이 탐색 또는 정렬 중인 배열 내용을 바꾸거나, ordering value를 일관성 없게 반환하는 경우(7.24.5).

(192) `bsearch` 함수가 탐색하는 배열의 element가 올바른 순서로 정렬되어 있지 않은 경우(7.24.5.1).

(193) multibyte/wide character conversion function이, `LC_CTYPE` category를 바꾼 뒤 현재 conversion state를 사용하는 경우(7.24.7).

(194) string 또는 wide string utility function이 객체의 끝을 넘어선 배열에 접근하도록 지시받는 경우(7.26.1, 7.31.4).

(195) string 또는 wide string utility function이 잘못된 pointer 인수로 호출되는 경우. length가 0이어도 마찬가지다(7.26.1, 7.31.4).

(196) `strxfrm`, `strftime`, `wcsxfrm`, `wcsftime` 함수 호출에서 지정한 길이가 전체 null-terminated 결과를 담기에 너무 작았는데, 그 뒤 목적지 배열의 내용을 사용하는 경우(7.26.4.5, 7.29.3.5, 7.31.4.4.4, 7.31.5.1).

(197) 서로 다른 thread에서 `strtok` 함수 호출 시퀀스를 수행하는 경우(7.26.5.9).

(198) `strtok` 또는 `wcstok`의 최초 호출에서 첫 번째 인수가 null pointer인 경우(7.26.5.9, 7.31.4.6.7).

(199) `strerror` 함수가 반환한 pointer를 이후의 함수 호출 뒤에, 또는 호출 thread가 종료한 뒤 사용하는 경우(7.26.6.3).

(200) type-generic macro 인수의 type이 선택된 함수의 대응 parameter type과 호환되지 않는 경우(7.27).

(201) type-generic macro의 generic parameter 인수들 가운데, 어떤 인수의 corresponding real type이 standard floating type인데 다른 인수가 decimal floating type인 경우(7.27).

(202) type-generic macro의 generic parameter 인수들이, 결정된 corresponding real type에 대한 generic parameter를 갖는 함수를 `<math.h>`와 `<complex.h>` 어느 쪽도 정의하지 않는 경우(7.27).

(203) 대응하는 complex function이 없는 type-generic macro의 generic parameter에 complex 인수를 제공하는 경우(7.27).

(204) complex 인수를 기대하는 type-generic macro의 generic parameter에 decimal floating 인수를 제공하는 경우(7.27).

(205) decimal floating type 인수를 기대하는 type-generic macro의 generic parameter에 standard floating 또는 complex 인수를 제공하는 경우(7.27).

(206) `mtx_lock`에 전달한 non-recursive mutex가 호출 thread에 의해 잠겨 있는 경우(7.28.4.3).

(207) `mtx_timedlock`에 전달한 mutex가 timeout을 지원하지 않는 경우(7.28.4.4).

(208) `mtx_unlock`에 전달한 mutex가 호출 thread에 의해 잠겨 있지 않은 경우(7.28.4.6).

(209) `thrd_detach` 또는 `thrd_join`에 전달한 thread가 이전에 detach되었거나 다른 thread와 join된 적이 있는 경우(7.28.5.3, 7.28.5.6).

(210) destructor 내부에서 `tss_create` 함수를 호출하는 경우(7.28.6.1).

(211) `tss_delete`, `tss_get`, `tss_set`에 전달한 key가, thread가 destructor 실행을 시작하기 전에 `tss_create` 호출로 반환된 값이 아닌 경우(7.28.6.2, 7.28.6.3, 7.28.6.4).

(212) time conversion function이 반환한 pointer를, 원래 그 pointer를 얻기 위해 함수를 호출했던 thread가 종료한 뒤 접근하려는 경우(7.29.3).

(213) `asctime`에 전달된 broken-down time의 member 가운데 하나라도 정상 범위를 벗어나거나, 계산된 연도가 네 자리를 초과하거나 1000년보다 작은 경우(7.29.3.1).

(214) `fwprintf` 함수 호출에서 `l` qualifier가 없는 `s` specifier에 대응하는 인수가, initial shift state에서 시작하는 유효한 multibyte character sequence를 가리키지 않는 경우(7.31.2.11).

(215) `wcstok` 호출에서 `ptr`이 가리키는 객체가, 같은 wide string에 대한 이전 호출이 저장한 값을 갖지 않는 경우(7.31.4.6.7).

(216) `mbstate_t` 객체를 부적절하게 사용하는 경우(7.31.6).

(217) wide character classification 또는 case mapping function에 대한 `wint_t`형 인수 값이 `WEOF`와 같지도 않고 `wchar_t`로 표현 가능하지도 않은 경우(7.32.1).

(218) `iswctype` 함수가, description을 반환한 `wctype` 함수 호출 당시와 다른 `LC_CTYPE` category를 사용해 호출되는 경우(7.32.2.2.1).

(219) `towctrans` 함수가, description을 반환한 `wctrans` 함수 호출 당시와 다른 `LC_CTYPE` category를 사용해 호출되는 경우(7.32.3.2.1).

### J.3 Implementation-defined behavior

1 conforming implementation은 이 하위절에 나열된 각 항목에 대해 어떤 동작을 선택했는지 문서화해야 한다. 다음은 implementation-defined이다.

#### J.3.1 Translation

1

(1) diagnostic를 어떻게 식별하는지(3.10, 5.1.1.3).

(2) translation phase 3에서, new-line을 제외한 비어 있지 않은 각 white-space character sequence를 그대로 유지하는지, 아니면 하나의 space character로 바꾸는지(5.1.1.2).

#### J.3.2 Environment

1

(1) translation phase 1에서 physical source file multibyte character와 source character set 사이의 mapping(5.1.1.2).

(2) freestanding environment에서 program startup 시 호출되는 function의 이름과 type(5.1.2.1).

(3) freestanding environment에서 프로그램 종료의 효과(5.1.2.1).

(4) `main` 함수를 정의할 수 있는 대체 방식(5.1.2.2.1).

(5) `main`의 `argv` 인수가 가리키는 string들에 주어지는 값(5.1.2.2.1).

(6) 무엇이 interactive device를 구성하는지(5.1.2.3).

(7) freestanding environment에서 프로그램이 둘 이상의 execution thread를 가질 수 있는지 여부(5.1.2.4).

(8) signal 집합, 그 의미론, 그리고 기본 처리 방식(7.14).

(9) `SIGFPE`, `SIGILL`, `SIGSEGV` 이외에 computational exception에 대응하는 signal value들(7.14.1.1).
