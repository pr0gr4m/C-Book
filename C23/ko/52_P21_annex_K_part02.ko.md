# ISO/IEC 9899:2023 (N3054) 번역

원본: `C23/splits/out_offset19/52_P21_annex_K_part02.pdf`  
범위: Annex K.3.6 ~ K.3.8 직전

## Annex K

(normative)

## Bounds-checking interfaces

### K.3.6 General utilities `<stdlib.h>`

1 헤더 `<stdlib.h>`는 세 개의 형을 정의한다.

2 그 형은 다음과 같다.

```c
errno_t
```

이는 형 `int`이고,

```c
rsize_t
```

이는 형 `size_t`이며,

```c
constraint_handler_t
```

이는 다음과 같이 정의된다.

```c
typedef void (*constraint_handler_t)(
const char * restrict msg,
void * restrict ptr,
errno_t error );
```

#### K.3.6.1 Runtime-constraint handling

##### K.3.6.1.1 The `set_constraint_handler_s` function

### Synopsis

```c
#define __STDC_WANT_LIB_EXT1__ 1
#include <stdlib.h>
constraint_handler_t set_constraint_handler_s(constraint_handler_t handler);
```

### Description

2 `set_constraint_handler_s` 함수는 runtime-constraint handler를 `handler`로 설정한다. runtime-constraint handler는 library function이 runtime-constraint violation을 검출했을 때 호출되는 함수다. runtime-constraint violation이 발생하면 `set_constraint_handler_s`로 등록된 것들 중 가장 최근의 handler만 호출된다.

3 handler가 호출될 때는 다음 인수들이 다음 순서로 전달된다.

1. runtime-constraint violation을 설명하는 문자열에 대한 pointer
2. null pointer 또는 implementation-defined object에 대한 pointer
3. handler를 호출하는 함수의 반환 형이 `errno_t`로 선언되어 있으면 그 함수의 반환값, 그렇지 않으면 형 `errno_t`의 양수 값

4 구현은 기본 constraint handler를 가지며, `set_constraint_handler_s` 함수를 한 번도 호출하지 않았을 때 사용된다. 기본 handler의 동작은 implementation-defined이며, 프로그램을 종료하거나 abort시킬 수도 있다.

5 `set_constraint_handler_s`에 대한 `handler` 인수가 null pointer이면, 구현의 기본 handler가 현재 constraint handler가 된다.

### Returns

6 `set_constraint_handler_s` 함수는 이전에 등록되어 있던 handler에 대한 pointer를 반환한다.490)

##### K.3.6.1.2 The `abort_handler_s` function

### Synopsis

```c
#define __STDC_WANT_LIB_EXT1__ 1
#include <stdlib.h>
void abort_handler_s(const char * restrict msg, void * restrict ptr,
                     errno_t error);
```

### Description

2 `abort_handler_s` 함수에 대한 pointer는 `set_constraint_handler_s` 함수에 적합한 인수여야 한다.

3 `abort_handler_s` 함수는 implementation-defined 형식으로 standard error stream에 메시지를 기록한다. 그 메시지에는 `msg`가 가리키는 문자열이 포함되어야 한다. 그 다음 `abort_handler_s` 함수는 `abort` 함수를 호출한다.491)

### Returns

4 `abort_handler_s` 함수는 호출자에게 반환하지 않는다.

##### K.3.6.1.3 The `ignore_handler_s` function

### Synopsis

```c
#define __STDC_WANT_LIB_EXT1__ 1
#include <stdlib.h>
void ignore_handler_s(const char * restrict msg, void * restrict ptr,
                      errno_t error);
```

### Description

2 `ignore_handler_s` 함수에 대한 pointer는 `set_constraint_handler_s` 함수에 적합한 인수여야 한다.

3 `ignore_handler_s` 함수는 단순히 호출자에게 반환한다.492)

### Returns

4 `ignore_handler_s` 함수는 값을 반환하지 않는다.

#### K.3.6.2 Communication with the environment

##### K.3.6.2.1 The `getenv_s` function

### Synopsis

```c
#define __STDC_WANT_LIB_EXT1__ 1
#include <stdlib.h>
errno_t getenv_s(size_t * restrict len, char * restrict value, rsize_t maxsize,
                 const char * restrict name);
```

### Runtime-constraints

2 `name`은 null pointer여서는 안 된다. `maxsize`는 `RSIZE_MAX`보다 커서는 안 된다. `maxsize`가 0이 아니면 `value`는 null pointer여서는 안 된다.

3 runtime-constraint violation이 있으면 `len`이 null이 아닌 경우 `len`이 가리키는 정수는 0으로 설정되며, environment list는 탐색되지 않는다.

### Description

4 `getenv_s` 함수는 host environment가 제공하는 environment list에서 `name`이 가리키는 문자열과 일치하는 문자열을 찾는다.

5 그 이름을 찾으면 `getenv_s`는 다음 동작을 수행한다. `len`이 null pointer가 아니면, 일치한 list member와 연관된 문자열의 길이를 `len`이 가리키는 정수에 저장한다. 그 연관 문자열의 길이가 `maxsize`보다 작으면, 그 문자열을 `value`가 가리키는 배열로 복사한다.

6 그 이름을 찾지 못하면 `getenv_s`는 다음 동작을 수행한다. `len`이 null pointer가 아니면 0을 `len`이 가리키는 정수에 저장한다. `maxsize`가 0보다 크면 `value[0]`을 null 문자로 설정한다.

7 environment name의 집합과 environment list를 변경하는 방법은 implementation-defined이다. `getenv_s` 함수는 environment list를 수정하는 다른 실행 thread와의 data race를 피할 필요가 없다.493)

### Returns

8 `getenv_s` 함수는 지정한 이름을 찾았고 연관된 문자열을 `value`에 성공적으로 저장했으면 0을 반환한다. 그렇지 않으면 0이 아닌 값을 반환한다.

#### K.3.6.3 Searching and sorting utilities

1 이 유틸리티들은 unspecified type의 배열을 탐색하거나 정렬하기 위해 comparison function을 사용한다. 어떤 함수에서 `size_t nmemb`로 선언된 인수가 배열 길이를 지정할 때, 그 함수 호출 시 `nmemb` 값이 0이면 comparison function은 호출되지 않고, 탐색은 일치하는 원소를 찾지 못하며, 정렬은 재배치를 수행하지 않고, 배열에 대한 pointer는 null이어도 된다.

2 구현은 comparison function의 두 번째 인수(`bsearch_s`에서 호출될 때), 또는 두 인수 모두(`qsort_s`에서 호출될 때)가 배열 원소에 대한 pointer임을 보장해야 한다.494) `bsearch_s`에서 호출될 때 첫 번째 인수는 `key`와 같아야 한다.

3 comparison function은 배열이나 search key의 내용을 바꾸어서는 안 된다. 구현은 comparison function 호출들 사이에 배열 원소를 재배치할 수는 있지만, 개별 원소의 내용을 그 밖의 방식으로 변경해서는 안 된다.

4 동일한 object들(현재 배열 안의 위치와 무관하게 `size` 바이트로 이루어진 것들)이 comparison function에 두 번 이상 전달되면, 그 결과는 서로 일관되어야 한다. 즉 `qsort_s`에 대해서는 배열 위의 total ordering을 정의해야 하고, `bsearch_s`에 대해서는 동일한 object가 항상 key와 같은 방식으로 비교되어야 한다.

5 각 comparison function 호출의 직전과 직후, 그리고 그 호출에 인수로 전달된 object의 이동과 comparison function 호출 사이에도 sequence point가 발생한다.

##### K.3.6.3.1 The `bsearch_s` generic function

### Synopsis

```c
#define __STDC_WANT_LIB_EXT1__ 1
#include <stdlib.h>
QVoid *bsearch_s(const void *key, QVoid *base, rsize_t nmemb, rsize_t size,
                 int (*compar)(const void *k, const void *y, void *context),
                 void *context);
```

### Runtime-constraints

2 `nmemb`와 `size`는 모두 `RSIZE_MAX`보다 커서는 안 된다. `nmemb`가 0이 아니면 `key`, `base`, `compar` 중 어느 것도 null pointer여서는 안 된다.

3 runtime-constraint violation이 있으면 `bsearch_s` generic function은 배열을 탐색하지 않는다.

### Description

4 `bsearch_s` generic function은 `base`가 가리키는 첫 원소로 시작하는 `nmemb`개 object의 배열에서, `key`가 가리키는 object와 일치하는 원소를 탐색한다. 배열 각 원소의 크기는 `size`로 지정된다.

5 `compar`가 가리키는 comparison function은 세 개의 인수로 호출된다. 처음 두 개는 순서대로 key object와 배열 원소를 가리킨다. 그 함수는 key object가 배열 원소보다 각각 작거나, 일치하거나, 크다고 판단되면 0보다 작은 정수, 0, 0보다 큰 정수를 반환해야 한다. 배열은 그 순서대로, key object보다 작은 모든 원소, 같은 모든 원소, 큰 모든 원소로 구성되어야 한다.495) comparison function의 세 번째 인수는 `bsearch_s`에 전달된 `context` 인수다. `bsearch_s`가 `context`를 사용하는 유일한 목적은 이를 comparison function에 전달하는 것이다.496)

### Returns

6 `bsearch_s` generic function은 배열 안의 일치하는 원소에 대한 pointer를 반환하며, 일치하는 원소를 찾지 못했거나 runtime-constraint violation이 있으면 null pointer를 반환한다. 두 원소가 서로 같게 비교된다면 어느 원소가 매치되는지는 unspecified이다.

7 `bsearch_s` generic function은 `base` 인수가 가리키는 형의 qualification에 대해 generic이다. 이 인수가 `const` 한정 object type에 대한 pointer이면, 반환되는 pointer는 `const` 한정 `void`에 대한 pointer가 된다. 그렇지 않으면 이 인수는 비한정 object type에 대한 pointer 또는 null pointer constant여야 하고497), 반환되는 pointer는 비한정 `void`에 대한 pointer가 된다.

8 `bsearch_s`의 external declaration은 다음 concrete type을 가진다.

```c
void * (const void *, const void *, rsize_t, rsize_t, int (*) ( const void *, const void *), void *)
```

이것은 모든 올바른 사용을 지원한다. generic function의 매크로 정의를 억제하여 실제 함수에 접근하면, 이 concrete type을 가진 external declaration이 보인다.498)

##### K.3.6.3.2 The `qsort_s` function

### Synopsis

```c
#define __STDC_WANT_LIB_EXT1__ 1
#include <stdlib.h>
errno_t qsort_s(void *base, rsize_t nmemb, rsize_t size,
                int (*compar)(const void *x, const void *y, void *context),
                void *context);
```

### Runtime-constraints

2 `nmemb`와 `size`는 모두 `RSIZE_MAX`보다 커서는 안 된다. `nmemb`가 0이 아니면 `base`와 `compar`는 모두 null pointer여서는 안 된다.

3 runtime-constraint violation이 있으면 `qsort_s` 함수는 배열을 정렬하지 않는다.

### Description

4 `qsort_s` 함수는 `base`가 가리키는 첫 원소로 시작하는 `nmemb`개 object의 배열을 정렬한다. 각 object의 크기는 `size`로 지정된다.

5 배열의 내용은 `compar`가 가리키는 comparison function에 따라 오름차순으로 정렬된다. 이 함수는 세 개의 인수로 호출된다. 처음 두 개는 비교되는 object들을 가리킨다. 첫 번째 인수가 두 번째 인수보다 각각 작거나, 같거나, 크다고 판단되면 그 함수는 0보다 작은 정수, 0, 0보다 큰 정수를 반환해야 한다. comparison function의 세 번째 인수는 `qsort_s`에 전달된 `context` 인수다. `qsort_s`가 `context`를 사용하는 유일한 목적은 이를 comparison function에 전달하는 것이다.499)

6 두 원소가 같게 비교되면, 결과 정렬 배열 안에서 그 상대적 순서는 unspecified이다.

### Returns

7 `qsort_s` 함수는 runtime-constraint violation이 없으면 0을 반환한다. 그렇지 않으면 0이 아닌 값을 반환한다.

#### K.3.6.4 Multibyte/wide character conversion functions

1 multibyte character function의 동작은 current locale의 `LC_CTYPE` 범주 영향을 받는다. state-dependent encoding에 대해서는, 각 함수는 character pointer 인수 `s`가 null pointer인 호출에 의해 initial conversion state로 놓인다. 이후 `s`가 null pointer가 아닌 호출은 필요에 따라 함수의 internal conversion state를 변경한다. `s`가 null pointer인 호출은, encoding이 state dependency를 가지면 `status` 인수가 가리키는 `int`에 0이 아닌 값을, 그렇지 않으면 0을 설정하게 한다.500) `LC_CTYPE` 범주를 변경하면 이 함수들의 conversion state를 기술하는 internal object는 indeterminate representation을 갖게 된다.

##### K.3.6.4.1 The `wctomb_s` function

### Synopsis

```c
#define __STDC_WANT_LIB_EXT1__ 1
#include <stdlib.h>
errno_t wctomb_s(int *restrict status, char *restrict s, rsize_t smax,
                 wchar_t wc);
```

### Runtime-constraints

2 `n`을 `wc`로 주어진 wide character에 대응하는 multibyte character를 표현하는 데 필요한 바이트 수(shift sequence 포함)라고 하자.

3 `s`가 null pointer가 아니면 `smax`는 `n`보다 작아서는 안 되고 `RSIZE_MAX`보다 커서도 안 된다. `s`가 null pointer이면 `smax`는 0과 같아야 한다.

4 runtime-constraint violation이 있으면 `wctomb_s`는 `status`가 가리키는 `int`를 수정하지 않으며, `s`가 null pointer가 아니더라도 `s`가 가리키는 배열에서 접근하는 원소 수는 `smax`개를 넘지 않는다.

### Description

5 `wctomb_s` 함수는 `n`을 결정하고, `wc`의 multibyte character 표현을 `s`가 null pointer가 아닌 경우 `s`가 가리키는 배열에 저장한다. 저장되는 문자 수는 결코 `MB_CUR_MAX`나 `smax`를 넘지 않는다. `wc`가 null wide character이면, initial shift state로 복귀하는 데 필요한 shift sequence가 앞에 붙은 null byte가 저장되고, 함수는 initial conversion state에 놓인다.

6 구현은 어떤 library function도 `wctomb_s` 함수를 호출하지 않는 것처럼 동작해야 한다.

7 `s`가 null pointer이면 `wctomb_s` 함수는 multibyte character encoding이 state-dependent encoding을 가지는지 여부에 따라 각각 0이 아닌 값 또는 0을 `status`가 가리키는 `int`에 저장한다.

8 `s`가 null pointer가 아니면 `wctomb_s` 함수는 `wc`가 각각 유효한 multibyte character에 대응하는지 여부에 따라 `status`가 가리키는 `int`에 `n` 또는 `-1`을 저장한다.

9 어떤 경우에도 `status`가 가리키는 `int`는 매크로 `MB_CUR_MAX`보다 큰 값으로 설정되지 않는다.

### Returns

10 `wctomb_s` 함수는 성공하면 0을 반환하고, runtime-constraint violation이 있었거나 `wc`가 유효한 multibyte character에 대응하지 않으면 0이 아닌 값을 반환한다.

#### K.3.6.5 Multibyte/wide string conversion functions

1 multibyte string function의 동작은 current locale의 `LC_CTYPE` 범주 영향을 받는다.

##### K.3.6.5.1 The `mbstowcs_s` function

### Synopsis

```c
#include <stdlib.h>
errno_t mbstowcs_s(size_t *restrict retval, wchar_t *restrict dst,
                   rsize_t dstmax, const char * restrict src, rsize_t len);
```

### Runtime-constraints

2 `retval`과 `src`는 모두 null pointer여서는 안 된다. `dst`가 null pointer가 아니면 `len`과 `dstmax`는 모두 `RSIZE_MAX/sizeof(wchar_t)`보다 커서는 안 된다. `dst`가 null pointer이면 `dstmax`는 0과 같아야 한다. `dst`가 null pointer가 아니면 `dstmax`는 0과 같아서는 안 된다. `dst`가 null pointer가 아니고 `len`이 `dstmax`보다 작지 않다면, `src`가 가리키는 배열의 처음 `dstmax`개 multibyte character 안에서 null 문자가 발생해야 한다.

3 runtime-constraint violation이 있으면 `mbstowcs_s`는 다음과 같이 동작한다. `retval`이 null pointer가 아니면 `mbstowcs_s`는 `*retval`을 `(size_t)(-1)`로 설정한다. `dst`가 null pointer가 아니고 `dstmax`가 0보다 크며 `RSIZE_MAX/sizeof(wchar_t)` 이하이면 `mbstowcs_s`는 `dst[0]`을 null wide character로 설정한다.

### Description

4 `mbstowcs_s` 함수는 `src`가 가리키는 배열에서 initial shift state로 시작하는 multibyte character 시퀀스를 대응하는 wide character 시퀀스로 변환한다. `dst`가 null pointer가 아니면 변환된 문자들은 `dst`가 가리키는 배열에 저장된다. 변환은 terminating null character까지, 그리고 그것을 포함하여 계속되며, 그 null 문자도 저장된다. 변환은 두 경우에 더 일찍 멈춘다. 바이트 시퀀스가 유효한 multibyte character를 이루지 못하는 경우, 또는(`dst`가 null pointer가 아닐 때) `dst`가 가리키는 배열에 `len`개의 wide character가 저장된 경우다.501) `dst`가 null pointer가 아니고 `dst`가 가리키는 배열에 null wide character가 저장되지 않았다면 `dst[len]`은 null wide character로 설정된다. 각 변환은 마치 `mbrtowc` 함수를 호출한 것처럼 수행된다.

5 `dst`가 null pointer인지 여부와 무관하게, 입력 변환이 유효한 multibyte character를 이루지 못하는 바이트 시퀀스를 만나면 encoding error가 발생한다. 이 경우 `mbstowcs_s` 함수는 `*retval`에 `(size_t)(-1)` 값을 저장한다. 그렇지 않으면 `mbstowcs_s` 함수는 성공적으로 변환된 multibyte character 수를, terminating null character는 제외하고, `*retval`에 저장한다.

6 `mbstowcs_s`가 반환할 때 `dst`가 가리키는 `dstmax`개 wide character 배열에서, `mbstowcs_s`가 기록한 terminating null wide character(있는 경우) 뒤의 모든 원소는 unspecified 값을 갖는다.502)

7 겹치는 object들 사이에서 복사가 일어나면 그 object들은 unspecified 값을 갖는다.

### Returns

8 `mbstowcs_s` 함수는 runtime-constraint violation도 encoding error도 발생하지 않았으면 0을 반환한다. 그렇지 않으면 0이 아닌 값을 반환한다.

##### K.3.6.5.2 The `wcstombs_s` function

### Synopsis

```c
#include <stdlib.h>
errno_t wcstombs_s(size_t * restrict retval, char * restrict dst, rsize_t dstmax,
                   const wchar_t * restrict src, rsize_t len);
```

### Runtime-constraints

2 `retval`과 `src`는 모두 null pointer여서는 안 된다. `dst`가 null pointer가 아니면 `len`은 `RSIZE_MAX/sizeof(wchar_t)`보다 커서는 안 되고 `dstmax`는 0이 아니어야 하며 `RSIZE_MAX`보다 커서도 안 된다. `dst`가 null pointer이면 `dstmax`는 0과 같아야 한다. `dst`가 null pointer가 아니고 `len`이 `dstmax`보다 작지 않다면, 변환은(아래 설명대로) terminating null wide character에 도달했거나 encoding error가 발생했기 때문에 중단되었어야 한다.

3 runtime-constraint violation이 있으면 `wcstombs_s`는 다음과 같이 동작한다. `retval`이 null pointer가 아니면 `wcstombs_s`는 `*retval`을 `(size_t)(-1)`로 설정한다. `dst`가 null pointer가 아니고 `dstmax`가 0보다 크며 `RSIZE_MAX` 이하이면 `wcstombs_s`는 `dst[0]`을 null 문자로 설정한다.

### Description

4 `wcstombs_s` 함수는 `src`가 가리키는 배열의 wide character 시퀀스를 initial shift state로 시작하는 대응 multibyte character 시퀀스로 변환한다. `dst`가 null pointer가 아니면 변환된 문자들은 `dst`가 가리키는 배열에 저장된다. 변환은 terminating null wide character까지, 그리고 그것을 포함하여 계속되며, 그에 대응하는 것도 저장된다. 변환은 두 경우에 더 일찍 멈춘다.

- 유효한 multibyte character에 대응하지 않는 wide character에 도달한 경우
- `dst`가 null pointer가 아닐 때, 다음 multibyte character를 저장하면 `dst`가 가리키는 배열에 저장할 총 바이트 수 제한 `n`을 넘게 되는 경우. 변환 중인 wide character가 null wide character이면 `n`은 `len`과 `dstmax` 중 더 작은 값이다. 그렇지 않으면 `n`은 `len`과 `dstmax-1` 중 더 작은 값이다.

변환이 null wide character를 변환하지 못한 채 멈추고 `dst`가 null pointer가 아니면, 이미 저장된 multibyte character들 바로 뒤에 이어 `dst`가 가리키는 배열에 null 문자가 저장된다. 각 변환은 마치 `wcrtomb` 함수를 호출한 것처럼 수행된다.503)

5 `dst`가 null pointer인지 여부와 무관하게, 입력 변환이 유효한 multibyte character에 대응하지 않는 wide character를 만나면 encoding error가 발생한다. 이 경우 `wcstombs_s` 함수는 `*retval`에 `(size_t)(-1)` 값을 저장한다. 그렇지 않으면 `wcstombs_s` 함수는 결과 multibyte character 시퀀스의 바이트 수를, terminating null character는 제외하고, `*retval`에 저장한다.

6 `wcstombs_s`가 반환할 때 `dst`가 가리키는 `dstmax`개 원소 배열에서, `wcstombs_s`가 기록한 terminating null character(있는 경우) 뒤의 모든 원소는 unspecified 값을 갖는다.504)

7 겹치는 object들 사이에서 복사가 일어나면 그 object들은 unspecified 값을 갖는다.

### Returns

8 `wcstombs_s` 함수는 runtime-constraint violation도 encoding error도 발생하지 않았으면 0을 반환한다. 그렇지 않으면 0이 아닌 값을 반환한다.

### K.3.7 String handling `<string.h>`

1 헤더 `<string.h>`는 두 개의 형을 정의한다.

2 그 형은 다음과 같다.

```c
errno_t
```

이는 형 `int`이고,

```c
rsize_t
```

이는 형 `size_t`이다.

#### K.3.7.1 Copying functions

##### K.3.7.1.1 The `memcpy_s` function

### Synopsis

```c
#define __STDC_WANT_LIB_EXT1__ 1
#include <string.h>
errno_t memcpy_s(void * restrict s1, rsize_t s1max, const void * restrict s2,
                 rsize_t n);
```

### Runtime-constraints

2 `s1`과 `s2`는 모두 null pointer여서는 안 된다. `s1max`와 `n`은 모두 `RSIZE_MAX`보다 커서는 안 된다. `n`은 `s1max`보다 커서는 안 된다. 겹치는 object들 사이에서 복사가 일어나서는 안 된다.

3 runtime-constraint violation이 있으면 `memcpy_s` 함수는 `s1`이 null pointer가 아니고 `s1max`가 `RSIZE_MAX`보다 크지 않은 경우 `s1`이 가리키는 object의 처음 `s1max`개 문자에 0을 저장한다.

### Description

4 `memcpy_s` 함수는 `s2`가 가리키는 object에서 `n`개의 문자를 `s1`이 가리키는 object로 복사한다.

### Returns

5 `memcpy_s` 함수는 runtime-constraint violation이 없으면 0을 반환한다. 그렇지 않으면 0이 아닌 값을 반환한다.

##### K.3.7.1.2 The `memmove_s` function

### Synopsis

```c
#define __STDC_WANT_LIB_EXT1__ 1
#include <string.h>
errno_t memmove_s(void *s1, rsize_t s1max, const void *s2, rsize_t n);
```

### Runtime-constraints

2 `s1`과 `s2`는 모두 null pointer여서는 안 된다. `s1max`와 `n`은 모두 `RSIZE_MAX`보다 커서는 안 된다. `n`은 `s1max`보다 커서는 안 된다.

3 runtime-constraint violation이 있으면 `memmove_s` 함수는 `s1`이 null pointer가 아니고 `s1max`가 `RSIZE_MAX`보다 크지 않은 경우 `s1`이 가리키는 object의 처음 `s1max`개 문자에 0을 저장한다.

### Description

4 `memmove_s` 함수는 `s2`가 가리키는 object에서 `n`개의 문자를 `s1`이 가리키는 object로 복사한다. 이 복사는 마치 `s2`가 가리키는 object의 `n`개 문자를 먼저 `s1`이나 `s2`가 가리키는 object와 겹치지 않는 `n`개 문자짜리 temporary array로 복사한 다음, temporary array의 `n`개 문자를 `s1`이 가리키는 object로 복사하는 것처럼 수행된다.

### Returns

5 `memmove_s` 함수는 runtime-constraint violation이 없으면 0을 반환한다. 그렇지 않으면 0이 아닌 값을 반환한다.

##### K.3.7.1.3 The `strcpy_s` function

### Synopsis

```c
#define __STDC_WANT_LIB_EXT1__ 1
#include <string.h>
errno_t strcpy_s(char * restrict s1, rsize_t s1max, const char * restrict s2);
```

### Runtime-constraints

2 `s1`과 `s2`는 모두 null pointer여서는 안 된다. `s1max`는 `RSIZE_MAX`보다 커서는 안 된다. `s1max`는 0과 같아서는 안 된다. `s1max`는 `strnlen_s(s2, s1max)`보다 커야 한다. 겹치는 object들 사이에서 복사가 일어나서는 안 된다.

3 runtime-constraint violation이 있으면, `s1`이 null pointer가 아니고 `s1max`가 0보다 크며 `RSIZE_MAX` 이하인 경우 `strcpy_s`는 `s1[0]`을 null 문자로 설정한다.

### Description

4 `strcpy_s` 함수는 `s2`가 가리키는 문자열을(terminating null character 포함) `s1`이 가리키는 배열로 복사한다.

5 `strcpy_s`가 반환할 때, `s1`이 가리키는 `s1max`개 문자 배열에서 `strcpy_s`가 기록한 terminating null character(있는 경우) 뒤의 모든 원소는 unspecified 값을 갖는다.505)

### Returns

6 `strcpy_s` 함수는 runtime-constraint violation이 없으면 0을 반환한다.506) 그렇지 않으면 0이 아닌 값을 반환한다.

##### K.3.7.1.4 The `strncpy_s` function

### Synopsis

```c
#define __STDC_WANT_LIB_EXT1__ 1
#include <string.h>
errno_t strncpy_s(char * restrict s1, rsize_t s1max, const char * restrict s2,
                  rsize_t n);
```

### Runtime-constraints

2 `s1`과 `s2`는 모두 null pointer여서는 안 된다. `s1max`와 `n`은 모두 `RSIZE_MAX`보다 커서는 안 된다. `s1max`는 0과 같아서는 안 된다. `n`이 `s1max`보다 작지 않다면, `s1max`는 `strnlen_s(s2, s1max)`보다 커야 한다. 겹치는 object들 사이에서 복사가 일어나서는 안 된다.

3 runtime-constraint violation이 있으면, `s1`이 null pointer가 아니고 `s1max`가 0보다 크며 `RSIZE_MAX` 이하인 경우 `strncpy_s`는 `s1[0]`을 null 문자로 설정한다.

### Description

4 `strncpy_s` 함수는 `s2`가 가리키는 배열에서 연속된 최대 `n`개의 문자만을(`null` 문자 뒤의 문자는 복사하지 않음) `s1`이 가리키는 배열로 복사한다. `s2`에서 null 문자가 복사되지 않았다면 `s1[n]`은 null 문자로 설정된다.

5 `strncpy_s`가 0이 아닌 값을 반환할 때, `s1`이 가리키는 `s1max`개 문자 배열에서 `strncpy_s`가 기록한 terminating null character(있는 경우) 뒤의 모든 원소는 unspecified 값을 갖는다.507)

### Returns

6 `strncpy_s` 함수는 runtime-constraint violation이 없으면 0을 반환한다.508) 그렇지 않으면 0이 아닌 값을 반환한다.

7 EXAMPLE 1 `strncpy_s` 함수는 결과가 null 종료되지 않거나 대상 배열 끝을 넘어 문자가 기록되는 위험 없이 문자열을 복사하는 데 사용할 수 있다.

```c
#define __STDC_WANT_LIB_EXT1__ 1
#include <string.h>
/* ... */
char src1[100] = "hello";
char src2[7] = {'g', 'o', 'o', 'd', 'b', 'y', 'e'};
char dst1[6], dst2[5], dst3[5];
int r1, r2, r3;
r1 = strncpy_s(dst1, 6, src1, 100);
r2 = strncpy_s(dst2, 5, src2, 7);
r3 = strncpy_s(dst3, 5, src2, 4);
```

첫 번째 호출 뒤에는 `r1`이 0이 되고 `dst1`에는 시퀀스 `hello\0`가 들어간다.  
두 번째 호출 뒤에는 `r2`가 0이 아닌 값이 되고 `dst2`에는 시퀀스 `\0`이 들어간다.  
세 번째 호출 뒤에는 `r3`가 0이 되고 `dst3`에는 시퀀스 `good\0`가 들어간다.

#### K.3.7.2 Concatenation functions

##### K.3.7.2.1 The `strcat_s` function

### Synopsis

```c
#define __STDC_WANT_LIB_EXT1__ 1
#include <string.h>
errno_t strcat_s(char * restrict s1, rsize_t s1max, const char * restrict s2);
```

### Runtime-constraints

2 `m`을 `strcat_s` 진입 시점의 값 `s1max - strnlen_s(s1, s1max)`라고 하자.

3 `s1`과 `s2`는 모두 null pointer여서는 안 된다. `s1max`는 `RSIZE_MAX`보다 커서는 안 된다. `s1max`는 0과 같아서는 안 된다. `m`은 0과 같아서는 안 된다.509) `m`은 `strnlen_s(s2, m)`보다 커야 한다. 겹치는 object들 사이에서 복사가 일어나서는 안 된다.

4 runtime-constraint violation이 있으면, `s1`이 null pointer가 아니고 `s1max`가 0보다 크며 `RSIZE_MAX` 이하인 경우 `strcat_s`는 `s1[0]`을 null 문자로 설정한다.

### Description

5 `strcat_s` 함수는 `s2`가 가리키는 문자열의 복사본을(terminating null character 포함) `s1`이 가리키는 문자열 끝에 덧붙인다. `s2`의 첫 문자는 `s1` 끝의 null 문자를 덮어쓴다.

6 `strcat_s`가 반환할 때, `s1`이 가리키는 `s1max`개 문자 배열에서 `strcat_s`가 기록한 terminating null character(있는 경우) 뒤의 모든 원소는 unspecified 값을 갖는다.510)

### Returns

7 `strcat_s` 함수는 runtime-constraint violation이 없으면 0을 반환한다.511) 그렇지 않으면 0이 아닌 값을 반환한다.

##### K.3.7.2.2 The `strncat_s` function

### Synopsis

```c
#define __STDC_WANT_LIB_EXT1__ 1
#include <string.h>
errno_t strncat_s(char * restrict s1, rsize_t s1max, const char * restrict s2,
                  rsize_t n);
```

### Runtime-constraints

2 `m`을 `strncat_s` 진입 시점의 값 `s1max - strnlen_s(s1, s1max)`라고 하자.

3 `s1`과 `s2`는 모두 null pointer여서는 안 된다. `s1max`와 `n`은 모두 `RSIZE_MAX`보다 커서는 안 된다. `s1max`는 0과 같아서는 안 된다. `m`은 0과 같아서는 안 된다.512) `n`이 `m`보다 작지 않다면 `m`은 `strnlen_s(s2, m)`보다 커야 한다. 겹치는 object들 사이에서 복사가 일어나서는 안 된다.

4 runtime-constraint violation이 있으면, `s1`이 null pointer가 아니고 `s1max`가 0보다 크며 `RSIZE_MAX` 이하인 경우 `strncat_s`는 `s1[0]`을 null 문자로 설정한다.

### Description

5 `strncat_s` 함수는 `s2`가 가리키는 배열에서 연속된 최대 `n`개의 문자만을(`null` 문자 뒤의 문자는 복사하지 않음) `s1`이 가리키는 문자열 끝에 덧붙인다. `s2`의 첫 문자는 `s1` 끝의 null 문자를 덮어쓴다. `s2`에서 null 문자가 복사되지 않았다면 `s1[s1max - m + n]`은 null 문자로 설정된다.

6 `strncat_s`가 반환할 때, `s1`이 가리키는 `s1max`개 문자 배열에서 `strncat_s`가 기록한 terminating null character(있는 경우) 뒤의 모든 원소는 unspecified 값을 갖는다.513)

### Returns

7 `strncat_s` 함수는 runtime-constraint violation이 없으면 0을 반환한다.514) 그렇지 않으면 0이 아닌 값을 반환한다.

8 EXAMPLE 1 `strncat_s` 함수는 결과가 null 종료되지 않거나 대상 배열 끝을 넘어 문자가 기록되는 위험 없이 문자열을 복사하는 데 사용할 수 있다.

```c
#define __STDC_WANT_LIB_EXT1__ 1
#include <string.h>
/* ... */
char s1[100] = "good";
char s2[6] = "hello";
char s3[6] = "hello";
char s4[7] = "abc";
char s5[1000] = "bye";
int r1, r2, r3, r4;
r1 = strncat_s(s1, 100, s5, 1000);
r2 = strncat_s(s2, 6, "", 1);
r3 = strncat_s(s3, 6, "X", 2);
r4 = strncat_s(s4, 7, "defghijklmn", 3);
```

첫 번째 호출 뒤에는 `r1`이 0이 되고 `s1`에는 시퀀스 `goodbye\0`가 들어간다.  
두 번째 호출 뒤에는 `r2`가 0이 되고 `s2`에는 시퀀스 `hello\0`가 들어간다.  
세 번째 호출 뒤에는 `r3`가 0이 아닌 값이 되고 `s3`에는 시퀀스 `\0`이 들어간다.  
네 번째 호출 뒤에는 `r4`가 0이 되고 `s4`에는 시퀀스 `abcdef\0`가 들어간다.

#### K.3.7.3 Search functions

##### K.3.7.3.1 The `strtok_s` function

### Synopsis

```c
#define __STDC_WANT_LIB_EXT1__ 1
#include <string.h>
char *strtok_s(char * restrict s1, rsize_t * restrict s1max,
               const char * restrict s2, char ** restrict ptr);
```

### Runtime-constraints

2 `s1max`, `s2`, `ptr`는 모두 null pointer여서는 안 된다. `s1`이 null pointer이면 `*ptr`는 null pointer여서는 안 된다. `*s1max` 값은 `RSIZE_MAX`보다 커서는 안 된다. 찾은 token의 끝은 첫 호출에서는 `s1`의 처음 `*s1max`개 문자 안에서 발생해야 하며, 후속 호출에서는 탐색이 재개되는 위치의 처음 `*s1max`개 문자 안에서 발생해야 한다.

3 runtime-constraint violation이 있으면 `strtok_s` 함수는 `s1`이나 `s2` pointer를 간접 참조하지 않으며, `ptr`가 가리키는 object에도 값을 저장하지 않는다.

### Description

4 `strtok_s` 함수에 대한 일련의 호출은 `s1`이 가리키는 문자열을 token들의 시퀀스로 분해하며, 각 token은 `s2`가 가리키는 문자열의 문자들 중 하나로 구분된다. 네 번째 인수는 호출자가 제공하는 `char` pointer를 가리키며, `strtok_s` 함수는 같은 문자열 스캔을 계속하는 데 필요한 정보를 여기에 저장한다.

5 이 시퀀스의 첫 호출은 첫 번째 인수가 null이 아니며, `s1max`는 첫 번째 인수가 가리키는 character array의 원소 수를 값으로 가지는 object를 가리킨다. 첫 호출은 `ptr`이 가리키는 object에 초기값을 저장하고, `ptr`과의 관계에서 남아 있는 원소 수를 반영하도록 `s1max`가 가리키는 값을 갱신한다. 시퀀스의 후속 호출은 첫 번째 인수가 null이고, `s1max`와 `ptr`이 가리키는 object들은 시퀀스의 이전 호출이 저장한 값을 가져야 하며, 그 값은 다시 갱신된다. `s2`가 가리키는 separator string은 호출마다 달라도 된다.

6 시퀀스의 첫 호출은 `s1`이 가리키는 문자열에서 현재 `s2`가 가리키는 separator string에 포함되지 않는 첫 문자를 찾는다. 그런 문자를 찾지 못하면 `s1`이 가리키는 문자열에는 token이 없고 `strtok_s` 함수는 null pointer를 반환한다. 그런 문자를 찾으면 그것이 첫 번째 token의 시작이다.

7 그 다음 `strtok_s` 함수는 그 위치부터 시작하여, 현재 separator string에 포함되는 `s1`의 첫 문자를 찾는다. 그런 문자를 찾지 못하면 현재 token은 `s1`이 가리키는 문자열의 끝까지 이어지고, 같은 문자열에 대한 이후 token 탐색은 null pointer를 반환한다. 그런 문자를 찾으면 그 문자는 null 문자로 덮어써져 현재 token을 끝낸다.

8 모든 경우에 `strtok_s` 함수는 `ptr`이 가리키는 pointer에 충분한 정보를 저장하여, 후속 호출에서 `s1`에 null pointer와 수정되지 않은 `ptr` 값을 전달하면 null 문자로 덮어쓴 원소(있는 경우)의 바로 다음부터 탐색을 시작하게 해야 한다.

### Returns

9 `strtok_s` 함수는 token의 첫 문자에 대한 pointer를 반환하며, token이 없거나 runtime-constraint violation이 있으면 null pointer를 반환한다.

10 EXAMPLE

```c
#define __STDC_WANT_LIB_EXT1__ 1
#include <string.h>
static char str1[] = "?a???b,,,#c";
static char str2[] = "\t \t";
char *t, *ptr1, *ptr2;
rsize_t max1 = sizeof(str1);
rsize_t max2 = sizeof(str2);
t = strtok_s(str1, &max1, "?", &ptr1); // t는 token "a"를 가리킨다
t = strtok_s(NULL, &max1, ",", &ptr1); // t는 token "??b"를 가리킨다
t = strtok_s(str2, &max2, " \t", &ptr2); // t는 null pointer이다
t = strtok_s(NULL, &max1, "#,", &ptr1); // t는 token "c"를 가리킨다
t = strtok_s(NULL, &max1, "?", &ptr1); // t는 null pointer이다
```

#### K.3.7.4 Miscellaneous functions

##### K.3.7.4.1 The `memset_s` function

### Synopsis

```c
#define __STDC_WANT_LIB_EXT1__ 1
#include <string.h>
errno_t memset_s(void *s, rsize_t smax, int c, rsize_t n)
```

### Runtime-constraints

2 `s`는 null pointer여서는 안 된다. `smax`와 `n`은 모두 `RSIZE_MAX`보다 커서는 안 된다. `n`은 `smax`보다 커서는 안 된다.

3 runtime-constraint violation이 있으면, `s`가 null pointer가 아니고 `smax`가 `RSIZE_MAX`보다 크지 않은 경우 `memset_s` 함수는 `c`의 값(`unsigned char`로 변환한 값)을 `s`가 가리키는 object의 처음 `smax`개 문자 각각에 저장한다.

### Description

4 `memset_s` 함수는 `c`의 값(`unsigned char`로 변환한 값)을 `s`가 가리키는 object의 처음 `n`개 문자 각각에 복사한다. `memset`과 달리 `memset_s` 함수 호출은(5.1.2.3)에 설명된 abstract machine 규칙에 따라 엄격히 평가되어야 한다. 즉 `memset_s` 함수 호출은 `s`와 `n`이 가리키는 memory가 미래에 접근될 수 있으며 따라서 `c`가 지시하는 값을 포함한다고 가정해야 한다.

### Returns

5 `memset_s` 함수는 runtime-constraint violation이 없으면 0을 반환한다. 그렇지 않으면 0이 아닌 값을 반환한다.

##### K.3.7.4.2 The `strerror_s` function

### Synopsis

```c
#define __STDC_WANT_LIB_EXT1__ 1
#include <string.h>
errno_t strerror_s(char *s, rsize_t maxsize, errno_t errnum);
```

### Runtime-constraints

2 `s`는 null pointer여서는 안 된다. `maxsize`는 `RSIZE_MAX`보다 커서는 안 된다. `maxsize`는 0과 같아서는 안 된다.

3 runtime-constraint violation이 있으면 `s`가 가리키는 배열(있는 경우)은 수정되지 않는다.

### Description

4 `strerror_s` 함수는 `errnum`의 수를 locale-specific message string으로 대응시킨다. 일반적으로 `errnum` 값은 `errno`에서 오지만, `strerror_s`는 형 `int`의 어떤 값도 메시지로 대응시켜야 한다.

5 원하는 문자열의 길이가 `maxsize`보다 작으면 그 문자열은 `s`가 가리키는 배열로 복사된다.

6 그렇지 않고 `maxsize`가 0보다 크면, 문자열의 처음 `maxsize-1`개 문자를 `s`가 가리키는 배열로 복사하고 `s[maxsize-1]`을 null 문자로 설정한다. 그리고 `maxsize`가 3보다 크면 `s[maxsize-2]`, `s[maxsize-3]`, `s[maxsize-4]`는 마침표 문자(`.`)로 설정된다.

### Returns

7 `strerror_s` 함수는 원하는 문자열의 길이가 `maxsize`보다 작고 runtime-constraint violation이 없으면 0을 반환한다. 그렇지 않으면 `strerror_s` 함수는 0이 아닌 값을 반환한다.

##### K.3.7.4.3 The `strerrorlen_s` function

### Synopsis

```c
#define __STDC_WANT_LIB_EXT1__ 1
#include <string.h>
size_t strerrorlen_s(errno_t errnum);
```

### Description

2 `strerrorlen_s` 함수는 `strerror_s` 함수가 `errnum`에 대응시키는 (잘리지 않은) locale-specific message string의 길이를 계산한다.

### Returns

3 `strerrorlen_s` 함수는 전체 메시지 문자열의 문자 수를(null 문자는 제외) 반환한다.

##### K.3.7.4.4 The `strnlen_s` function

### Synopsis

```c
#define __STDC_WANT_LIB_EXT1__ 1
#include <string.h>
size_t strnlen_s(const char *s, size_t maxsize);
```

### Description

2 `strnlen_s` 함수는 `s`가 가리키는 문자열의 길이를 계산한다.

### Returns

3 `s`가 null pointer이면515) `strnlen_s` 함수는 0을 반환한다.

4 그렇지 않으면 `strnlen_s` 함수는 terminating null character 앞에 오는 문자 수를 반환한다. `s`의 처음 `maxsize`개 문자 안에 null 문자가 없으면 `strnlen_s`는 `maxsize`를 반환한다. `strnlen_s`는 `s`의 처음 `maxsize`개 문자까지만 접근해야 한다.

### K.3.8 Date and time `<time.h>`

1 헤더 `<time.h>`는 두 개의 형을 정의한다.

2 그 형은 다음과 같다.

```c
errno_t
```

이는 형 `int`이고,

```c
rsize_t
```

이는 형 `size_t`이다.

490) 이전 handler가 null pointer 인수로 `set_constraint_handler_s`를 호출하여 등록된 것이었다면, 구현 기본 handler에 대한 pointer가 반환된다(`NULL`이 아님).  
491) 많은 구현은 `abort` 함수가 호출되면 debugger를 실행한다.  
492) runtime-constraint handler가 `ignore_handler_s` 함수로 설정되어 있으면, runtime-constraint violation이 발생한 어떤 library function이든 호출자에게 반환한다. 호출자는 library function의 규정에 따라(runtime-constraint violation이 보통 0이 아닌 `errno_t`를 반환하게 되어 있음) violation 발생 여부를 판별할 수 있다.  
493) 많은 구현은 environment list를 수정하는 비표준 함수를 제공한다.  
494) 즉 전달된 값이 `p`라면, 다음 식들은 항상 유효하며 0이 아니다.

```c
((char *)p - (char *)base) % size == 0
(char *)p >= (char *)base
(char *)p < (char *)base + nmemb * size
```

495) 실제로 이는 전체 배열이 comparison function에 따라 정렬되어 있음을 뜻한다.  
496) `context` 인수는 comparison function이 자신의 일을 수행하는 데 사용하기 위한 것이다. 예를 들어 comparison function이 사용하는 collation sequence를 지정할 수 있다.  
497) 인수가 null pointer이고 호출이 실제로 실행되면 동작은 undefined이다.  
498) 이는 obsolescent feature이다.  
499) `context` 인수는 comparison function이 자신의 일을 수행하는 데 사용하기 위한 것이다. 예를 들어 comparison function이 사용하는 collation sequence를 지정할 수 있다.  
500) locale이 shift state를 바꾸기 위한 특수 바이트를 사용한다면, 이 바이트들은 별도의 wide character code를 생성하지 않고 인접한 multibyte character와 함께 묶인다.  
501) 따라서 `dst`가 null pointer이면 `len`의 값은 무시된다.  
502) 이로써 구현은, 필요한 위치에 terminating null character가 없음을 발견하기 전에 multibyte string 변환을 시도할 수 있다.  
503) 변환이 terminating null wide character에 도달해서 멈췄다면, 저장된 바이트에는 null byte 바로 직전에 initial shift state에 도달하는 데 필요한 바이트도 포함된다. 그러나 terminating null wide character에 도달하기 전에 변환이 멈췄다면 결과는 null 종료되지만 initial shift state로 끝나지 않을 수 있다.  
504) `len`이 `dstmax`보다 작지 않을 때는, 구현이 runtime-constraint violation을 발견하기 전에 배열을 채워 버릴 수 있다.  
505) 이로써 구현은 `s2`에서 `s1`로 문자를 복사하면서 동시에 그 문자들 가운데 null이 있는지도 검사할 수 있다. 이런 접근에서는 첫 번째 원소가 null 문자로 설정되었음을 발견하기 전에 `s1`의 모든 원소에 문자를 기록할 수도 있다.  
506) 반환값 0은 `s2`가 가리키는 문자열에서 요청된 모든 문자가 `s1`이 가리키는 배열 안에 맞았고, `s1`의 결과가 null 종료되었음을 뜻한다.  
507) 이로써 구현은 `s2`에서 `s1`로 문자를 복사하면서 동시에 그 문자들 가운데 null이 있는지도 검사할 수 있다. 이런 접근에서는 첫 번째 원소가 null 문자로 설정되었음을 발견하기 전에 `s1`의 모든 원소에 문자를 기록할 수도 있다.  
508) 반환값 0은 `s2`가 가리키는 문자열에서 요청된 모든 문자가 `s1`이 가리키는 배열 안에 맞았고, `s1`의 결과가 null 종료되었음을 뜻한다.  
509) 0이라는 것은 `strcat_s` 진입 시 `s1`이 null 종료되지 않았음을 뜻한다.  
510) 이로써 구현은 `s2`에서 `s1`로 문자를 덧붙이면서 동시에 그 문자들 가운데 null이 있는지도 검사할 수 있다. 이런 접근에서는 첫 번째 원소가 null 문자로 설정되었음을 발견하기 전에 `s1`의 모든 원소에 문자를 기록할 수도 있다.  
511) 반환값 0은 `s2`가 가리키는 문자열에서 요청된 모든 문자가 `s1`이 가리키는 문자열에 덧붙여졌고, `s1`의 결과가 null 종료되었음을 뜻한다.  
512) 0이라는 것은 `strncat_s` 진입 시 `s1`이 null 종료되지 않았음을 뜻한다.  
513) 이로써 구현은 `s2`에서 `s1`로 문자를 덧붙이면서 동시에 그 문자들 가운데 null이 있는지도 검사할 수 있다. 이런 접근에서는 첫 번째 원소가 null 문자로 설정되었음을 발견하기 전에 `s1`의 모든 원소에 문자를 기록할 수도 있다.  
514) 반환값 0은 `s2`가 가리키는 문자열에서 요청된 모든 문자가 `s1`이 가리키는 문자열에 덧붙여졌고, `s1`의 결과가 null 종료되었음을 뜻한다.  
515) `strnlen_s` 함수에는 runtime-constraint가 없다는 점에 유의하라. null pointer나 종료되지 않은 문자열 인수에 대해 반환값이 정해져 있다는 점과 함께, 이런 runtime-constraint 부재는 `strnlen_s`를 그러한 예외적 데이터를 무리 없이 처리하는 알고리즘에 유용하게 만든다.
