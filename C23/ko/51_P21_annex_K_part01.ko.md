# ISO/IEC 9899:2023 (N3054) 번역

원본: `C23/splits/out_offset19/51_P21_annex_K_part01.pdf`  
범위: Annex K.1 ~ K.3.5.4.1

## Annex K

(normative)

## Bounds-checking interfaces

### K.1 Background

1 전통적으로 C 라이브러리에는, 프로그래머가 생성될 결과를 담기에 충분히 큰 output character array를 제공한다고 신뢰하는 함수가 많이 있었다. 이런 함수들은 배열이 충분히 큰지 검사하지 않을 뿐만 아니라, 그런 검사를 수행하는 데 필요한 정보조차 없는 경우가 많다. 기존 라이브러리를 사용해서도 안전하고 견고하며 오류 없는 코드를 작성하는 것은 가능하지만, 라이브러리는 제공된 배열에 비해 결과가 너무 클 때 원인을 알기 어려운 실패를 낳는 프로그래밍 스타일을 조장하는 경향이 있다.

2 흔한 프로그래밍 스타일은 대부분의 실용적인 경우를 처리할 수 있을 만큼 큰 character array를 선언하는 것이다. 그러나 이 배열이 결과 문자열을 담기에 충분히 크지 않으면, 데이터가 배열 끝을 넘어 기록되어 다른 데이터와 프로그램 구조를 덮어쓸 수 있다. 프로그램은 문제가 존재한다는 어떤 징후도 받지 못하므로, 복구하거나 점잖게 실패할 기회도 갖지 못한다.

3 더 나쁘게는, 이런 프로그래밍 스타일이 컴퓨터와 네트워크의 보안을 손상시켜 왔다. buffer overflow는 종종 취약한(결함 있는) 프로그램의 권한으로 임의 코드를 실행하는 데 악용될 수 있다.

4 프로그래머가 library function을 호출하기 전에 길이를 검증하는 runtime 검사를 작성하더라도, 그 검사는 흔히 library function 내부에서 이미 수행되는 일을 중복한다. 라이브러리 함수는 자기 일을 수행하는 부수 효과로 문자열 길이를 알아내기 때문이다.

5 이 annex는 더 안전하고 보안성 높은 프로그래밍을 촉진하는 대체 library function을 제공한다. 이 대체 함수들은 output buffer가 의도한 결과를 담기에 충분히 큰지 검증하고, 충분하지 않으면 실패 표시를 반환한다. 데이터는 배열 끝을 넘어 기록되지 않는다. 모든 문자열 결과는 null 종료된다.

6 이 annex는 견고한 코드를 작성하기 어렵게 만드는 또 다른 문제도 다룬다. 즉, 함수 자신이 소유한 static object에 대한 pointer를 반환하기 때문에 reentrant하지 않은 함수들이다. 이런 함수들은, 같은 함수가 다시 호출되면 아마도 다른 thread에 의해서라도 이전에 반환한 결과가 바뀔 수 있으므로 문제가 될 수 있다.

### K.2 Scope

1 이 annex는 프로그램의 보안 취약점을 완화하는 데 유용할 수 있는 일련의 선택적 확장을 규정하며, 기존 표준 헤더에 선언되거나 정의되는 새로운 함수, 매크로, 형을 포함한다.

2 `__STDC_LIB_EXT1__`를 정의하는 구현은 이 annex의 규정에 부합해야 한다.465)

3 K.3 하위절은 Clause 7의 이름 붙은 하위절들과 병렬 구조로 합쳐져 있는 것처럼 읽어야 한다.

### K.3 Library

#### K.3.1 Introduction

##### K.3.1.1 Standard headers

1 K.3 및 그 하위절들에서 선언되거나 정의되는 함수, 매크로, 형은, 해당 헤더가 source file에서 처음 include되는 지점에서 `__STDC_WANT_LIB_EXT1__`가 정수 상수 0으로 확장되는 매크로로 정의되어 있으면 각자의 헤더에 의해 선언되거나 정의되지 않는다.

2 K.3 및 그 하위절들에서 선언되거나 정의되는 함수, 매크로, 형은, 해당 헤더가 source file에서 처음 include되는 지점에서 `__STDC_WANT_LIB_EXT1__`가 정수 상수 1로 확장되는 매크로로 정의되어 있으면 각자의 헤더에 의해 선언되고 정의된다.466)

3 K.3 및 그 하위절들에서 선언되거나 정의되는 함수, 매크로, 형이 각자의 헤더에 의해 선언되거나 정의되는지는, 해당 헤더가 source file에서 처음 include되는 지점에서 `__STDC_WANT_LIB_EXT1__`가 매크로로 정의되어 있지 않은 경우 implementation-defined이다.467)

4 하나의 preprocessing translation unit 안에서는 K.3 하위절의 어떤 헤더를 include하더라도 `__STDC_WANT_LIB_EXT1__`가 동일하게 정의되어야 한다. 그러한 include들 중 하나라도 `__STDC_WANT_LIB_EXT1__`가 다르게 정의되어 있으면, 구현은 마치 preprocessor error directive를 사용한 것처럼 diagnostic을 내야 한다.

##### K.3.1.2 Reserved identifiers

1 다음 하위절들에 나오는 각 매크로 이름은, 명시적으로 달리 말하지 않는 한(7.1.4 참조), 관련 헤더 중 하나가 include되었을 때 그 이름을 정의한다면 여기서 지정한 용도로 예약된다.

2 다음 하위절들에 나오는 external linkage를 가진 모든 identifier는, 프로그램이 그중 하나라도 사용하면 external linkage를 가진 identifier 용도로 예약된다. 아무것도 사용하지 않으면 어느 것도 예약되지 않는다.

3 다음 하위절들에 열거된 file scope identifier는, 관련 헤더 중 하나가 include되었을 때 그 이름이 정의된다면, 같은 name space에서 매크로 이름과 file scope identifier 용도로 예약된다.

##### K.3.1.3 Use of `errno`

1 구현은 이 annex에서 정의하는 함수들에 대해 `errno`를 설정할 수 있지만, 반드시 그럴 필요는 없다.

##### K.3.1.4 Runtime-constraint violations

1 이 annex의 대부분 함수는 규정의 일부로 runtime-constraint 목록을 포함한다. 이 runtime-constraint는 라이브러리를 사용하는 프로그램이 지켜야 할 요구사항이다.468)

2 구현은 함수의 runtime-constraint가 프로그램에 의해 위반되지 않았는지 검증해야 한다. runtime-constraint가 위반되면, 구현은 현재 등록된 runtime-constraint handler를 호출해야 한다(`<stdlib.h>`의 `set_constraint_handler_s` 참조). 하나의 library function 호출에서 여러 runtime-constraint 위반이 발생해도 runtime-constraint handler는 한 번만 호출된다. 여러 위반 가운데 어느 것이 handler 호출의 원인이 되는지는 unspecified이다.

3 어떤 함수의 runtime-constraints 절이 runtime-constraint violation이 발생했을 때 수행해야 할 동작을 규정하고 있다면, 그 함수는 runtime-constraint handler를 호출하기 전에 그 동작을 수행해야 한다. runtime-constraints 절이 runtime-constraint violation이 발생했을 때 금지되는 동작을 나열하고 있다면, 그런 동작은 handler를 호출하기 전에도 금지되고 handler가 반환한 후에도 금지된다.

4 runtime-constraint handler는 반환하지 않을 수도 있다. handler가 반환한다면, runtime-constraint가 위반된 library function은 해당 함수 규정의 returns 절에 주어진 실패 표시를 반환해야 한다.

#### K.3.2 Errors `<errno.h>`

1 헤더 `<errno.h>`는 하나의 형을 정의한다.

2 그 형은 다음과 같다.

```c
errno_t
```

이는 형 `int`이다.469)

#### K.3.3 Common definitions `<stddef.h>`

1 헤더 `<stddef.h>`는 하나의 형을 정의한다.

2 그 형은 다음과 같다.

```c
rsize_t
```

이는 형 `size_t`이다.470)

#### K.3.4 Integer types `<stdint.h>`

1 헤더 `<stdint.h>`는 하나의 매크로를 정의한다.

2 그 매크로는 다음과 같다.

```c
RSIZE_MAX
```

이는 형 `size_t`의 값471)으로 확장된다. 매개변수 형이 `rsize_t`인 함수는 그 매개변수 값이 `RSIZE_MAX`보다 크면 runtime-constraint violation으로 간주한다.

### Recommended practice

3 매우 큰 object size는 흔히 object의 크기가 잘못 계산되었다는 신호다. 예를 들어 음수는 `size_t` 같은 unsigned 형으로 변환되면 매우 큰 양수로 보인다. 또한 어떤 구현은 형 `size_t`가 표현할 수 있는 최댓값만큼 큰 object를 지원하지 않는다.

4 이런 이유로, 프로그래밍 오류를 검출하기 위해 object size의 범위를 제한하는 것이 유익할 때가 있다. 큰 주소 공간을 대상으로 하는 구현에서는 `RSIZE_MAX`를 지원되는 가장 큰 object의 크기와 `(SIZE_MAX >> 1)` 중 더 작은 값으로 정의하는 것이 권장된다. 이 제한이 일부 정당하지만 매우 큰 object의 크기보다 작더라도 마찬가지다. 작은 주소 공간을 대상으로 하는 구현에서는 `RSIZE_MAX`를 `SIZE_MAX`로 정의하고 싶을 수 있으며, 이는 runtime-constraint violation으로 간주되는 object size가 없음을 뜻한다.

#### K.3.5 Input/output `<stdio.h>`

1 헤더 `<stdio.h>`는 몇 개의 매크로와 두 개의 형을 정의한다.

2 그 매크로는 다음과 같다.

```c
L_tmpnam_s
```

이는 `tmpnam_s` 함수가 생성한 temporary file name string을 담기에 충분히 큰 `char` 배열에 필요한 크기인 정수 상수 식으로 확장된다.

```c
TMP_MAX_S
```

이는 `tmpnam_s` 함수가 생성할 수 있는 고유한 file name의 최대 개수인 정수 상수 식으로 확장된다.

3 그 형은 다음과 같다.

```c
errno_t
```

이는 형 `int`이고,

```c
rsize_t
```

이는 형 `size_t`이다.

##### K.3.5.1 Operations on files

###### K.3.5.1.1 The `tmpfile_s` function

### Synopsis

```c
#define __STDC_WANT_LIB_EXT1__ 1
#include <stdio.h>
errno_t tmpfile_s(FILE * restrict * restrict streamptr);
```

### Runtime-constraints

2 `streamptr`는 null pointer여서는 안 된다.

3 runtime-constraint violation이 있으면 `tmpfile_s`는 파일 생성을 시도하지 않는다.

### Description

4 `tmpfile_s` 함수는 다른 어떤 기존 파일과도 다른 temporary binary file을 생성하며, 그 파일은 닫히거나 프로그램 종료 시 자동으로 제거된다. 프로그램이 비정상 종료했을 때 열려 있는 temporary file이 제거되는지는 implementation-defined이다. 이 파일은 `"wb+"` 모드로 갱신용으로 열리며, 이 모드는 `fopen_s` 함수에서의 의미를 따른다(mode가 exclusive access와 file permission에 미치는 효과를 포함한다).

5 파일 생성에 성공하면 `streamptr`가 가리키는 `FILE`에 대한 pointer는 열린 파일을 제어하는 object에 대한 pointer로 설정된다. 그렇지 않으면 `streamptr`가 가리키는 `FILE`에 대한 pointer는 null pointer로 설정된다.

### Recommended practice

프로그램 생애 동안 최소한 `TMP_MAX_S`개의 temporary file을 열 수 있어야 하며(이 제한은 `tmpnam_s`와 공유될 수 있다), 동시에 열 수 있는 파일 수에는 이 제한과 열린 파일 수 제한(`FOPEN_MAX`) 외에는 제한이 없어야 한다.

### Returns

6 `tmpfile_s` 함수는 파일을 생성했으면 0을 반환한다. 파일을 생성하지 못했거나 runtime-constraint violation이 있었다면 0이 아닌 값을 반환한다.

###### K.3.5.1.2 The `tmpnam_s` function

### Synopsis

```c
#define __STDC_WANT_LIB_EXT1__ 1
#include <stdio.h>
errno_t tmpnam_s(char *s, rsize_t maxsize);
```

### Runtime-constraints

2 `s`는 null pointer여서는 안 된다. `maxsize`는 `RSIZE_MAX` 이하이어야 한다. `maxsize`는 생성된 file name string의 길이보다 커야 한다.

### Description

3 `tmpnam_s` 함수는 유효한 file name인 문자열을 생성하며, 그 이름은 기존 파일의 이름과 같지 않다.472) 이 함수는 잠재적으로 `TMP_MAX_S`개의 서로 다른 문자열을 생성할 수 있지만, 그중 일부 또는 전부가 이미 기존 파일에 의해 사용 중일 수 있으므로 반환값으로 적합하지 않을 수 있다. 이 문자열들의 길이는 `L_tmpnam_s` 매크로 값보다 작아야 한다.

4 `tmpnam_s` 함수는 호출될 때마다 서로 다른 문자열을 생성한다.

5 `s`는 적어도 `maxsize`개의 문자를 갖는 배열을 가리킨다고 가정한다. 이 배열은 아래에서 규정하는 대로 생성된 문자열로 설정된다.

6 구현은 `tmpnam`을 제외한 어떤 library function도 `tmpnam_s` 함수를 호출하지 않는 것처럼 동작해야 한다.473)

### Recommended practice

7 프로그램이 `tmpnam_s` 함수로 파일 이름을 얻은 뒤, 그 이름으로 파일을 만들기 전까지는 누군가가 같은 이름의 파일을 생성할 가능성이 있다. 이 race condition을 피하려면 가능할 때 `tmpnam_s` 대신 `tmpfile_s` 함수를 사용해야 한다. `tmpnam_s` 함수가 필요한 경우 중 하나는 프로그램이 temporary file이 아니라 temporary directory를 만들어야 할 때다.

8 구현은 `tmpnam_s`가 반환하는 이름의 패턴을 정할 때 주의를 기울여야 한다. 예를 들어 이름 일부에 thread ID를 포함하면, 같은 사용자가 여러 프로그램을 동시에 실행하면서 같은 temporary file name을 생성할 때 생길 수 있는 race condition과 충돌을 피할 수 있다.

### Returns

9 적절한 문자열을 생성할 수 없거나 runtime-constraint violation이 있으면 `tmpnam_s` 함수는 다음과 같이 동작한다.

- `s`가 null이 아니고 `maxsize`가 0보다 크면서 `RSIZE_MAX` 이하이면 `s[0]`에 null 문자를 기록한다.
- 0이 아닌 값을 반환한다.

10 그렇지 않으면 `tmpnam_s` 함수는 `s`가 가리키는 배열에 문자열을 기록하고 0을 반환한다.

### Environmental limits

11 매크로 `TMP_MAX_S`의 값은 최소 25여야 한다.

##### K.3.5.2 File access functions

###### K.3.5.2.1 The `fopen_s` function

### Synopsis

```c
#define __STDC_WANT_LIB_EXT1__ 1
#include <stdio.h>
errno_t fopen_s(FILE * restrict * restrict streamptr,
                const char * restrict filename, const char * restrict mode);
```

### Runtime-constraints

2 `streamptr`, `filename`, `mode` 중 어느 것도 null pointer여서는 안 된다.

3 runtime-constraint violation이 있으면 `fopen_s`는 파일 열기를 시도하지 않는다. 또한 `streamptr`가 null pointer가 아니면 `fopen_s`는 `*streamptr`를 null pointer로 설정한다.

### Description

4 `fopen_s` 함수는 `filename`이 가리키는 문자열을 이름으로 하는 파일을 열고, 그 파일과 stream을 연관시킨다.

5 `mode` 문자열은 `fopen`에 대해 설명된 것과 같아야 하며, 추가로 `'w'`나 `'a'`로 시작하는 모드 앞에는 문자 `'u'`를 붙일 수 있다. 아래를 보라.

```text
uw    길이를 0으로 자르거나 text file을 생성하여 기록, 기본 권한
uwx   text file을 생성하여 기록, 기본 권한
ua    append; text file을 열거나 생성하여 end-of-file에 기록, 기본 권한
uwb   길이를 0으로 자르거나 binary file을 생성하여 기록, 기본 권한
uwbx  binary file을 생성하여 기록, 기본 권한
uab   append; binary file을 열거나 생성하여 end-of-file에 기록, 기본 권한
uw+   길이를 0으로 자르거나 text file을 생성하여 갱신, 기본 권한
uw+x  text file을 생성하여 갱신, 기본 권한
ua+   append; text file을 열거나 생성하여 갱신, 기록 위치는 end-of-file, 기본 권한
uw+b 또는 uwb+   길이를 0으로 자르거나 binary file을 생성하여 갱신, 기본 권한
uw+bx 또는 uwb+x binary file을 생성하여 갱신, 기본 권한
ua+b 또는 uab+  append; binary file을 열거나 생성하여 갱신, 기록 위치는 end-of-file, 기본 권한
```

6 mode 인수의 마지막 문자가 `'x'`인 exclusive mode로 파일을 열면, 파일이 이미 존재하거나 생성할 수 없는 경우 실패한다.

7 하부 시스템이 그 개념을 지원하는 범위에서, 쓰기용으로 여는 파일은 exclusive access(비공유 접근이라고도 함)로 열어야 한다. 파일을 생성 중이고 mode 문자열의 첫 문자가 `'u'`가 아니라면, 하부 시스템이 지원하는 범위에서 그 파일은 시스템의 다른 사용자가 접근하지 못하게 하는 file permission을 가져야 한다. 파일을 생성 중이고 mode 문자열의 첫 문자가 `'u'`라면, 파일이 닫힐 때까지는 시스템 기본 file access permission을 가져야 한다.474)

8 파일 열기에 성공하면 `streamptr`가 가리키는 `FILE`에 대한 pointer는 열린 파일을 제어하는 object에 대한 pointer로 설정된다. 그렇지 않으면 `streamptr`가 가리키는 `FILE`에 대한 pointer는 null pointer로 설정된다.

### Returns

9 `fopen_s` 함수는 파일을 열었으면 0을 반환한다. 파일을 열지 못했거나 runtime-constraint violation이 있었다면 0이 아닌 값을 반환한다.

###### K.3.5.2.2 The `freopen_s` function

### Synopsis

```c
#define __STDC_WANT_LIB_EXT1__ 1
#include <stdio.h>
errno_t freopen_s(FILE * restrict * restrict newstreamptr,
                  const char * restrict filename, const char * restrict mode,
                  FILE * restrict stream);
```

### Runtime-constraints

2 `newstreamptr`, `mode`, `stream` 중 어느 것도 null pointer여서는 안 된다.

3 runtime-constraint violation이 있으면 `freopen_s`는 `stream`과 연관된 파일을 닫으려 하지도 않고, 파일을 열려고 하지도 않는다. 또한 `newstreamptr`가 null pointer가 아니면 `freopen_s`는 `*newstreamptr`를 null pointer로 설정한다.

### Description

4 `freopen_s` 함수는 `filename`이 가리키는 문자열을 이름으로 하는 파일을 열고, `stream`이 가리키는 stream과 연관시킨다. `mode` 인수는 `fopen_s` 함수에서와 같은 의미를 가진다(mode가 exclusive access와 file permission에 미치는 효과 포함).

5 `filename`이 null pointer이면 `freopen_s` 함수는 현재 `stream`과 연관된 파일의 이름을 사용한 것처럼 `mode`가 지정하는 것으로 stream의 mode를 바꾸려고 시도한다. 어떤 mode 변경이 허용되는지(있다면), 또 어떤 상황에서 허용되는지는 implementation-defined이다.

6 `freopen_s` 함수는 먼저 `stream`과 연관된 파일을 닫으려고 시도한다. 파일 닫기에 실패해도 무시한다. stream의 error indicator와 end-of-file indicator는 clear된다.

7 파일 열기에 성공하면 `newstreamptr`가 가리키는 `FILE`에 대한 pointer는 `stream` 값으로 설정된다. 그렇지 않으면 `newstreamptr`가 가리키는 `FILE`에 대한 pointer는 null pointer로 설정된다.

### Returns

8 `freopen_s` 함수는 파일을 열었으면 0을 반환한다. 파일을 열지 못했거나 runtime-constraint violation이 있었다면 0이 아닌 값을 반환한다.

##### K.3.5.3 Formatted input/output functions

1 명시적으로 달리 말하지 않는 한, 이 하위절에 설명된 함수의 실행으로 겹치는 object들 사이에서 복사가 일어나면 그 object들은 unspecified 값을 갖게 된다.

###### K.3.5.3.1 The `fprintf_s` function

### Synopsis

```c
#define __STDC_WANT_LIB_EXT1__ 1
#include <stdio.h>
int fprintf_s(FILE * restrict stream, const char * restrict format, ...);
```

### Runtime-constraints

2 `stream`과 `format`은 모두 null pointer여서는 안 된다. `%n` 지정자475)는(flags, field width, precision으로 수정되었는지와 관계없이) `format`이 가리키는 문자열에 나타나서는 안 된다. `fprintf_s`에 전달되는 인수 중 `%s` 지정자에 대응하는 인수는 null pointer여서는 안 된다.

3 runtime-constraint violation이 있으면476) `fprintf_s` 함수는 더 이상의 출력을 시도하지 않으며, runtime-constraint violation을 발견하기 전에 `fprintf_s`가 어느 정도까지 출력을 수행했는지는 unspecified이다.

### Description

4 `fprintf_s` 함수는 위에 열거한 명시적 runtime-constraint를 제외하면 `fprintf` 함수와 동등하다.

### Returns

5 `fprintf_s` 함수는 전송된 문자 수를 반환하고, output error, encoding error, 또는 runtime-constraint violation이 발생하면 음수 값을 반환한다.

###### K.3.5.3.2 The `fscanf_s` function

### Synopsis

```c
#define __STDC_WANT_LIB_EXT1__ 1
#include <stdio.h>
int fscanf_s(FILE * restrict stream, const char * restrict format, ...);
```

### Runtime-constraints

2 `stream`과 `format`은 모두 null pointer여서는 안 된다. 변환된 입력을 저장하기 위해 간접 참조되는 어떤 인수도 null pointer여서는 안 된다.

3 runtime-constraint violation이 있으면477) `fscanf_s` 함수는 더 이상의 입력을 시도하지 않으며, runtime-constraint violation을 발견하기 전에 `fscanf_s`가 어느 정도까지 입력을 수행했는지는 unspecified이다.

### Description

4 `fscanf_s` 함수는 `fscanf`와 동등하지만, `c`, `s`, `[` 변환 지정자는(대입 억제가 `*`로 지시되지 않는 한) 한 쌍의 인수에 적용된다는 점이 다르다. 이 인수 쌍의 첫 번째 인수는 `fscanf`와 동일하다. 그 인수 바로 뒤에는 두 번째 인수가 인수 목록에 오며, 그 형은 `rsize_t`이고, 이 값은 쌍의 첫 번째 인수가 가리키는 배열의 원소 수를 나타낸다. 첫 번째 인수가 scalar object를 가리키는 경우, 그것은 원소 하나짜리 배열로 간주한다.478)

5 변환된 입력(끝의 null 문자 포함)을 담기에는 receiving object의 원소 수가 부족하면 matching failure가 발생한다.

### Returns

6 `fscanf_s` 함수는 입력 실패가 어떤 변환보다 먼저 발생했거나 runtime-constraint violation이 있었으면 매크로 `EOF` 값을 반환한다. 그렇지 않으면 `fscanf_s` 함수는 대입된 입력 항목 수를 반환한다. 이 값은 조기 matching failure가 발생한 경우 제공된 수보다 적을 수도 있고 심지어 0일 수도 있다.

7 EXAMPLE 1 다음 호출을 보자.

```c
#define __STDC_WANT_LIB_EXT1__ 1
#include <stdio.h>
/* ... */
int n, i; float x; char name[50];
n = fscanf_s(stdin, "%d%f%s", &i, &x, name, (rsize_t) 50);
```

입력 줄이 다음과 같다면

```text
25 54.32E-1 thompson
```

`n`에는 값 3이, `i`에는 값 25가, `x`에는 값 5.432가, `name`에는 시퀀스 `thompson\0`이 대입된다.

8 EXAMPLE 2 다음 호출을 보자.

```c
#define __STDC_WANT_LIB_EXT1__ 1
#include <stdio.h>
/* ... */
int n; char s[5];
n = fscanf_s(stdin, "%s", s, sizeof s);
```

입력 줄이 다음과 같다면

```text
hello
```

`hello\0` 시퀀스를 저장하려면 여섯 글자 배열이 필요하므로 matching failure가 발생하여 `n`에는 값 0이 대입된다.

###### K.3.5.3.3 The `printf_s` function

### Synopsis

```c
#define __STDC_WANT_LIB_EXT1__ 1
#include <stdio.h>
int printf_s(const char * restrict format, ...);
```

### Runtime-constraints

2 `format`은 null pointer여서는 안 된다. `%n` 지정자479)는(flags, field width, precision으로 수정되었는지와 관계없이) `format`이 가리키는 문자열에 나타나서는 안 된다. `printf_s`에 전달되는 인수 중 `%s` 지정자에 대응하는 인수는 null pointer여서는 안 된다.

3 runtime-constraint violation이 있으면 `printf_s` 함수는 더 이상의 출력을 시도하지 않으며, runtime-constraint violation을 발견하기 전에 `printf_s`가 어느 정도까지 출력을 수행했는지는 unspecified이다.

### Description

4 `printf_s` 함수는 위에 열거한 명시적 runtime-constraint를 제외하면 `printf` 함수와 동등하다.

### Returns

5 `printf_s` 함수는 전송된 문자 수를 반환하고, output error, encoding error, 또는 runtime-constraint violation이 발생하면 음수 값을 반환한다.

###### K.3.5.3.4 The `scanf_s` function

### Synopsis

```c
#define __STDC_WANT_LIB_EXT1__ 1
#include <stdio.h>
int scanf_s(const char * restrict format, ...);
```

### Runtime-constraints

2 `format`은 null pointer여서는 안 된다. 변환된 입력을 저장하기 위해 간접 참조되는 어떤 인수도 null pointer여서는 안 된다.

3 runtime-constraint violation이 있으면 `scanf_s` 함수는 더 이상의 입력을 시도하지 않으며, runtime-constraint violation을 발견하기 전에 `scanf_s`가 어느 정도까지 입력을 수행했는지는 unspecified이다.

### Description

4 `scanf_s` 함수는 `scanf_s`의 인수들 앞에 `stdin` 인수를 끼워 넣은 `fscanf_s`와 동등하다.

### Returns

5 `scanf_s` 함수는 입력 실패가 어떤 변환보다 먼저 발생했거나 runtime-constraint violation이 있었으면 매크로 `EOF` 값을 반환한다. 그렇지 않으면 `scanf_s` 함수는 대입된 입력 항목 수를 반환한다. 이 값은 조기 matching failure가 발생한 경우 제공된 수보다 적을 수도 있고 심지어 0일 수도 있다.

###### K.3.5.3.5 The `snprintf_s` function

### Synopsis

```c
#define __STDC_WANT_LIB_EXT1__ 1
#include <stdio.h>
int snprintf_s(char * restrict s, rsize_t n, const char * restrict format, ...);
```

### Runtime-constraints

2 `s`와 `format`은 모두 null pointer여서는 안 된다. `n`은 0과 같아도 안 되고 `RSIZE_MAX`보다 커도 안 된다. `%n` 지정자480)는(flags, field width, precision으로 수정되었는지와 관계없이) `format`이 가리키는 문자열에 나타나서는 안 된다. `snprintf_s`에 전달되는 인수 중 `%s` 지정자에 대응하는 인수는 null pointer여서는 안 된다. encoding error가 발생해서도 안 된다.

3 runtime-constraint violation이 있으면, `s`가 null pointer가 아니고 `n`이 0보다 크며 `RSIZE_MAX` 이하인 경우 `snprintf_s` 함수는 `s[0]`를 null 문자로 설정한다.

### Description

4 `snprintf_s` 함수는 위에 열거한 명시적 runtime-constraint를 제외하면 `snprintf` 함수와 동등하다.

5 `snprintf_s` 함수는 `sprintf_s`와 달리, 결과를 `s`가 가리키는 배열 안에 맞도록 잘라낸다.

### Returns

6 `snprintf_s` 함수는 `n`이 충분히 컸다면 기록되었을 문자 수를, 끝의 null 문자를 제외하고 반환한다. runtime-constraint violation이 발생하면 음수 값을 반환한다. 따라서 반환값이 음수가 아니고 동시에 `n`보다 작은 경우에만 null 종료된 출력이 완전히 기록된 것이다.

###### K.3.5.3.6 The `sprintf_s` function

### Synopsis

```c
#define __STDC_WANT_LIB_EXT1__ 1
#include <stdio.h>
int sprintf_s(char * restrict s, rsize_t n, const char * restrict format, ...);
```

### Runtime-constraints

2 `s`와 `format`은 모두 null pointer여서는 안 된다. `n`은 0과 같아도 안 되고 `RSIZE_MAX`보다 커도 안 된다. 결과를 `s`가 가리키는 배열에 기록하는 데 필요한 문자 수(끝의 null 문자 포함)는 `n`보다 커서는 안 된다. `%n` 지정자481)는(flags, field width, precision으로 수정되었는지와 관계없이) `format`이 가리키는 문자열에 나타나서는 안 된다. `sprintf_s`에 전달되는 인수 중 `%s` 지정자에 대응하는 인수는 null pointer여서는 안 된다. encoding error가 발생해서도 안 된다.

3 runtime-constraint violation이 있으면, `s`가 null pointer가 아니고 `n`이 0보다 크며 `RSIZE_MAX` 이하인 경우 `sprintf_s` 함수는 `s[0]`를 null 문자로 설정한다.

### Description

4 `sprintf_s` 함수는 매개변수 `n`과 위에 열거한 명시적 runtime-constraint를 제외하면 `sprintf` 함수와 동등하다.

5 `sprintf_s` 함수는 `snprintf_s`와 달리, 결과가 `s`가 가리키는 배열에 비해 너무 큰 경우를 runtime-constraint violation으로 취급한다.

### Returns

6 runtime-constraint violation이 발생하지 않았다면 `sprintf_s` 함수는 배열에 기록한 문자 수를, 끝의 null 문자를 제외하고 반환한다. encoding error가 발생하면 `sprintf_s`는 음수 값을 반환한다. 그 밖의 runtime-constraint violation이 발생하면 `sprintf_s`는 0을 반환한다.

###### K.3.5.3.7 The `sscanf_s` function

### Synopsis

```c
#define __STDC_WANT_LIB_EXT1__ 1
#include <stdio.h>
int sscanf_s(const char * restrict s, const char * restrict format, ...);
```

### Runtime-constraints

2 `s`와 `format`은 모두 null pointer여서는 안 된다. 변환된 입력을 저장하기 위해 간접 참조되는 어떤 인수도 null pointer여서는 안 된다.

3 runtime-constraint violation이 있으면 `sscanf_s` 함수는 더 이상의 입력을 시도하지 않으며, runtime-constraint violation을 발견하기 전에 `sscanf_s`가 어느 정도까지 입력을 수행했는지는 unspecified이다.

### Description

4 `sscanf_s` 함수는 `fscanf_s`와 동등하지만, 입력을 stream이 아니라 문자열(`s` 인수로 지정됨)에서 얻는다는 점이 다르다. 문자열 끝에 도달하는 것은 `fscanf_s` 함수에서 end-of-file을 만나는 것과 같다. 겹치는 object들 사이에서 복사가 일어나면 그 object들은 unspecified 값을 갖는다.

### Returns

5 `sscanf_s` 함수는 입력 실패가 어떤 변환보다 먼저 발생했거나 runtime-constraint violation이 있었으면 매크로 `EOF` 값을 반환한다. 그렇지 않으면 `sscanf_s` 함수는 대입된 입력 항목 수를 반환한다. 이 값은 조기 matching failure가 발생한 경우 제공된 수보다 적을 수도 있고 심지어 0일 수도 있다.

###### K.3.5.3.8 The `vfprintf_s` function

### Synopsis

```c
#define __STDC_WANT_LIB_EXT1__ 1
#include <stdarg.h>
#include <stdio.h>
int vfprintf_s(FILE *restrict stream, const char *restrict format, va_list arg);
```

### Runtime-constraints

2 `stream`과 `format`은 모두 null pointer여서는 안 된다. `%n` 지정자482)는(flags, field width, precision으로 수정되었는지와 관계없이) `format`이 가리키는 문자열에 나타나서는 안 된다. `vfprintf_s`에 전달되는 인수 중 `%s` 지정자에 대응하는 인수는 null pointer여서는 안 된다.

3 runtime-constraint violation이 있으면 `vfprintf_s` 함수는 더 이상의 출력을 시도하지 않으며, runtime-constraint violation을 발견하기 전에 `vfprintf_s`가 어느 정도까지 출력을 수행했는지는 unspecified이다.

### Description

4 `vfprintf_s` 함수는 위에 열거한 명시적 runtime-constraint를 제외하면 `vfprintf` 함수와 동등하다.

### Returns

5 `vfprintf_s` 함수는 전송된 문자 수를 반환하고, output error, encoding error, 또는 runtime-constraint violation이 발생하면 음수 값을 반환한다.

###### K.3.5.3.9 The `vfscanf_s` function

### Synopsis

```c
#define __STDC_WANT_LIB_EXT1__ 1
#include <stdarg.h>
#include <stdio.h>
int vfscanf_s(FILE *restrict stream, const char *restrict format, va_list arg);
```

### Runtime-constraints

2 `stream`과 `format`은 모두 null pointer여서는 안 된다. 변환된 입력을 저장하기 위해 간접 참조되는 어떤 인수도 null pointer여서는 안 된다.

3 runtime-constraint violation이 있으면 `vfscanf_s` 함수는 더 이상의 입력을 시도하지 않으며, runtime-constraint violation을 발견하기 전에 `vfscanf_s`가 어느 정도까지 입력을 수행했는지는 unspecified이다.

### Description

4 `vfscanf_s` 함수는 `fscanf_s`와 동등하되, 가변 인수 목록이 `arg`로 대체된다는 점이 다르다. `arg`는 `va_start` 매크로(그리고 뒤이은 `va_arg` 호출들)에 의해 초기화되어 있어야 한다. `vfscanf_s` 함수는 `va_end` 매크로를 호출하지 않는다.483)

### Returns

5 `vfscanf_s` 함수는 입력 실패가 어떤 변환보다 먼저 발생했거나 runtime-constraint violation이 있었으면 매크로 `EOF` 값을 반환한다. 그렇지 않으면 `vfscanf_s` 함수는 대입된 입력 항목 수를 반환한다. 이 값은 조기 matching failure가 발생한 경우 제공된 수보다 적을 수도 있고 심지어 0일 수도 있다.

###### K.3.5.3.10 The `vprintf_s` function

### Synopsis

```c
#define __STDC_WANT_LIB_EXT1__ 1
#include <stdarg.h>
#include <stdio.h>
int vprintf_s(const char * restrict format, va_list arg);
```

### Runtime-constraints

2 `format`은 null pointer여서는 안 된다. `%n` 지정자484)는(flags, field width, precision으로 수정되었는지와 관계없이) `format`이 가리키는 문자열에 나타나서는 안 된다. `vprintf_s`에 전달되는 인수 중 `%s` 지정자에 대응하는 인수는 null pointer여서는 안 된다.

3 runtime-constraint violation이 있으면 `vprintf_s` 함수는 더 이상의 출력을 시도하지 않으며, runtime-constraint violation을 발견하기 전에 `vprintf_s`가 어느 정도까지 출력을 수행했는지는 unspecified이다.

### Description

4 `vprintf_s` 함수는 위에 열거한 명시적 runtime-constraint를 제외하면 `vprintf` 함수와 동등하다.

### Returns

5 `vprintf_s` 함수는 전송된 문자 수를 반환하고, output error, encoding error, 또는 runtime-constraint violation이 발생하면 음수 값을 반환한다.

###### K.3.5.3.11 The `vscanf_s` function

### Synopsis

```c
#define __STDC_WANT_LIB_EXT1__ 1
#include <stdarg.h>
#include <stdio.h>
int vscanf_s(const char * restrict format, va_list arg);
```

### Runtime-constraints

2 `format`은 null pointer여서는 안 된다. 변환된 입력을 저장하기 위해 간접 참조되는 어떤 인수도 null pointer여서는 안 된다.

3 runtime-constraint violation이 있으면 `vscanf_s` 함수는 더 이상의 입력을 시도하지 않으며, runtime-constraint violation을 발견하기 전에 `vscanf_s`가 어느 정도까지 입력을 수행했는지는 unspecified이다.

### Description

4 `vscanf_s` 함수는 `scanf_s`와 동등하되, 가변 인수 목록이 `arg`로 대체된다는 점이 다르다. `arg`는 `va_start` 매크로(그리고 뒤이은 `va_arg` 호출들)에 의해 초기화되어 있어야 한다. `vscanf_s` 함수는 `va_end` 매크로를 호출하지 않는다.485)

### Returns

5 `vscanf_s` 함수는 입력 실패가 어떤 변환보다 먼저 발생했거나 runtime-constraint violation이 있었으면 매크로 `EOF` 값을 반환한다. 그렇지 않으면 `vscanf_s` 함수는 대입된 입력 항목 수를 반환한다. 이 값은 조기 matching failure가 발생한 경우 제공된 수보다 적을 수도 있고 심지어 0일 수도 있다.

###### K.3.5.3.12 The `vsnprintf_s` function

### Synopsis

```c
#define __STDC_WANT_LIB_EXT1__ 1
#include <stdarg.h>
#include <stdio.h>
int vsnprintf_s(char *restrict s, rsize_t n, const char *restrict format,
                va_list arg);
```

### Runtime-constraints

2 `s`와 `format`은 모두 null pointer여서는 안 된다. `n`은 0과 같아도 안 되고 `RSIZE_MAX`보다 커도 안 된다. `%n` 지정자486)는(flags, field width, precision으로 수정되었는지와 관계없이) `format`이 가리키는 문자열에 나타나서는 안 된다. `vsnprintf_s`에 전달되는 인수 중 `%s` 지정자에 대응하는 인수는 null pointer여서는 안 된다. encoding error가 발생해서도 안 된다.

3 runtime-constraint violation이 있으면, `s`가 null pointer가 아니고 `n`이 0보다 크며 `RSIZE_MAX` 이하인 경우 `vsnprintf_s` 함수는 `s[0]`를 null 문자로 설정한다.

### Description

4 `vsnprintf_s` 함수는 위에 열거한 명시적 runtime-constraint를 제외하면 `vsnprintf` 함수와 동등하다.

5 `vsnprintf_s` 함수는 `vsprintf_s`와 달리, 결과를 `s`가 가리키는 배열 안에 맞도록 잘라낸다.

### Returns

6 `vsnprintf_s` 함수는 `n`이 충분히 컸다면 기록되었을 문자 수를, 끝의 null 문자를 제외하고 반환한다. runtime-constraint violation이 발생하면 음수 값을 반환한다. 따라서 반환값이 음수가 아니고 동시에 `n`보다 작은 경우에만 null 종료된 출력이 완전히 기록된 것이다.

###### K.3.5.3.13 The `vsprintf_s` function

### Synopsis

```c
#define __STDC_WANT_LIB_EXT1__ 1
#include <stdarg.h>
#include <stdio.h>
int vsprintf_s(char * restrict s, rsize_t n, const char * restrict format,
               va_list arg);
```

### Runtime-constraints

2 `s`와 `format`은 모두 null pointer여서는 안 된다. `n`은 0과 같아도 안 되고 `RSIZE_MAX`보다 커도 안 된다. 결과를 `s`가 가리키는 배열에 기록하는 데 필요한 문자 수(끝의 null 문자 포함)는 `n`보다 커서는 안 된다. `%n` 지정자487)는(flags, field width, precision으로 수정되었는지와 관계없이) `format`이 가리키는 문자열에 나타나서는 안 된다. `vsprintf_s`에 전달되는 인수 중 `%s` 지정자에 대응하는 인수는 null pointer여서는 안 된다. encoding error가 발생해서도 안 된다.

3 runtime-constraint violation이 있으면, `s`가 null pointer가 아니고 `n`이 0보다 크며 `RSIZE_MAX` 이하인 경우 `vsprintf_s` 함수는 `s[0]`를 null 문자로 설정한다.

### Description

4 `vsprintf_s` 함수는 매개변수 `n`과 위에 열거한 명시적 runtime-constraint를 제외하면 `vsprintf` 함수와 동등하다.

5 `vsprintf_s` 함수는 `vsnprintf_s`와 달리, 결과가 `s`가 가리키는 배열에 비해 너무 큰 경우를 runtime-constraint violation으로 취급한다.

### Returns

6 runtime-constraint violation이 발생하지 않았다면 `vsprintf_s` 함수는 배열에 기록한 문자 수를, 끝의 null 문자를 제외하고 반환한다. encoding error가 발생하면 `vsprintf_s`는 음수 값을 반환한다. 그 밖의 runtime-constraint violation이 발생하면 `vsprintf_s`는 0을 반환한다.

###### K.3.5.3.14 The `vsscanf_s` function

### Synopsis

```c
#define __STDC_WANT_LIB_EXT1__ 1
#include <stdarg.h>
#include <stdio.h>
int vsscanf_s(const char *restrict s, const char *restrict format, va_list arg);
```

### Runtime-constraints

2 `s`와 `format`은 모두 null pointer여서는 안 된다. 변환된 입력을 저장하기 위해 간접 참조되는 어떤 인수도 null pointer여서는 안 된다.

3 runtime-constraint violation이 있으면 `vsscanf_s` 함수는 더 이상의 입력을 시도하지 않으며, runtime-constraint violation을 발견하기 전에 `vsscanf_s`가 어느 정도까지 입력을 수행했는지는 unspecified이다.

### Description

4 `vsscanf_s` 함수는 `sscanf_s`와 동등하되, 가변 인수 목록이 `arg`로 대체된다는 점이 다르다. `arg`는 `va_start` 매크로(그리고 뒤이은 `va_arg` 호출들)에 의해 초기화되어 있어야 한다. `vsscanf_s` 함수는 `va_end` 매크로를 호출하지 않는다.488)

### Returns

5 `vsscanf_s` 함수는 입력 실패가 어떤 변환보다 먼저 발생했거나 runtime-constraint violation이 있었으면 매크로 `EOF` 값을 반환한다. 그렇지 않으면 `vsscanf_s` 함수는 대입된 입력 항목 수를 반환한다. 이 값은 조기 matching failure가 발생한 경우 제공된 수보다 적을 수도 있고 심지어 0일 수도 있다.

##### K.3.5.4 Character input/output functions

###### K.3.5.4.1 The `gets_s` function

### Synopsis

```c
#define __STDC_WANT_LIB_EXT1__ 1
#include <stdio.h>
char *gets_s(char *s, rsize_t n);
```

### Runtime-constraints

2 `s`는 null pointer여서는 안 된다. `n`은 0과 같아도 안 되고 `RSIZE_MAX`보다 커도 안 된다. `stdin`에서 `n-1`개의 문자를 읽는 동안에 new-line 문자, end-of-file, 또는 read error가 발생해야 한다.489)

3 runtime-constraint violation이 있으면, `stdin`에서 new-line 문자를 읽거나 end-of-file 또는 read error가 발생할 때까지 문자를 읽어 버린다. 그리고 `s`가 null pointer가 아니면 `s[0]`를 null 문자로 설정한다.

### Description

4 `gets_s` 함수는 `stdin`이 가리키는 stream에서, `s`가 가리키는 배열 안으로 `n`이 지정한 문자 수보다 하나 적은 수까지 읽는다. new-line 문자(이는 버려진다)를 읽은 뒤나 end-of-file 뒤에는 추가 문자를 읽지 않는다. 버려진 new-line 문자는 읽은 문자 수에 포함되지 않는다. 배열에 읽어 들인 마지막 문자 바로 뒤에는 null 문자가 기록된다.

5 end-of-file을 만났는데 배열에 아무 문자도 읽히지 않았거나, 동작 중 read error가 발생하면 `s[0]`는 null 문자로 설정되고 `s`의 다른 원소들은 unspecified 값을 갖는다.

### Recommended practice

6 `fgets` 함수는 적절히 작성된 프로그램이 결과 배열에 저장하기엔 너무 긴 입력 줄도 안전하게 처리할 수 있게 해 준다. 일반적으로 이는 `fgets` 호출자가 결과 배열에 new-line 문자가 있는지 없는지에 주의를 기울여야 함을 뜻한다. 일반적으로 `gets_s` 대신 `fgets`를 사용하고, 필요하다면 new-line 문자에 기초한 추가 처리를 함께 고려하라.

### Returns

7 `gets_s` 함수는 성공하면 `s`를 반환한다. runtime-constraint violation이 있었거나, end-of-file을 만났고 배열에 아무 문자도 읽히지 않았거나, 동작 중 read error가 발생했으면 null pointer를 반환한다.

465) `__STDC_LIB_EXT1__`를 정의하지 않는 구현은 이 규정들에 부합할 필요가 없다.  
466) 이 문서의 향후 개정판은 `__STDC_WANT_LIB_EXT1__`의 다른 값들에 대한 의미를 정의할 수도 있다.  
467) 7.1.3 하위절은 구현이 헤더에서 사용할 수 있는 특정 이름과 이름 패턴을 예약한다. 그 밖의 이름은 예약되지 않으며, conforming implementation은 그것들을 사용할 수 없다. K.3 및 그 하위절들에서 정의된 이름들 가운데 일부는 예약되지만 일부는 그렇지 않다. 예약되지 않은 이름이 `__STDC_WANT_LIB_EXT1__`가 0으로 정의되었을 때 헤더 안에서 정의된다면 그 구현은 conforming이 아니다.  
468) runtime-constraint가 undefined behavior의 많은 경우를 대체하지만, 이 annex 안에는 여전히 undefined behavior가 존재한다. 구현은 undefined behavior의 어떤 경우라도 검출하여 runtime-constraint handler를 호출함으로써 runtime-constraint violation으로 취급해도 된다. 이 권한은 undefined behavior의 정의에서 직접 나온다.  
469) 프로그래밍 스타일 관점에서 `errno_t`는 `errno`에 들어갈 수 있는 값만 다루는 무언가의 형으로 사용할 수 있다. 예를 들어 `errno` 값을 반환하는 함수는 반환 형을 `errno_t`로 선언할 수 있다.  
470) `<stdint.h>`의 `RSIZE_MAX` 매크로 설명을 보라.  
471) 매크로 `RSIZE_MAX`는 constant expression으로 확장될 필요는 없다.  
472) `tmpnam_s` 함수가 생성한 문자열로 만든 파일은, 그 이름이 구현의 일반적인 이름 규칙으로 생성되는 이름과 충돌하지 않을 것으로 기대된다는 의미에서만 temporary이다. 사용이 끝났을 때와 프로그램 종료 전에 그런 파일을 제거하려면 여전히 `remove` 함수를 사용해야 한다.  
473) 구현은 `tmpnam`이 `tmpnam_s`를 호출하게 만들 수 있다(아마 temporary file에 대해 하나의 naming convention만 두기 위해서). 그러나 그렇게 할 필요는 없다.  
474) 이는 `fopen`으로 그 파일을 만들었을 때 가졌을 것과 같은 권한이다.  
475) 문자 `%n`이 연속으로 나타나더라도 그것이 `%n` 지정자로 해석되지 않는 경우에는 runtime-constraint violation이 아니다. 예를 들어 format 문자열 전체가 `%%n`인 경우가 그렇다.  
476) 구현은 어떤 undefined behavior도 runtime-constraint violation으로 취급할 수 있으므로, `format`이 가리키는 문자열 안의 지원되지 않는 지정자도 runtime-constraint violation으로 취급할 수 있다.  
477) 구현은 어떤 undefined behavior도 runtime-constraint violation으로 취급할 수 있으므로, `format`이 가리키는 문자열 안의 지원되지 않는 지정자도 runtime-constraint violation으로 취급할 수 있다.  
478) format을 번역 시점에 알 수 있다면, 구현은 `c`, `s`, `[` 변환 지정자의 결과를 저장하는 데 사용되는 인수 뒤에 `rsize_t`와 호환되는 형의 인수가 오지 않는 경우 diagnostic을 낼 수 있다. format을 번역 시점에 알 수 없더라도 제한된 검사 정도는 가능하다. 예를 들어 구현은 `format` 뒤의 각 인수 중 형이 `char`, `signed char`, `unsigned char`, `void`에 대한 pointer인 인수에 대해, 그 뒤에 `rsize_t`와 호환되는 형의 인수가 오지 않으면 diagnostic을 낼 수 있다. 그 pointer가 `hh` 길이 수정자를 사용하는 변환 지정자에 사용되는 것이 아니라면 길이 인수가 그 pointer 인수 뒤에 올 것으로 기대된다는 경고를 낼 수 있다. 또 다른 유용한 diagnostic은 `format` 뒤에 오는 non-pointer 인수 중 `rsize_t`와 호환되는 형이 아닌 것을 표시하는 것이다.  
479) 문자 `%n`이 연속으로 나타나더라도 그것이 `%n` 지정자로 해석되지 않는 경우에는 runtime-constraint violation이 아니다. 예를 들어 format 문자열 전체가 `%%n`인 경우가 그렇다.  
480) 문자 `%n`이 연속으로 나타나더라도 그것이 `%n` 지정자로 해석되지 않는 경우에는 runtime-constraint violation이 아니다. 예를 들어 format 문자열 전체가 `%%n`인 경우가 그렇다.  
481) 문자 `%n`이 연속으로 나타나더라도 그것이 `%n` 지정자로 해석되지 않는 경우에는 runtime-constraint violation이 아니다. 예를 들어 format 문자열 전체가 `%%n`인 경우가 그렇다.  
482) 문자 `%n`이 연속으로 나타나더라도 그것이 `%n` 지정자로 해석되지 않는 경우에는 runtime-constraint violation이 아니다. 예를 들어 format 문자열 전체가 `%%n`인 경우가 그렇다.  
483) 함수 `vfprintf_s`, `vfscanf_s`, `vprintf_s`, `vscanf_s`, `vsnprintf_s`, `vsprintf_s`, `vsscanf_s`는 `va_arg` 매크로를 호출하므로, 반환 후의 `arg` 표현은 indeterminate이다.  
484) 문자 `%n`이 연속으로 나타나더라도 그것이 `%n` 지정자로 해석되지 않는 경우에는 runtime-constraint violation이 아니다. 예를 들어 format 문자열 전체가 `%%n`인 경우가 그렇다.  
485) 함수 `vfprintf_s`, `vfscanf_s`, `vprintf_s`, `vscanf_s`, `vsnprintf_s`, `vsprintf_s`, `vsscanf_s`는 `va_arg` 매크로를 호출하므로, 반환 후의 `arg` 표현은 indeterminate이다.  
486) 문자 `%n`이 연속으로 나타나더라도 그것이 `%n` 지정자로 해석되지 않는 경우에는 runtime-constraint violation이 아니다. 예를 들어 format 문자열 전체가 `%%n`인 경우가 그렇다.  
487) 문자 `%n`이 연속으로 나타나더라도 그것이 `%n` 지정자로 해석되지 않는 경우에는 runtime-constraint violation이 아니다. 예를 들어 format 문자열 전체가 `%%n`인 경우가 그렇다.  
488) 함수 `vfprintf_s`, `vfscanf_s`, `vprintf_s`, `vscanf_s`, `vsnprintf_s`, `vsprintf_s`, `vsscanf_s`는 `va_arg` 매크로를 호출하므로, 반환 후의 `arg` 값은 indeterminate이다.  
489) `gets_s` 함수는 과거의 `gets` 함수와 달리, 입력 줄이 그것을 저장할 buffer를 넘치게 하는 상황을 runtime-constraint violation으로 만든다. 또한 `fgets` 함수와 달리 `gets_s`는 입력 줄과 `gets_s`의 성공적인 호출 사이에 일대일 대응 관계를 유지한다. `gets`를 사용하는 프로그램은 이런 관계를 기대한다.
