# ISO/IEC 9899:2023 (N3054) 번역

원본: `C23/splits/out_offset19/53_P21_annex_K_part03.pdf`  
범위: Annex K.3.8.1 ~ K.3.9.2.3.1

## Annex K

(normative)

## Bounds-checking interfaces

### K.3.8 Date and time `<time.h>` (계속)

#### K.3.8.1 Components of time

1 broken-down time은 `tm` 구조체의 각 member 값이 정상 범위에 있으면 normalized되어 있다고 한다.516)

#### K.3.8.2 Time conversion functions

1 `strftime` 함수와 마찬가지로 `asctime_s` 및 `ctime_s` 함수는 static object에 대한 pointer를 반환하지 않으며, 다른 library function이 이들을 호출하는 것이 허용된다.

##### K.3.8.2.1 The `asctime_s` function

### Synopsis

```c
#define __STDC_WANT_LIB_EXT1__ 1
#include <time.h>
errno_t asctime_s(char *s, rsize_t maxsize, const struct tm *timeptr);
```

### Runtime-constraints

2 `s`와 `timeptr`는 모두 null pointer여서는 안 된다. `maxsize`는 26보다 작아서는 안 되고 `RSIZE_MAX`보다 커서도 안 된다. `timeptr`가 가리키는 broken-down time은 normalized되어 있어야 한다. `timeptr`가 가리키는 broken-down time이 표현하는 calendar year는 0년보다 작아서는 안 되고 9999년보다 커서도 안 된다.

3 runtime-constraint violation이 있으면 시간을 변환하려는 시도는 하지 않으며, `s`가 null pointer가 아니고 `maxsize`가 0이 아니며 `RSIZE_MAX`보다 크지 않으면 `s[0]`을 null 문자로 설정한다.

### Description

4 `asctime_s` 함수는 `timeptr`가 가리키는 구조체 안의 normalized broken-down time을 다음 형식의 26문자 문자열(null 문자 포함)로 변환한다.

```text
Sun Sep 16 01:03:52 1973\n\0
```

이 문자열을 구성하는 필드는 순서대로 다음과 같다.

1. `timeptr->tm_wday`가 나타내는 요일 이름. 다음의 세 글자 weekday name을 사용한다: `Sun`, `Mon`, `Tue`, `Wed`, `Thu`, `Fri`, `Sat`
2. 공백 문자
3. `timeptr->tm_mon`이 나타내는 월 이름. 다음의 세 글자 month name을 사용한다: `Jan`, `Feb`, `Mar`, `Apr`, `May`, `Jun`, `Jul`, `Aug`, `Sep`, `Oct`, `Nov`, `Dec`
4. 공백 문자
5. `timeptr->tm_mday`의 값. `fprintf` 형식 `"%2d"`로 출력한 것처럼 표현한다.
6. 공백 문자
7. `timeptr->tm_hour`의 값. `fprintf` 형식 `"%.2d"`로 출력한 것처럼 표현한다.
8. 콜론 문자
9. `timeptr->tm_min`의 값. `fprintf` 형식 `"%.2d"`로 출력한 것처럼 표현한다.
10. 콜론 문자
11. `timeptr->tm_sec`의 값. `fprintf` 형식 `"%.2d"`로 출력한 것처럼 표현한다.
12. 공백 문자
13. `timeptr->tm_year + 1900`의 값. `fprintf` 형식 `"%4d"`로 출력한 것처럼 표현한다.
14. 개행 문자
15. null 문자

### Recommended practice

`strftime` 함수는 더 유연한 formatting을 허용하고 locale-specific 동작도 지원한다. `asctime_s` 함수가 만드는 결과 문자열의 정확한 형식이 꼭 필요하지 않다면, 대신 `strftime` 함수를 고려하라.

### Returns

5 `asctime_s` 함수는 시간이 성공적으로 변환되어 `s`가 가리키는 배열에 저장되었으면 0을 반환한다. 그렇지 않으면 0이 아닌 값을 반환한다.

##### K.3.8.2.2 The `ctime_s` function

### Synopsis

```c
#define __STDC_WANT_LIB_EXT1__ 1
#include <time.h>
errno_t ctime_s(char *s, rsize_t maxsize, const time_t *timer);
```

### Runtime-constraints

2 `s`와 `timer`는 모두 null pointer여서는 안 된다. `maxsize`는 26보다 작아서는 안 되고 `RSIZE_MAX`보다 커서도 안 된다.

3 runtime-constraint violation이 있으면 `s`가 null pointer가 아니고 `maxsize`가 0이 아니며 `RSIZE_MAX`보다 크지 않은 경우 `s[0]`을 null 문자로 설정한다.

### Description

4 `ctime_s` 함수는 `timer`가 가리키는 calendar time을 local time 문자열 형태로 변환한다. 이는 다음과 동등하다.

```c
asctime_s(s, maxsize, localtime_s(timer, &(struct tm){ 0 }))
```

### Recommended practice

`strftime` 함수는 더 유연한 formatting을 허용하고 locale-specific 동작도 지원한다. `ctime_s` 함수가 만드는 결과 문자열의 정확한 형식이 꼭 필요하지 않다면, 대신 `strftime` 함수를 고려하라.

### Returns

5 `ctime_s` 함수는 시간이 성공적으로 변환되어 `s`가 가리키는 배열에 저장되었으면 0을 반환한다. 그렇지 않으면 0이 아닌 값을 반환한다.

##### K.3.8.2.3 The `gmtime_s` function

### Synopsis

```c
#define __STDC_WANT_LIB_EXT1__ 1
#include <time.h>
struct tm *gmtime_s(const time_t * restrict timer, struct tm * restrict result);
```

### Runtime-constraints

2 `timer`와 `result`는 모두 null pointer여서는 안 된다.

3 runtime-constraint violation이 있으면 시간을 변환하려는 시도를 하지 않는다.

### Description

4 `gmtime_s` 함수는 `timer`가 가리키는 calendar time을 UTC로 표현된 broken-down time으로 변환한다. 변환된 broken-down time은 `result`가 가리키는 구조체에 저장된다.

### Returns

5 `gmtime_s` 함수는 `result`를 반환하며, 지정한 시간이 UTC로 변환될 수 없거나 runtime-constraint violation이 있으면 null pointer를 반환한다.

##### K.3.8.2.4 The `localtime_s` function

### Synopsis

```c
#define __STDC_WANT_LIB_EXT1__ 1
#include <time.h>
struct tm *localtime_s(const time_t *restrict timer, struct tm *restrict result);
```

### Runtime-constraints

2 `timer`와 `result`는 모두 null pointer여서는 안 된다.

3 runtime-constraint violation이 있으면 시간을 변환하려는 시도를 하지 않는다.

### Description

4 `localtime_s` 함수는 `timer`가 가리키는 calendar time을 local time으로 표현된 broken-down time으로 변환한다. 변환된 broken-down time은 `result`가 가리키는 구조체에 저장된다.

### Returns

5 `localtime_s` 함수는 `result`를 반환하며, 지정한 시간이 local time으로 변환될 수 없거나 runtime-constraint violation이 있으면 null pointer를 반환한다.

### K.3.9 Extended multibyte and wide character utilities `<wchar.h>`

1 헤더 `<wchar.h>`는 두 개의 형을 정의한다.

2 그 형은 다음과 같다.

```c
errno_t
```

이는 형 `int`이고,

```c
rsize_t
```

이는 형 `size_t`이다.

3 명시적으로 달리 말하지 않는 한, 이 하위절에 설명된 함수의 실행으로 겹치는 object들 사이에서 복사가 일어나면 그 object들은 unspecified 값을 갖는다.

#### K.3.9.1 Formatted wide character input/output functions

##### K.3.9.1.1 The `fwprintf_s` function

### Synopsis

```c
#define __STDC_WANT_LIB_EXT1__ 1
#include <wchar.h>
int fwprintf_s(FILE * restrict stream, const wchar_t * restrict format, ...);
```

### Runtime-constraints

2 `stream`과 `format`은 모두 null pointer여서는 안 된다. `%n` 지정자517)는(flags, field width, precision으로 수정되었는지와 관계없이) `format`이 가리키는 wide string에 나타나서는 안 된다. `fwprintf_s`에 전달되는 인수 중 `%s` 지정자에 대응하는 인수는 null pointer여서는 안 된다.

3 runtime-constraint violation이 있으면 `fwprintf_s` 함수는 더 이상의 출력을 시도하지 않으며, runtime-constraint violation을 발견하기 전에 `fwprintf_s`가 어느 정도까지 출력을 수행했는지는 unspecified이다.

### Description

4 `fwprintf_s` 함수는 위에 열거한 명시적 runtime-constraint를 제외하면 `fwprintf` 함수와 동등하다.

### Returns

5 `fwprintf_s` 함수는 전송된 wide character 수를 반환하고, output error, encoding error, 또는 runtime-constraint violation이 발생하면 음수 값을 반환한다.

##### K.3.9.1.2 The `fwscanf_s` function

### Synopsis

```c
#define __STDC_WANT_LIB_EXT1__ 1
#include <stdio.h>
#include <wchar.h>
int fwscanf_s(FILE * restrict stream, const wchar_t * restrict format, ...);
```

### Runtime-constraints

2 `stream`과 `format`은 모두 null pointer여서는 안 된다. 변환된 입력을 저장하기 위해 간접 참조되는 어떤 인수도 null pointer여서는 안 된다.

3 runtime-constraint violation이 있으면 `fwscanf_s` 함수는 더 이상의 입력을 시도하지 않으며, runtime-constraint violation을 발견하기 전에 `fwscanf_s`가 어느 정도까지 입력을 수행했는지는 unspecified이다.

### Description

4 `fwscanf_s` 함수는 `fwscanf`와 동등하지만, `c`, `s`, `[` 변환 지정자는(대입 억제가 `*`로 지시되지 않는 한) 한 쌍의 인수에 적용된다는 점이 다르다. 이 인수 쌍의 첫 번째 인수는 `fwscanf`와 동일하다. 그 인수 바로 뒤에는 두 번째 인수가 인수 목록에 오며, 그 형은 `size_t`이고, 이 값은 쌍의 첫 번째 인수가 가리키는 배열의 원소 수를 나타낸다. 첫 번째 인수가 scalar object를 가리키는 경우, 그것은 원소 하나짜리 배열로 간주한다.518)

5 변환된 입력(끝의 null 문자 포함)을 담기에는 receiving object의 원소 수가 부족하면 matching failure가 발생한다.

### Returns

6 `fwscanf_s` 함수는 입력 실패가 어떤 변환보다 먼저 발생했거나 runtime-constraint violation이 있었으면 매크로 `EOF` 값을 반환한다. 그렇지 않으면 `fwscanf_s` 함수는 대입된 입력 항목 수를 반환한다. 이 값은 조기 matching failure가 발생한 경우 제공된 수보다 적을 수도 있고 심지어 0일 수도 있다.

##### K.3.9.1.3 The `snwprintf_s` function

### Synopsis

```c
#define __STDC_WANT_LIB_EXT1__ 1
#include <wchar.h>
int snwprintf_s(wchar_t * restrict s, rsize_t n, const wchar_t * restrict format,
                ...);
```

### Runtime-constraints

2 `s`와 `format`은 모두 null pointer여서는 안 된다. `n`은 0과 같아도 안 되고 `RSIZE_MAX/sizeof(wchar_t)`보다 커도 안 된다. `%n` 지정자519)는(flags, field width, precision으로 수정되었는지와 관계없이) `format`이 가리키는 wide string에 나타나서는 안 된다. `snwprintf_s`에 전달되는 인수 중 `%s` 지정자에 대응하는 인수는 null pointer여서는 안 된다. encoding error가 발생해서도 안 된다.

3 runtime-constraint violation이 있으면, `s`가 null pointer가 아니고 `n`이 0보다 크며 `RSIZE_MAX/sizeof(wchar_t)` 이하인 경우 `snwprintf_s` 함수는 `s[0]`을 null wide character로 설정한다.

### Description

4 `snwprintf_s` 함수는 위에 열거한 명시적 runtime-constraint를 제외하면 `swprintf` 함수와 동등하다.

5 `snwprintf_s` 함수는 `swprintf_s`와 달리, 결과를 `s`가 가리키는 배열 안에 맞도록 잘라낸다.

### Returns

6 `snwprintf_s` 함수는 `n`이 충분히 컸다면 기록되었을 wide character 수를, 끝의 null wide character는 제외하고, 반환한다. runtime-constraint violation이 발생하면 음수 값을 반환한다. 따라서 반환값이 음수가 아니고 동시에 `n`보다 작은 경우에만 null 종료된 출력이 완전히 기록된 것이다.

##### K.3.9.1.4 The `swprintf_s` function

### Synopsis

```c
#define __STDC_WANT_LIB_EXT1__ 1
#include <wchar.h>
int swprintf_s(wchar_t * restrict s, rsize_t n, const wchar_t * restrict format,
               ...);
```

### Runtime-constraints

2 `s`와 `format`은 모두 null pointer여서는 안 된다. `n`은 0과 같아도 안 되고 `RSIZE_MAX/sizeof(wchar_t)`보다 커도 안 된다. 결과를 `s`가 가리키는 배열에 기록하는 데 필요한 wide character 수(끝의 null 포함)는 `n`보다 커서는 안 된다. `%n` 지정자520)는(flags, field width, precision으로 수정되었는지와 관계없이) `format`이 가리키는 wide string에 나타나서는 안 된다. `swprintf_s`에 전달되는 인수 중 `%s` 지정자에 대응하는 인수는 null pointer여서는 안 된다. encoding error가 발생해서도 안 된다.

3 runtime-constraint violation이 있으면, `s`가 null pointer가 아니고 `n`이 0보다 크며 `RSIZE_MAX/sizeof(wchar_t)` 이하인 경우 `swprintf_s` 함수는 `s[0]`을 null wide character로 설정한다.

### Description

4 `swprintf_s` 함수는 위에 열거한 명시적 runtime-constraint를 제외하면 `swprintf` 함수와 동등하다.

5 `swprintf_s` 함수는 `snwprintf_s`와 달리, 결과가 `s`가 가리키는 배열에 비해 너무 큰 경우를 runtime-constraint violation으로 취급한다.

### Returns

6 runtime-constraint violation이 발생하지 않았다면 `swprintf_s` 함수는 배열에 기록한 wide character 수를, 끝의 null wide character는 제외하고, 반환한다. encoding error가 발생했거나 `n`개 이상의 wide character 기록이 요구되면 `swprintf_s`는 음수 값을 반환한다. 그 밖의 runtime-constraint violation이 발생하면 `swprintf_s`는 0을 반환한다.

##### K.3.9.1.5 The `swscanf_s` function

### Synopsis

```c
#define __STDC_WANT_LIB_EXT1__ 1
#include <wchar.h>
int swscanf_s(const wchar_t * restrict s, const wchar_t * restrict format, ...);
```

### Runtime-constraints

2 `s`와 `format`은 모두 null pointer여서는 안 된다. 변환된 입력을 저장하기 위해 간접 참조되는 어떤 인수도 null pointer여서는 안 된다.

3 runtime-constraint violation이 있으면 `swscanf_s` 함수는 더 이상의 입력을 시도하지 않으며, runtime-constraint violation을 발견하기 전에 `swscanf_s`가 어느 정도까지 입력을 수행했는지는 unspecified이다.

### Description

4 `swscanf_s` 함수는 `fwscanf_s`와 동등하지만, `s` 인수가 stream이 아니라 입력을 얻을 wide string을 지정한다는 점이 다르다. wide string의 끝에 도달하는 것은 `fwscanf_s` 함수에서 end-of-file을 만나는 것과 같다.

### Returns

5 `swscanf_s` 함수는 입력 실패가 어떤 변환보다 먼저 발생했거나 runtime-constraint violation이 있었으면 매크로 `EOF` 값을 반환한다. 그렇지 않으면 `swscanf_s` 함수는 대입된 입력 항목 수를 반환한다. 이 값은 조기 matching failure가 발생한 경우 제공된 수보다 적을 수도 있고 심지어 0일 수도 있다.

##### K.3.9.1.6 The `vfwprintf_s` function

### Synopsis

```c
#define __STDC_WANT_LIB_EXT1__ 1
#include <stdarg.h>
#include <stdio.h>
#include <wchar.h>
int vfwprintf_s(FILE * restrict stream, const wchar_t * restrict format,
                va_list arg);
```

### Runtime-constraints

2 `stream`과 `format`은 모두 null pointer여서는 안 된다. `%n` 지정자521)는(flags, field width, precision으로 수정되었는지와 관계없이) `format`이 가리키는 wide string에 나타나서는 안 된다. `vfwprintf_s`에 전달되는 인수 중 `%s` 지정자에 대응하는 인수는 null pointer여서는 안 된다.

3 runtime-constraint violation이 있으면 `vfwprintf_s` 함수는 더 이상의 출력을 시도하지 않으며, runtime-constraint violation을 발견하기 전에 `vfwprintf_s`가 어느 정도까지 출력을 수행했는지는 unspecified이다.

### Description

4 `vfwprintf_s` 함수는 위에 열거한 명시적 runtime-constraint를 제외하면 `vfwprintf` 함수와 동등하다.

### Returns

5 `vfwprintf_s` 함수는 전송된 wide character 수를 반환하고, output error, encoding error, 또는 runtime-constraint violation이 발생하면 음수 값을 반환한다.

##### K.3.9.1.7 The `vfwscanf_s` function

### Synopsis

```c
#define __STDC_WANT_LIB_EXT1__ 1
#include <stdarg.h>
#include <stdio.h>
#include <wchar.h>
int vfwscanf_s(FILE * restrict stream, const wchar_t * restrict format,
               va_list arg);
```

### Runtime-constraints

2 `stream`과 `format`은 모두 null pointer여서는 안 된다. 변환된 입력을 저장하기 위해 간접 참조되는 어떤 인수도 null pointer여서는 안 된다.

3 runtime-constraint violation이 있으면 `vfwscanf_s` 함수는 더 이상의 입력을 시도하지 않으며, runtime-constraint violation을 발견하기 전에 `vfwscanf_s`가 어느 정도까지 입력을 수행했는지는 unspecified이다.

### Description

4 `vfwscanf_s` 함수는 `fwscanf_s`와 동등하되, 가변 인수 목록이 `arg`로 대체된다는 점이 다르다. `arg`는 `va_start` 매크로(그리고 뒤이은 `va_arg` 호출들)에 의해 초기화되어 있어야 한다. `vfwscanf_s` 함수는 `va_end` 매크로를 호출하지 않는다.522)

### Returns

5 `vfwscanf_s` 함수는 입력 실패가 어떤 변환보다 먼저 발생했거나 runtime-constraint violation이 있었으면 매크로 `EOF` 값을 반환한다. 그렇지 않으면 `vfwscanf_s` 함수는 대입된 입력 항목 수를 반환한다. 이 값은 조기 matching failure가 발생한 경우 제공된 수보다 적을 수도 있고 심지어 0일 수도 있다.

##### K.3.9.1.8 The `vsnwprintf_s` function

### Synopsis

```c
#define __STDC_WANT_LIB_EXT1__ 1
#include <stdarg.h>
#include <wchar.h>
int vsnwprintf_s(wchar_t *restrict s, rsize_t n, const wchar_t *restrict format,
                 va_list arg);
```

### Runtime-constraints

2 `s`와 `format`은 모두 null pointer여서는 안 된다. `n`은 0과 같아도 안 되고 `RSIZE_MAX/sizeof(wchar_t)`보다 커도 안 된다. `%n` 지정자523)는(flags, field width, precision으로 수정되었는지와 관계없이) `format`이 가리키는 wide string에 나타나서는 안 된다. `vsnwprintf_s`에 전달되는 인수 중 `%s` 지정자에 대응하는 인수는 null pointer여서는 안 된다. encoding error가 발생해서도 안 된다.

3 runtime-constraint violation이 있으면, `s`가 null pointer가 아니고 `n`이 0보다 크며 `RSIZE_MAX/sizeof(wchar_t)` 이하인 경우 `vsnwprintf_s` 함수는 `s[0]`을 null wide character로 설정한다.

### Description

4 `vsnwprintf_s` 함수는 위에 열거한 명시적 runtime-constraint를 제외하면 `vswprintf` 함수와 동등하다.

5 `vsnwprintf_s` 함수는 `vswprintf_s`와 달리, 결과를 `s`가 가리키는 배열 안에 맞도록 잘라낸다.

### Returns

6 `vsnwprintf_s` 함수는 `n`이 충분히 컸다면 기록되었을 wide character 수를, 끝의 null 문자는 제외하고, 반환한다. runtime-constraint violation이 발생하면 음수 값을 반환한다. 따라서 반환값이 음수가 아니고 동시에 `n`보다 작은 경우에만 null 종료된 출력이 완전히 기록된 것이다.

##### K.3.9.1.9 The `vswprintf_s` function

### Synopsis

```c
#define __STDC_WANT_LIB_EXT1__ 1
#include <stdarg.h>
#include <wchar.h>
int vswprintf_s(wchar_t *restrict s, rsize_t n, const wchar_t *restrict format,
                va_list arg);
```

### Runtime-constraints

2 `s`와 `format`은 모두 null pointer여서는 안 된다. `n`은 0과 같아도 안 되고 `RSIZE_MAX/sizeof(wchar_t)`보다 커도 안 된다. 결과를 `s`가 가리키는 배열에 기록하는 데 필요한 wide character 수(끝의 null 포함)는 `n`보다 커서는 안 된다. `%n` 지정자524)는(flags, field width, precision으로 수정되었는지와 관계없이) `format`이 가리키는 wide string에 나타나서는 안 된다. `vswprintf_s`에 전달되는 인수 중 `%s` 지정자에 대응하는 인수는 null pointer여서는 안 된다. encoding error가 발생해서도 안 된다.

3 runtime-constraint violation이 있으면, `s`가 null pointer가 아니고 `n`이 0보다 크며 `RSIZE_MAX/sizeof(wchar_t)` 이하인 경우 `vswprintf_s` 함수는 `s[0]`을 null wide character로 설정한다.

### Description

4 `vswprintf_s` 함수는 위에 열거한 명시적 runtime-constraint를 제외하면 `vswprintf` 함수와 동등하다.

5 `vswprintf_s` 함수는 `vsnwprintf_s`와 달리, 결과가 `s`가 가리키는 배열에 비해 너무 큰 경우를 runtime-constraint violation으로 취급한다.

### Returns

6 runtime-constraint violation이 발생하지 않았다면 `vswprintf_s` 함수는 배열에 기록한 wide character 수를, 끝의 null wide character는 제외하고, 반환한다. encoding error가 발생했거나 `n`개 이상의 wide character 기록이 요구되면 `vswprintf_s`는 음수 값을 반환한다. 그 밖의 runtime-constraint violation이 발생하면 `vswprintf_s`는 0을 반환한다.

##### K.3.9.1.10 The `vswscanf_s` function

### Synopsis

```c
#define __STDC_WANT_LIB_EXT1__ 1
#include <stdarg.h>
#include <wchar.h>
int vswscanf_s(const wchar_t * restrict s, const wchar_t * restrict format,
               va_list arg);
```

### Runtime-constraints

2 `s`와 `format`은 모두 null pointer여서는 안 된다. 변환된 입력을 저장하기 위해 간접 참조되는 어떤 인수도 null pointer여서는 안 된다.

3 runtime-constraint violation이 있으면 `vswscanf_s` 함수는 더 이상의 입력을 시도하지 않으며, runtime-constraint violation을 발견하기 전에 `vswscanf_s`가 어느 정도까지 입력을 수행했는지는 unspecified이다.

### Description

4 `vswscanf_s` 함수는 `swscanf_s`와 동등하되, 가변 인수 목록이 `arg`로 대체된다는 점이 다르다. `arg`는 `va_start` 매크로(그리고 뒤이은 `va_arg` 호출들)에 의해 초기화되어 있어야 한다. `vswscanf_s` 함수는 `va_end` 매크로를 호출하지 않는다.525)

### Returns

5 `vswscanf_s` 함수는 입력 실패가 어떤 변환보다 먼저 발생했거나 runtime-constraint violation이 있었으면 매크로 `EOF` 값을 반환한다. 그렇지 않으면 `vswscanf_s` 함수는 대입된 입력 항목 수를 반환한다. 이 값은 조기 matching failure가 발생한 경우 제공된 수보다 적을 수도 있고 심지어 0일 수도 있다.

##### K.3.9.1.11 The `vwprintf_s` function

### Synopsis

```c
#define __STDC_WANT_LIB_EXT1__ 1
#include <stdarg.h>
#include <wchar.h>
int vwprintf_s(const wchar_t * restrict format, va_list arg);
```

### Runtime-constraints

2 `format`은 null pointer여서는 안 된다. `%n` 지정자526)는(flags, field width, precision으로 수정되었는지와 관계없이) `format`이 가리키는 wide string에 나타나서는 안 된다. `vwprintf_s`에 전달되는 인수 중 `%s` 지정자에 대응하는 인수는 null pointer여서는 안 된다.

3 runtime-constraint violation이 있으면 `vwprintf_s` 함수는 더 이상의 출력을 시도하지 않으며, runtime-constraint violation을 발견하기 전에 `vwprintf_s`가 어느 정도까지 출력을 수행했는지는 unspecified이다.

### Description

4 `vwprintf_s` 함수는 위에 열거한 명시적 runtime-constraint를 제외하면 `vwprintf` 함수와 동등하다.

### Returns

5 `vwprintf_s` 함수는 전송된 wide character 수를 반환하고, output error, encoding error, 또는 runtime-constraint violation이 발생하면 음수 값을 반환한다.

##### K.3.9.1.12 The `vwscanf_s` function

### Synopsis

```c
#define __STDC_WANT_LIB_EXT1__ 1
#include <stdarg.h>
#include <wchar.h>
int vwscanf_s(const wchar_t * restrict format, va_list arg);
```

### Runtime-constraints

2 `format`은 null pointer여서는 안 된다. 변환된 입력을 저장하기 위해 간접 참조되는 어떤 인수도 null pointer여서는 안 된다.

3 runtime-constraint violation이 있으면 `vwscanf_s` 함수는 더 이상의 입력을 시도하지 않으며, runtime-constraint violation을 발견하기 전에 `vwscanf_s`가 어느 정도까지 입력을 수행했는지는 unspecified이다.

### Description

4 `vwscanf_s` 함수는 `wscanf_s`와 동등하되, 가변 인수 목록이 `arg`로 대체된다는 점이 다르다. `arg`는 `va_start` 매크로(그리고 뒤이은 `va_arg` 호출들)에 의해 초기화되어 있어야 한다. `vwscanf_s` 함수는 `va_end` 매크로를 호출하지 않는다.527)

### Returns

5 `vwscanf_s` 함수는 입력 실패가 어떤 변환보다 먼저 발생했거나 runtime-constraint violation이 있었으면 매크로 `EOF` 값을 반환한다. 그렇지 않으면 `vwscanf_s` 함수는 대입된 입력 항목 수를 반환한다. 이 값은 조기 matching failure가 발생한 경우 제공된 수보다 적을 수도 있고 심지어 0일 수도 있다.

##### K.3.9.1.13 The `wprintf_s` function

### Synopsis

```c
#define __STDC_WANT_LIB_EXT1__ 1
#include <wchar.h>
int wprintf_s(const wchar_t * restrict format, ...);
```

### Runtime-constraints

2 `format`은 null pointer여서는 안 된다. `%n` 지정자528)는(flags, field width, precision으로 수정되었는지와 관계없이) `format`이 가리키는 wide string에 나타나서는 안 된다. `wprintf_s`에 전달되는 인수 중 `%s` 지정자에 대응하는 인수는 null pointer여서는 안 된다.

3 runtime-constraint violation이 있으면 `wprintf_s` 함수는 더 이상의 출력을 시도하지 않으며, runtime-constraint violation을 발견하기 전에 `wprintf_s`가 어느 정도까지 출력을 수행했는지는 unspecified이다.

### Description

4 `wprintf_s` 함수는 위에 열거한 명시적 runtime-constraint를 제외하면 `wprintf` 함수와 동등하다.

### Returns

5 `wprintf_s` 함수는 전송된 wide character 수를 반환하고, output error, encoding error, 또는 runtime-constraint violation이 발생하면 음수 값을 반환한다.

##### K.3.9.1.14 The `wscanf_s` function

### Synopsis

```c
#define __STDC_WANT_LIB_EXT1__ 1
#include <wchar.h>
int wscanf_s(const wchar_t * restrict format, ...);
```

### Runtime-constraints

2 `format`은 null pointer여서는 안 된다. 변환된 입력을 저장하기 위해 간접 참조되는 어떤 인수도 null pointer여서는 안 된다.

3 runtime-constraint violation이 있으면 `wscanf_s` 함수는 더 이상의 입력을 시도하지 않으며, runtime-constraint violation을 발견하기 전에 `wscanf_s`가 어느 정도까지 입력을 수행했는지는 unspecified이다.

### Description

4 `wscanf_s` 함수는 `wscanf_s`의 인수들 앞에 `stdin` 인수를 끼워 넣은 `fwscanf_s`와 동등하다.

### Returns

5 `wscanf_s` 함수는 입력 실패가 어떤 변환보다 먼저 발생했거나 runtime-constraint violation이 있었으면 매크로 `EOF` 값을 반환한다. 그렇지 않으면 `wscanf_s` 함수는 대입된 입력 항목 수를 반환한다. 이 값은 조기 matching failure가 발생한 경우 제공된 수보다 적을 수도 있고 심지어 0일 수도 있다.

#### K.3.9.2 General wide string utilities

##### K.3.9.2.1 Wide string copying functions

###### K.3.9.2.1.1 The `wcscpy_s` function

### Synopsis

```c
#define __STDC_WANT_LIB_EXT1__ 1
#include <wchar.h>
errno_t wcscpy_s(wchar_t *restrict s1, rsize_t s1max,
                 const wchar_t *restrict s2);
```

### Runtime-constraints

2 `s1`과 `s2`는 모두 null pointer여서는 안 된다. `s1max`는 `RSIZE_MAX/sizeof(wchar_t)`보다 커서는 안 된다. `s1max`는 0과 같아서는 안 된다. `s1max`는 `wcsnlen_s(s2, s1max)`보다 커야 한다. 겹치는 object들 사이에서 복사가 일어나서는 안 된다.

3 runtime-constraint violation이 있으면, `s1`이 null pointer가 아니고 `s1max`가 0보다 크며 `RSIZE_MAX/sizeof(wchar_t)` 이하인 경우 `wcscpy_s`는 `s1[0]`을 null wide character로 설정한다.

### Description

4 `wcscpy_s` 함수는 `s2`가 가리키는 wide string을(terminating null wide character 포함) `s1`이 가리키는 배열로 복사한다.

5 `wcscpy_s`가 반환할 때, `s1`이 가리키는 `s1max`개 wide character 배열에서 `wcscpy_s`가 기록한 terminating null wide character(있는 경우) 뒤의 모든 원소는 unspecified 값을 갖는다.529)

### Returns

6 `wcscpy_s` 함수는 runtime-constraint violation이 없으면 0을 반환한다.530) 그렇지 않으면 0이 아닌 값을 반환한다.

###### K.3.9.2.1.2 The `wcsncpy_s` function

### Synopsis

```c
#define __STDC_WANT_LIB_EXT1__ 1
#include <wchar.h>
errno_t wcsncpy_s(wchar_t * restrict s1, rsize_t s1max,
                  const wchar_t * restrict s2, rsize_t n);
```

### Runtime-constraints

2 `s1`과 `s2`는 모두 null pointer여서는 안 된다. `s1max`와 `n`은 모두 `RSIZE_MAX/sizeof(wchar_t)`보다 커서는 안 된다. `s1max`는 0과 같아서는 안 된다. `n`이 `s1max`보다 작지 않다면, `s1max`는 `wcsnlen_s(s2, s1max)`보다 커야 한다. 겹치는 object들 사이에서 복사가 일어나서는 안 된다.

3 runtime-constraint violation이 있으면, `s1`이 null pointer가 아니고 `s1max`가 0보다 크며 `RSIZE_MAX/sizeof(wchar_t)` 이하인 경우 `wcsncpy_s`는 `s1[0]`을 null wide character로 설정한다.

### Description

4 `wcsncpy_s` 함수는 `s2`가 가리키는 배열에서 연속된 최대 `n`개의 wide character만을(null wide character 뒤의 wide character는 복사하지 않음) `s1`이 가리키는 배열로 복사한다. `s2`에서 null wide character가 복사되지 않았다면 `s1[n]`은 null wide character로 설정된다.

5 `wcsncpy_s`가 반환할 때, `s1`이 가리키는 `s1max`개 wide character 배열에서 `wcsncpy_s`가 기록한 terminating null wide character(있는 경우) 뒤의 모든 원소는 unspecified 값을 갖는다.531)

### Returns

6 `wcsncpy_s` 함수는 runtime-constraint violation이 없으면 0을 반환한다.532) 그렇지 않으면 0이 아닌 값을 반환한다.

7 EXAMPLE 1 `wcsncpy_s` 함수는 결과가 null 종료되지 않거나 대상 배열 끝을 넘어 wide character가 기록되는 위험 없이 wide string을 복사하는 데 사용할 수 있다.

```c
#define __STDC_WANT_LIB_EXT1__ 1
#include <wchar.h>
/* ... */
wchar_t src1[100] = L"hello";
wchar_t src2[7] = {L'g', L'o', L'o', L'd', L'b', L'y', L'e'};
wchar_t dst1[6], dst2[5], dst3[5];
int r1, r2, r3;
r1 = wcsncpy_s(dst1, 6, src1, 100);
r2 = wcsncpy_s(dst2, 5, src2, 7);
r3 = wcsncpy_s(dst3, 5, src2, 4);
```

첫 번째 호출 뒤에는 `r1`이 0이 되고 `dst1`에는 wide character 시퀀스 `hello\0`가 들어간다.  
두 번째 호출 뒤에는 `r2`가 0이 아닌 값이 되고 `dst2`에는 wide character 시퀀스 `\0`가 들어간다.  
세 번째 호출 뒤에는 `r3`가 0이 되고 `dst3`에는 wide character 시퀀스 `good\0`가 들어간다.

###### K.3.9.2.1.3 The `wmemcpy_s` function

### Synopsis

```c
#define __STDC_WANT_LIB_EXT1__ 1
#include <wchar.h>
errno_t wmemcpy_s(wchar_t *restrict s1, rsize_t s1max,
                  const wchar_t *restrict s2, rsize_t n);
```

### Runtime-constraints

2 `s1`과 `s2`는 모두 null pointer여서는 안 된다. `s1max`와 `n`은 모두 `RSIZE_MAX/sizeof(wchar_t)`보다 커서는 안 된다. `n`은 `s1max`보다 커서는 안 된다. 겹치는 object들 사이에서 복사가 일어나서는 안 된다.

3 runtime-constraint violation이 있으면 `wmemcpy_s` 함수는 `s1`이 null pointer가 아니고 `s1max`가 `RSIZE_MAX/sizeof(wchar_t)`보다 크지 않은 경우 `s1`이 가리키는 object의 처음 `s1max`개 wide character에 0을 저장한다.

### Description

4 `wmemcpy_s` 함수는 `s2`가 가리키는 object에서 연속된 `n`개의 wide character를 `s1`이 가리키는 object로 복사한다.

### Returns

5 `wmemcpy_s` 함수는 runtime-constraint violation이 없으면 0을 반환한다. 그렇지 않으면 0이 아닌 값을 반환한다.

###### K.3.9.2.1.4 The `wmemmove_s` function

### Synopsis

```c
#define __STDC_WANT_LIB_EXT1__ 1
#include <wchar.h>
errno_t wmemmove_s(wchar_t *s1, rsize_t s1max, const wchar_t *s2, rsize_t n);
```

### Runtime-constraints

2 `s1`과 `s2`는 모두 null pointer여서는 안 된다. `s1max`와 `n`은 모두 `RSIZE_MAX/sizeof(wchar_t)`보다 커서는 안 된다. `n`은 `s1max`보다 커서는 안 된다.

3 runtime-constraint violation이 있으면 `wmemmove_s` 함수는 `s1`이 null pointer가 아니고 `s1max`가 `RSIZE_MAX/sizeof(wchar_t)`보다 크지 않은 경우 `s1`이 가리키는 object의 처음 `s1max`개 wide character에 0을 저장한다.

### Description

4 `wmemmove_s` 함수는 `s2`가 가리키는 object에서 연속된 `n`개의 wide character를 `s1`이 가리키는 object로 복사한다. 이 복사는 마치 `s2`가 가리키는 object의 `n`개 wide character를 먼저 `s1`이나 `s2`가 가리키는 object와 겹치지 않는 `n`개 wide character의 temporary array로 복사한 다음, temporary array의 `n`개 wide character를 `s1`이 가리키는 object로 복사하는 것처럼 수행된다.

### Returns

5 `wmemmove_s` 함수는 runtime-constraint violation이 없으면 0을 반환한다. 그렇지 않으면 0이 아닌 값을 반환한다.

##### K.3.9.2.2 Wide string concatenation functions

###### K.3.9.2.2.1 The `wcscat_s` function

### Synopsis

```c
#define __STDC_WANT_LIB_EXT1__ 1
#include <wchar.h>
errno_t wcscat_s(wchar_t * restrict s1, rsize_t s1max,
                 const wchar_t * restrict s2);
```

### Runtime-constraints

2 `m`을 `wcscat_s` 진입 시점의 값 `s1max - wcsnlen_s(s1, s1max)`라고 하자.

3 `s1`과 `s2`는 모두 null pointer여서는 안 된다. `s1max`는 `RSIZE_MAX/sizeof(wchar_t)`보다 커서는 안 된다. `s1max`는 0과 같아서는 안 된다. `m`은 0과 같아서는 안 된다.533) `m`은 `wcsnlen_s(s2, m)`보다 커야 한다. 겹치는 object들 사이에서 복사가 일어나서는 안 된다.

4 runtime-constraint violation이 있으면, `s1`이 null pointer가 아니고 `s1max`가 0보다 크며 `RSIZE_MAX/sizeof(wchar_t)` 이하인 경우 `wcscat_s`는 `s1[0]`을 null wide character로 설정한다.

### Description

5 `wcscat_s` 함수는 `s2`가 가리키는 wide string의 복사본을(terminating null wide character 포함) `s1`이 가리키는 wide string 끝에 덧붙인다. `s2`의 첫 wide character는 `s1` 끝의 null wide character를 덮어쓴다.

6 `wcscat_s`가 반환할 때, `s1`이 가리키는 `s1max`개 wide character 배열에서 `wcscat_s`가 기록한 terminating null wide character(있는 경우) 뒤의 모든 원소는 unspecified 값을 갖는다.534)

### Returns

7 `wcscat_s` 함수는 runtime-constraint violation이 없으면 0을 반환한다.535) 그렇지 않으면 0이 아닌 값을 반환한다.

###### K.3.9.2.2.2 The `wcsncat_s` function

### Synopsis

```c
#define __STDC_WANT_LIB_EXT1__ 1
#include <wchar.h>
errno_t wcsncat_s(wchar_t * restrict s1, rsize_t s1max,
                  const wchar_t * restrict s2, rsize_t n);
```

### Runtime-constraints

2 `m`을 `wcsncat_s` 진입 시점의 값 `s1max - wcsnlen_s(s1, s1max)`라고 하자.

3 `s1`과 `s2`는 모두 null pointer여서는 안 된다. `s1max`와 `n`은 모두 `RSIZE_MAX/sizeof(wchar_t)`보다 커서는 안 된다. `s1max`는 0과 같아서는 안 된다. `m`은 0과 같아서는 안 된다.536) `n`이 `m`보다 작지 않다면 `m`은 `wcsnlen_s(s2, m)`보다 커야 한다. 겹치는 object들 사이에서 복사가 일어나서는 안 된다.

4 runtime-constraint violation이 있으면, `s1`이 null pointer가 아니고 `s1max`가 0보다 크며 `RSIZE_MAX/sizeof(wchar_t)` 이하인 경우 `wcsncat_s`는 `s1[0]`을 null wide character로 설정한다.

### Description

5 `wcsncat_s` 함수는 `s2`가 가리키는 배열에서 연속된 최대 `n`개의 wide character만을(null wide character 뒤의 wide character는 복사하지 않음) `s1`이 가리키는 wide string 끝에 덧붙인다. `s2`의 첫 wide character는 `s1` 끝의 null wide character를 덮어쓴다. `s2`에서 null wide character가 복사되지 않았다면 `s1[s1max - m + n]`은 null wide character로 설정된다.

6 `wcsncat_s`가 반환할 때, `s1`이 가리키는 `s1max`개 wide character 배열에서 `wcsncat_s`가 기록한 terminating null wide character(있는 경우) 뒤의 모든 원소는 unspecified 값을 갖는다.537)

### Returns

7 `wcsncat_s` 함수는 runtime-constraint violation이 없으면 0을 반환한다.538) 그렇지 않으면 0이 아닌 값을 반환한다.

8 EXAMPLE 1 `wcsncat_s` 함수는 결과가 null 종료되지 않거나 대상 배열 끝을 넘어 wide character가 기록되는 위험 없이 wide string을 복사하는 데 사용할 수 있다.

```c
#define __STDC_WANT_LIB_EXT1__ 1
#include <wchar.h>
/* ... */
wchar_t s1[100] = L"good";
wchar_t s2[6] = L"hello";
wchar_t s3[6] = L"hello";
wchar_t s4[7] = L"abc";
wchar_t s5[1000] = L"bye";
int r1, r2, r3, r4;
r1 = wcsncat_s(s1, 100, s5, 1000);
r2 = wcsncat_s(s2, 6, L"", 1);
r3 = wcsncat_s(s3, 6, L"X", 2);
r4 = wcsncat_s(s4, 7, L"defghijklmn", 3);
```

첫 번째 호출 뒤에는 `r1`이 0이 되고 `s1`은 wide character 시퀀스 `goodbye\0`가 된다.  
두 번째 호출 뒤에는 `r2`가 0이 되고 `s2`는 wide character 시퀀스 `hello\0`가 된다.  
세 번째 호출 뒤에는 `r3`가 0이 아닌 값이 되고 `s3`는 wide character 시퀀스 `\0`가 된다.  
네 번째 호출 뒤에는 `r4`가 0이 되고 `s4`는 wide character 시퀀스 `abcdef\0`가 된다.

##### K.3.9.2.3 Wide string search functions

###### K.3.9.2.3.1 The `wcstok_s` function

### Synopsis

```c
#define __STDC_WANT_LIB_EXT1__ 1
#include <wchar.h>
wchar_t *wcstok_s(wchar_t * restrict s1, rsize_t * restrict s1max,
                  const wchar_t * restrict s2, wchar_t ** restrict ptr);
```

### Runtime-constraints

2 `s1max`, `s2`, `ptr`는 모두 null pointer여서는 안 된다. `s1`이 null pointer이면 `*ptr`는 null pointer여서는 안 된다. `*s1max` 값은 `RSIZE_MAX/sizeof(wchar_t)`보다 커서는 안 된다. 찾은 token의 끝은 첫 호출에서는 `s1`의 처음 `*s1max`개 wide character 안에서 발생해야 하며, 후속 호출에서는 탐색이 재개되는 위치의 처음 `*s1max`개 wide character 안에서 발생해야 한다.

3 runtime-constraint violation이 있으면 `wcstok_s` 함수는 `s1`이나 `s2` pointer를 간접 참조하지 않으며, `ptr`이 가리키는 object에도 값을 저장하지 않는다.

### Description

4 `wcstok_s` 함수에 대한 일련의 호출은 `s1`이 가리키는 wide string을 token들의 시퀀스로 분해하며, 각 token은 `s2`가 가리키는 wide string의 wide character 중 하나로 구분된다. 네 번째 인수는 호출자가 제공하는 `wchar_t` pointer를 가리키며, `wcstok_s` 함수는 같은 wide string 스캔을 계속하는 데 필요한 정보를 여기에 저장한다.

5 이 시퀀스의 첫 호출은 첫 번째 인수가 null이 아니며, `s1max`는 첫 번째 인수가 가리키는 wide character array의 원소 수를 값으로 가지는 object를 가리킨다. 첫 호출은 `ptr`이 가리키는 object에 초기값을 저장하고, `ptr`과의 관계에서 남아 있는 원소 수를 반영하도록 `s1max`가 가리키는 값을 갱신한다. 시퀀스의 후속 호출은 첫 번째 인수가 null이고, `s1max`와 `ptr`이 가리키는 object들은 시퀀스의 이전 호출이 저장한 값을 가져야 하며, 그 값은 다시 갱신된다. `s2`가 가리키는 separator wide string은 호출마다 달라도 된다.

6 시퀀스의 첫 호출은 `s1`이 가리키는 wide string에서 현재 `s2`가 가리키는 separator wide string에 포함되지 않는 첫 wide character를 찾는다. 그런 wide character를 찾지 못하면 `s1`이 가리키는 wide string에는 token이 없고 `wcstok_s` 함수는 null pointer를 반환한다. 그런 wide character를 찾으면 그것이 첫 번째 token의 시작이다.

7 그 다음 `wcstok_s` 함수는 그 위치부터 시작하여, 현재 separator wide string에 포함되는 `s1`의 첫 wide character를 찾는다. 그런 wide character를 찾지 못하면 현재 token은 `s1`이 가리키는 wide string의 끝까지 이어지고, 같은 wide string에 대한 이후 token 탐색은 null pointer를 반환한다. 그런 wide character를 찾으면 그 문자는 null wide character로 덮어써져 현재 token을 끝낸다.

8 모든 경우에 `wcstok_s` 함수는 `ptr`이 가리키는 pointer에 충분한 정보를 저장하여, 후속 호출에서 `s1`에 null pointer와 수정되지 않은 `ptr` 값을 전달하면 null wide character로 덮어쓴 원소(있는 경우)의 바로 다음부터 탐색을 시작하게 해야 한다.

### Returns

9 `wcstok_s` 함수는 token의 첫 wide character에 대한 pointer를 반환하며, token이 없거나 runtime-constraint violation이 있으면 null pointer를 반환한다.

516) 정상 범위는 7.29.1에서 정의한다.  
517) wide 문자 `%n`이 연속으로 나타나더라도 그것이 `%n` 지정자로 해석되지 않는 경우에는 runtime-constraint violation이 아니다. 예를 들어 format 문자열 전체가 `L"%%n"`인 경우가 그렇다.  
518) format을 번역 시점에 알 수 있다면, 구현은 `c`, `s`, `[` 변환 지정자의 결과를 저장하는 데 사용되는 인수 뒤에 `rsize_t`와 호환되는 형의 인수가 오지 않는 경우 diagnostic을 낼 수 있다. format을 번역 시점에 알 수 없더라도 제한된 검사 정도는 가능하다. 예를 들어 구현은 `format` 뒤의 각 인수 중 형이 `char`, `signed char`, `unsigned char`, `void`에 대한 pointer인 인수에 대해, 그 뒤에 `rsize_t`와 호환되는 형의 인수가 오지 않으면 diagnostic을 낼 수 있다. 그 pointer가 `hh` 길이 수정자를 사용하는 변환 지정자에 사용되는 것이 아니라면 길이 인수가 그 pointer 인수 뒤에 올 것으로 기대된다는 경고를 낼 수 있다. 또 다른 유용한 diagnostic은 `format` 뒤에 오는 non-pointer 인수 중 `rsize_t`와 호환되는 형이 아닌 것을 표시하는 것이다.  
519) wide 문자 `%n`이 연속으로 나타나더라도 그것이 `%n` 지정자로 해석되지 않는 경우에는 runtime-constraint violation이 아니다. 예를 들어 format 문자열 전체가 `L"%%n"`인 경우가 그렇다.  
520) wide 문자 `%n`이 연속으로 나타나더라도 그것이 `%n` 지정자로 해석되지 않는 경우에는 runtime-constraint violation이 아니다. 예를 들어 format 문자열 전체가 `L"%%n"`인 경우가 그렇다.  
521) wide 문자 `%n`이 연속으로 나타나더라도 그것이 `%n` 지정자로 해석되지 않는 경우에는 runtime-constraint violation이 아니다. 예를 들어 format 문자열 전체가 `L"%%n"`인 경우가 그렇다.  
522) 함수 `vfwscanf_s`, `vwscanf_s`, `vswscanf_s`는 `va_arg` 매크로를 호출하므로, 반환 후의 `arg` 표현은 indeterminate이다.  
523) wide 문자 `%n`이 연속으로 나타나더라도 그것이 `%n` 지정자로 해석되지 않는 경우에는 runtime-constraint violation이 아니다. 예를 들어 format 문자열 전체가 `L"%%n"`인 경우가 그렇다.  
524) wide 문자 `%n`이 연속으로 나타나더라도 그것이 `%n` 지정자로 해석되지 않는 경우에는 runtime-constraint violation이 아니다. 예를 들어 format 문자열 전체가 `L"%%n"`인 경우가 그렇다.  
525) 함수 `vfwscanf_s`, `vwscanf_s`, `vswscanf_s`는 `va_arg` 매크로를 호출하므로, 반환 후의 `arg` 표현은 indeterminate이다.  
526) wide 문자 `%n`이 연속으로 나타나더라도 그것이 `%n` 지정자로 해석되지 않는 경우에는 runtime-constraint violation이 아니다. 예를 들어 format 문자열 전체가 `L"%%n"`인 경우가 그렇다.  
527) 함수 `vfwscanf_s`, `vwscanf_s`, `vswscanf_s`는 `va_arg` 매크로를 호출하므로, 반환 후의 `arg` 표현은 indeterminate이다.  
528) wide 문자 `%n`이 연속으로 나타나더라도 그것이 `%n` 지정자로 해석되지 않는 경우에는 runtime-constraint violation이 아니다. 예를 들어 format 문자열 전체가 `L"%%n"`인 경우가 그렇다.  
529) 이로써 구현은 `s2`에서 `s1`로 wide character를 복사하면서 동시에 그 문자들 가운데 null이 있는지도 검사할 수 있다. 이런 접근에서는 첫 번째 원소가 null wide character로 설정되었음을 발견하기 전에 `s1`의 모든 원소에 wide character를 기록할 수도 있다.  
530) 반환값 0은 `s2`가 가리키는 문자열에서 요청된 모든 wide character가 `s1`이 가리키는 배열 안에 맞았고, `s1`의 결과가 null 종료되었음을 뜻한다.  
531) 이로써 구현은 `s2`에서 `s1`로 wide character를 복사하면서 동시에 그 문자들 가운데 null이 있는지도 검사할 수 있다. 이런 접근에서는 첫 번째 원소가 null wide character로 설정되었음을 발견하기 전에 `s1`의 모든 원소에 wide character를 기록할 수도 있다.  
532) 반환값 0은 `s2`가 가리키는 문자열에서 요청된 모든 wide character가 `s1`이 가리키는 배열 안에 맞았고, `s1`의 결과가 null 종료되었음을 뜻한다.  
533) 0이라는 것은 `wcscat_s` 진입 시 `s1`이 null 종료되지 않았음을 뜻한다.  
534) 이로써 구현은 `s2`에서 `s1`로 wide character를 덧붙이면서 동시에 그 문자들 가운데 null이 있는지도 검사할 수 있다. 이런 접근에서는 첫 번째 원소가 null wide character로 설정되었음을 발견하기 전에 `s1`의 모든 원소에 wide character를 기록할 수도 있다.  
535) 반환값 0은 `s2`가 가리키는 wide string에서 요청된 모든 wide character가 `s1`이 가리키는 wide string에 덧붙여졌고, `s1`의 결과가 null 종료되었음을 뜻한다.  
536) 0이라는 것은 `wcsncat_s` 진입 시 `s1`이 null 종료되지 않았음을 뜻한다.  
537) 이로써 구현은 `s2`에서 `s1`로 wide character를 덧붙이면서 동시에 그 문자들 가운데 null이 있는지도 검사할 수 있다. 이런 접근에서는 첫 번째 원소가 null wide character로 설정되었음을 발견하기 전에 `s1`의 모든 원소에 wide character를 기록할 수도 있다.  
538) 반환값 0은 `s2`가 가리키는 wide string에서 요청된 모든 wide character가 `s1`이 가리키는 wide string에 덧붙여졌고, `s1`의 결과가 null 종료되었음을 뜻한다.
