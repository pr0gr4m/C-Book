# ISO/IEC 9899:2023 (N3054) 번역

원본: `C23/splits/out_offset19/54_P21_annex_K_part04.pdf`  
범위: Annex K.3.9.2.3.1(계속) ~ K.3.9.3.2.2

## Annex K

(normative)

## Bounds-checking interfaces

### K.3.9 Extended multibyte and wide character utilities `<wchar.h>` (계속)

#### K.3.9.2 General wide string utilities (계속)

##### K.3.9.2.3 Wide string search functions (계속)

###### K.3.9.2.3.1 The `wcstok_s` function (계속)

10 EXAMPLE

```c
#define __STDC_WANT_LIB_EXT1__ 1
#include <wchar.h>
static wchar_t str1[] = L"?a???b,,,#c";
static wchar_t str2[] = L"\t \t";
wchar_t *t, *ptr1, *ptr2;
rsize_t max1 = wcslen(str1)+1;
rsize_t max2 = wcslen(str2)+1;
t = wcstok_s(str1, &max1, "?", &ptr1); // t는 token "a"를 가리킨다
t = wcstok_s(NULL, &max1, ",", &ptr1); // t는 token "??b"를 가리킨다
t = wcstok_s(str2, &max2, " \t", &ptr2); // t는 null pointer이다
t = wcstok_s(NULL, &max1, "#,", &ptr1); // t는 token "c"를 가리킨다
t = wcstok_s(NULL, &max1, "?", &ptr1); // t는 null pointer이다
```

##### K.3.9.2.4 Miscellaneous functions

###### K.3.9.2.4.1 The `wcsnlen_s` function

### Synopsis

```c
#define __STDC_WANT_LIB_EXT1__ 1
#include <wchar.h>
size_t wcsnlen_s(const wchar_t *s, size_t maxsize);
```

### Description

2 `wcsnlen_s` 함수는 `s`가 가리키는 wide string의 길이를 계산한다.

### Returns

3 `s`가 null pointer이면539) `wcsnlen_s` 함수는 0을 반환한다.

4 그렇지 않으면 `wcsnlen_s` 함수는 terminating null wide character 앞에 오는 wide character 수를 반환한다. `s`의 처음 `maxsize`개 wide character 안에 null wide character가 없으면 `wcsnlen_s`는 `maxsize`를 반환한다. `wcsnlen_s`는 `s`의 처음 `maxsize`개 wide character까지만 접근해야 한다.

#### K.3.9.3 Extended multibyte/wide character conversion utilities

##### K.3.9.3.1 Restartable multibyte/wide character conversion functions

1 `wcrtomb`와 달리 `wcrtomb_s`는 `ps` 매개변수(conversion state에 대한 pointer)가 null pointer인 것을 허용하지 않는다.

###### K.3.9.3.1.1 The `wcrtomb_s` function

### Synopsis

```c
#include <wchar.h>
errno_t wcrtomb_s(size_t * restrict retval, char * restrict s, rsize_t smax,
                  wchar_t wc, mbstate_t * restrict ps);
```

### Runtime-constraints

2 `retval`과 `ps`는 모두 null pointer여서는 안 된다. `s`가 null pointer가 아니면 `smax`는 0과 같아서는 안 되고 `RSIZE_MAX`보다 커서도 안 된다. `s`가 null pointer가 아니면 `smax`는 `s`가 가리키는 배열에 저장될 바이트 수보다 작아서는 안 된다. `s`가 null pointer이면 `smax`는 0과 같아야 한다.

3 runtime-constraint violation이 있으면 `wcrtomb_s`는 다음과 같이 동작한다. `s`가 null pointer가 아니고 `smax`가 0보다 크며 `RSIZE_MAX` 이하이면 `wcrtomb_s`는 `s[0]`을 null 문자로 설정한다. `retval`이 null pointer가 아니면 `wcrtomb_s`는 `*retval`을 `(size_t)(-1)`로 설정한다.

### Description

4 `s`가 null pointer이면 `wcrtomb_s` 함수는 다음 호출과 동등하다.

```c
wcrtomb_s(&retval, buf, sizeof buf, L'\0', ps)
```

여기서 `retval`과 `buf`는 적절한 형의 내부 변수이고, `buf`의 크기는 `MB_CUR_MAX`보다 크다.

5 `s`가 null pointer가 아니면 `wcrtomb_s` 함수는 `wc`로 주어진 wide character에 대응하는 multibyte character를 표현하는 데 필요한 바이트 수(shift sequence 포함)를 결정하고, 그 multibyte character 표현을 첫 원소를 `s`가 가리키는 배열에 저장한다. 저장되는 바이트 수는 최대 `MB_CUR_MAX`이다. `wc`가 null wide character이면, initial shift state로 복귀하는 데 필요한 shift sequence가 앞에 붙은 null byte가 저장된다. 이때 결과로 서술되는 상태는 initial conversion state다.

6 `wc`가 유효한 multibyte character에 대응하지 않으면 encoding error가 발생한다. 이 경우 `wcrtomb_s` 함수는 `*retval`에 `(size_t)(-1)` 값을 저장하고 conversion state는 unspecified이다. 그렇지 않으면 `wcrtomb_s` 함수는 `s`가 가리키는 배열에 저장된 바이트 수(shift sequence 포함)를 `*retval`에 저장한다.

### Returns

7 `wcrtomb_s` 함수는 runtime-constraint violation도 encoding error도 발생하지 않았으면 0을 반환한다. 그렇지 않으면 0이 아닌 값을 반환한다.

##### K.3.9.3.2 Restartable multibyte/wide string conversion functions

1 `mbsrtowcs`와 `wcsrtombs`와 달리 `mbsrtowcs_s`와 `wcsrtombs_s`는 `ps` 매개변수(conversion state에 대한 pointer)가 null pointer인 것을 허용하지 않는다.

###### K.3.9.3.2.1 The `mbsrtowcs_s` function

### Synopsis

```c
#include <wchar.h>
errno_t mbsrtowcs_s(size_t * restrict retval, wchar_t * restrict dst,
                    rsize_t dstmax, const char ** restrict src, rsize_t len,
                    mbstate_t * restrict ps);
```

### Runtime-constraints

2 `retval`, `src`, `*src`, `ps`는 모두 null pointer여서는 안 된다. `dst`가 null pointer가 아니면 `len`과 `dstmax`는 모두 `RSIZE_MAX/sizeof(wchar_t)`보다 커서는 안 된다. `dst`가 null pointer이면 `dstmax`는 0과 같아야 한다. `dst`가 null pointer가 아니면 `dstmax`는 0과 같아서는 안 된다. `dst`가 null pointer가 아니고 `len`이 `dstmax`보다 작지 않다면, `*src`가 가리키는 배열의 처음 `dstmax`개 multibyte character 안에서 null 문자가 발생해야 한다.

3 runtime-constraint violation이 있으면 `mbsrtowcs_s`는 다음과 같이 동작한다. `retval`이 null pointer가 아니면 `mbsrtowcs_s`는 `*retval`을 `(size_t)(-1)`로 설정한다. `dst`가 null pointer가 아니고 `dstmax`가 0보다 크며 `RSIZE_MAX/sizeof(wchar_t)` 이하이면 `mbsrtowcs_s`는 `dst[0]`을 null wide character로 설정한다.

### Description

4 `mbsrtowcs_s` 함수는 `ps`가 가리키는 object가 서술하는 conversion state에서 시작하는 multibyte character 시퀀스를 `src`가 간접적으로 가리키는 배열에서 읽어, 대응하는 wide character 시퀀스로 변환한다. `dst`가 null pointer가 아니면 변환된 문자들은 `dst`가 가리키는 배열에 저장된다. 변환은 terminating null 문자까지, 그리고 그것을 포함하여 계속되며, 그 null 문자도 저장된다. 변환은 두 경우에 더 일찍 멈춘다. 유효한 multibyte character를 이루지 못하는 바이트 시퀀스를 만난 경우, 또는(`dst`가 null pointer가 아닐 때) `dst`가 가리키는 배열에 `len`개의 wide character가 저장된 경우다.540) `dst`가 null pointer가 아니고 `dst`가 가리키는 배열에 null wide character가 저장되지 않았다면 `dst[len]`은 null wide character로 설정된다. 각 변환은 마치 `mbrtowc` 함수를 호출한 것처럼 수행된다.

5 `dst`가 null pointer가 아니면 `src`가 가리키는 pointer object에는 null pointer(변환이 terminating null character에 도달하여 멈춘 경우) 또는 마지막으로 변환된 multibyte character의 바로 다음 주소(있는 경우)가 대입된다. 변환이 terminating null character에 도달해서 멈췄고 `dst`가 null pointer가 아니면, 결과로 서술되는 상태는 initial conversion state다.

6 `dst`가 null pointer인지 여부와 무관하게, 입력 변환이 유효한 multibyte character를 이루지 못하는 바이트 시퀀스를 만나면 encoding error가 발생한다. 이 경우 `mbsrtowcs_s` 함수는 `*retval`에 `(size_t)(-1)` 값을 저장하고 conversion state는 unspecified이다. 그렇지 않으면 `mbsrtowcs_s` 함수는 성공적으로 변환된 multibyte character 수를, terminating null 문자는 제외하고, `*retval`에 저장한다.

7 `mbsrtowcs_s`가 반환할 때, `dst`가 가리키는 `dstmax`개 wide character 배열에서 `mbsrtowcs_s`가 기록한 terminating null wide character(있는 경우) 뒤의 모든 원소는 unspecified 값을 갖는다.541)

8 겹치는 object들 사이에서 복사가 일어나면 그 object들은 unspecified 값을 갖는다.

### Returns

9 `mbsrtowcs_s` 함수는 runtime-constraint violation도 encoding error도 발생하지 않았으면 0을 반환한다. 그렇지 않으면 0이 아닌 값을 반환한다.

###### K.3.9.3.2.2 The `wcsrtombs_s` function

### Synopsis

```c
#include <wchar.h>
errno_t wcsrtombs_s(size_t * restrict retval, char * restrict dst,
                    rsize_t dstmax, const wchar_t ** restrict src, rsize_t len,
                    mbstate_t * restrict ps);
```

### Runtime-constraints

2 `retval`, `src`, `*src`, `ps`는 모두 null pointer여서는 안 된다. `dst`가 null pointer가 아니면 `len`은 `RSIZE_MAX/sizeof(wchar_t)`보다 커서는 안 되고 `dstmax`는 `RSIZE_MAX`보다 커서는 안 된다. `dst`가 null pointer이면 `dstmax`는 0과 같아야 한다. `dst`가 null pointer가 아니면 `dstmax`는 0과 같아서는 안 된다. `dst`가 null pointer가 아니고 `len`이 `dstmax`보다 작지 않다면, 변환은(아래 설명대로) terminating null wide character에 도달했거나 encoding error가 발생했기 때문에 중단되었어야 한다.

3 runtime-constraint violation이 있으면 `wcsrtombs_s`는 다음과 같이 동작한다. `retval`이 null pointer가 아니면 `wcsrtombs_s`는 `*retval`을 `(size_t)(-1)`로 설정한다. `dst`가 null pointer가 아니고 `dstmax`가 0보다 크며 `RSIZE_MAX` 이하이면 `wcsrtombs_s`는 `dst[0]`을 null 문자로 설정한다.

### Description

4 `wcsrtombs_s` 함수는 `src`가 간접적으로 가리키는 배열의 wide character 시퀀스를, `ps`가 가리키는 object가 서술하는 conversion state에서 시작하는 대응 multibyte character 시퀀스로 변환한다. `dst`가 null pointer가 아니면 변환된 문자들은 `dst`가 가리키는 배열에 저장된다. 변환은 terminating null wide character까지, 그리고 그것을 포함하여 계속되며, 그에 대응하는 것도 저장된다. 변환은 두 경우에 더 일찍 멈춘다.

- 유효한 multibyte character에 대응하지 않는 wide character에 도달한 경우
- `dst`가 null pointer가 아닐 때, 다음 multibyte character를 저장하면 `dst`가 가리키는 배열에 저장할 총 바이트 수 제한 `n`을 넘게 되는 경우. 변환 중인 wide character가 null wide character이면 `n`은 `len`과 `dstmax` 중 더 작은 값이고, 그렇지 않으면 `n`은 `len`과 `dstmax-1` 중 더 작은 값이다.

변환이 null wide character를 변환하지 못한 채 멈추고 `dst`가 null pointer가 아니면, 이미 저장된 multibyte character들 바로 뒤에 이어 `dst`가 가리키는 배열에 null 문자가 저장된다. 각 변환은 마치 `wcrtomb` 함수를 호출한 것처럼 수행된다.542)

5 `dst`가 null pointer가 아니면 `src`가 가리키는 pointer object에는 null pointer(변환이 terminating null wide character에 도달해서 멈춘 경우) 또는 마지막으로 변환된 wide character의 바로 다음 주소(있는 경우)가 대입된다. 변환이 terminating null wide character에 도달해서 멈춘 경우, 결과로 서술되는 상태는 initial conversion state다.

6 `dst`가 null pointer인지 여부와 무관하게, 입력 변환이 유효한 multibyte character에 대응하지 않는 wide character를 만나면 encoding error가 발생한다. 이 경우 `wcsrtombs_s` 함수는 `*retval`에 `(size_t)(-1)` 값을 저장하고 conversion state는 unspecified이다. 그렇지 않으면 `wcsrtombs_s` 함수는 결과 multibyte character 시퀀스의 바이트 수를, terminating null 문자는 제외하고, `*retval`에 저장한다.

7 `wcsrtombs_s`가 반환할 때, `dst`가 가리키는 `dstmax`개 원소 배열에서 `wcsrtombs_s`가 기록한 terminating null character(있는 경우) 뒤의 모든 원소는 unspecified 값을 갖는다.543)

8 겹치는 object들 사이에서 복사가 일어나면 그 object들은 unspecified 값을 갖는다.

### Returns

9 `wcsrtombs_s` 함수는 runtime-constraint violation도 encoding error도 발생하지 않았으면 0을 반환한다. 그렇지 않으면 0이 아닌 값을 반환한다.

539) `wcsnlen_s` 함수에는 runtime-constraint가 없다는 점에 유의하라. null pointer나 종료되지 않은 wide string 인수에 대해 정해진 반환값과 함께, 이런 runtime-constraint 부재는 `wcsnlen_s`를 그러한 예외적 데이터를 무리 없이 처리하는 알고리즘에 유용하게 만든다.  
540) 따라서 `dst`가 null pointer이면 `len`의 값은 무시된다.  
541) 이로써 구현은, 필요한 위치에 terminating null character가 없음을 발견하기 전에 multibyte string 변환을 시도할 수 있다.  
542) 변환이 terminating null wide character에 도달해서 멈췄다면, 저장된 바이트에는 null byte 바로 직전에 initial shift state에 도달하는 데 필요한 바이트도 포함된다. 그러나 terminating null wide character에 도달하기 전에 변환이 멈췄다면 결과는 null 종료되지만 initial shift state로 끝나지 않을 수 있다.  
543) `len`이 `dstmax`보다 작지 않을 때는, 구현이 runtime-constraint violation을 발견하기 전에 배열을 채워 버릴 수 있다.
