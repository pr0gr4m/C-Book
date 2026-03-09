# ISO/IEC 9899:2023 (N3054) 번역

원본: `C23/splits/out_offset19/47_P19_annex_F_H_part05.pdf`  
범위: Annex H.11.2 ~ H.13

## Annex H

(normative)

## IEC 60559 interchange and extended types

### H.11 Mathematics `<math.h>` (계속)

#### H.11.2 Functions (계속)

7.12.9 Nearest integer functions

```c
_DecimalN nearbyintdN(_DecimalN x);
_DecimalNx nearbyintdNx(_DecimalNx x);
_FloatN rintfN(_FloatN x);
_FloatNx rintfNx(_FloatNx x);
_DecimalN rintdN(_DecimalN x);
_DecimalNx rintdNx(_DecimalNx x);
long int lrintfN(_FloatN x);
long int lrintfNx(_FloatNx x);
long int lrintdN(_DecimalN x);
long int lrintdNx(_DecimalNx x);
long long int llrintfN(_FloatN x);
long long int llrintfNx(_FloatNx x);
long long int llrintdN(_DecimalN x);
long long int llrintdNx(_DecimalNx x);
_FloatN roundfN(_FloatN x);
_FloatNx roundfNx(_FloatNx x);
_DecimalN rounddN(_DecimalN x);
_DecimalNx rounddNx(_DecimalNx x);
long int lroundfN(_FloatN x);
long int lroundfNx(_FloatNx x);
long int lrounddN(_DecimalN x);
long int lrounddNx(_DecimalNx x);
long long int llroundfN(_FloatN x);
long long int llroundfNx(_FloatNx x);
long long int llrounddN(_DecimalN x);
long long int llrounddNx(_DecimalNx x);
_FloatN roundevenfN(_FloatN x);
_FloatNx roundevenfNx(_FloatNx x);
_DecimalN roundevendN(_DecimalN x);
_DecimalNx roundevendNx(_DecimalNx x);
_FloatN truncfN(_FloatN x);
_FloatNx truncfNx(_FloatNx x);
_DecimalN truncdN(_DecimalN x);
_DecimalNx truncdNx(_DecimalNx x);
_FloatN fromfpfN(_FloatN x, int rnd, unsigned int width);
_FloatNx fromfpfNx(_FloatNx x, int rnd, unsigned int width);
_DecimalN fromfpdN(_DecimalN x, int rnd, unsigned int width);
_DecimalNx fromfpdNx(_DecimalNx x, int rnd, unsigned int width);
_FloatN ufromfpfN(_FloatN x, int rnd, unsigned int width);
_FloatNx ufromfpfNx(_FloatNx x, int rnd, unsigned int width);
_DecimalN ufromfpdN(_DecimalN x, int rnd, unsigned int width);
_DecimalNx ufromfpdNx(_DecimalNx x, int rnd, unsigned int width);
_FloatN fromfpxfN(_FloatN x, int rnd, unsigned int width);
_FloatNx fromfpxfNx(_FloatNx x, int rnd, unsigned int width);
_DecimalN fromfpxdN(_DecimalN x, int rnd, unsigned int width);
_DecimalNx fromfpxdNx(_DecimalNx x, int rnd, unsigned int width);
_FloatN ufromfpxfN(_FloatN x, int rnd, unsigned int width);
_FloatNx ufromfpxfNx(_FloatNx x, int rnd, unsigned int width);
_DecimalN ufromfpxdN(_DecimalN x, int rnd, unsigned int width);
_DecimalNx ufromfpxdNx(_DecimalNx x, int rnd, unsigned int width);
```

7.12.10.2 Remainder functions

```c
_FloatN fmodfN(_FloatN x, _FloatN y);
_FloatNx fmodfNx(_FloatNx x, _FloatNx y);
_DecimalN fmoddN(_DecimalN x, _DecimalN y);
_DecimalNx fmoddNx(_DecimalNx x, _DecimalNx y);
_FloatN remainderfN(_FloatN x, _FloatN y);
_FloatNx remainderfNx(_FloatNx x, _FloatNx y);
_DecimalN remainderdN(_DecimalN x, _DecimalN y);
_DecimalNx remainderdNx(_DecimalNx x, _DecimalNx y);
_FloatN remquofN(_FloatN x, _FloatN y, int *quo);
_FloatNx remquofNx(_FloatNx x, _FloatNx y, int *quo);
```

7.12.11 Manipulation functions

```c
_FloatN copysignfN(_FloatN x, _FloatN y);
_FloatNx copysignfNx(_FloatNx x, _FloatNx y);
_DecimalN copysigndN(_DecimalN x, _DecimalN y);
_DecimalNx copysigndNx(_DecimalNx x, _DecimalNx y);
_FloatN nanfN(const char *tagp);
_FloatNx nanfNx(const char *tagp);
_DecimalN nandN(const char *tagp);
_DecimalNx nandNx(const char *tagp);
_FloatN nextafterfN(_FloatN x, _FloatN y);
_FloatNx nextafterfNx(_FloatNx x, _FloatNx y);
_DecimalN nextafterdN(_DecimalN x, _DecimalN y);
_DecimalNx nextafterdNx(_DecimalNx x, _DecimalNx y);
_FloatN nextupfN(_FloatN x);
_FloatNx nextupfNx(_FloatNx x);
_DecimalN nextupdN(_DecimalN x);
_DecimalNx nextupdNx(_DecimalNx x);
_FloatN nextdownfN(_FloatN x);
_FloatNx nextdownfNx(_FloatNx x);
_DecimalN nextdowndN(_DecimalN x);
_DecimalNx nextdowndNx(_DecimalNx x);
int canonicalizefN(_FloatN *cx, const _FloatN *x);
int canonicalizefNx(_FloatNx *cx, const _FloatNx *x);
int canonicalizedN(_DecimalN *cx, const _DecimalN *x);
int canonicalizedNx(_DecimalNx *cx, const _DecimalNx *x);
```

7.12.12 Maximum, minimum, and positive difference functions

```c
_FloatN fdimfN(_FloatN x, _FloatN y);
_FloatNx fdimfNx(_FloatNx x, _FloatNx y);
_DecimalN fdimdN(_DecimalN x, _DecimalN y);
_DecimalNx fdimdNx(_DecimalNx x, _DecimalNx y);
_FloatN fmaximumfN(_FloatN x, _FloatN y);
_FloatNx fmaximumfNx(_FloatNx x, _FloatNx y);
_DecimalN fmaximumdN(_DecimalN x, _DecimalN y);
_DecimalNx fmaximumdNx(_DecimalNx x, _DecimalNx y);
_FloatN fminimumfN(_FloatN x, _FloatN y);
_FloatNx fminimumfNx(_FloatNx x, _FloatNx y);
_DecimalN fminimumdN(_DecimalN x, _DecimalN y);
_DecimalNx fminimumdNx(_DecimalNx x, _DecimalNx y);
_FloatN fmaximum_magfN(_FloatN x, _FloatN y);
_FloatNx fmaximum_magfNx(_FloatNx x, _FloatNx y);
_DecimalN fmaximum_magdN(_DecimalN x, _DecimalN y);
_DecimalNx fmaximum_magdNx(_DecimalNx x, _DecimalNx y);
_FloatN fminimum_magfN(_FloatN x, _FloatN y);
_FloatNx fminimum_magfNx(_FloatNx x, _FloatNx y);
_DecimalN fminimum_magdN(_DecimalN x, _DecimalN y);
_DecimalNx fminimum_magdNx(_DecimalNx x, _DecimalNx y);
_FloatN fmaximum_numfN(_FloatN x, _FloatN y);
_FloatNx fmaximum_numfNx(_FloatNx x, _FloatNx y);
_DecimalN fmaximum_numdN(_DecimalN x, _DecimalN y);
_DecimalNx fmaximum_numdNx(_DecimalNx x, _DecimalNx y);
_FloatN fminimum_numfN(_FloatN x, _FloatN y);
_FloatNx fminimum_numfNx(_FloatNx x, _FloatNx y);
_DecimalN fminimum_numdN(_DecimalN x, _DecimalN y);
_DecimalNx fminimum_numdNx(_DecimalNx x, _DecimalNx y);
_FloatN fmaximum_mag_numfN(_FloatN x, _FloatN y);
_FloatNx fmaximum_mag_numfNx(_FloatNx x, _FloatNx y);
_DecimalN fmaximum_mag_numdN(_DecimalN x, _DecimalN y);
_DecimalNx fmaximum_mag_numdNx(_DecimalNx x, _DecimalNx y);
_FloatN fminimum_mag_numfN(_FloatN x, _FloatN y);
_FloatNx fminimum_mag_numfNx(_FloatNx x, _FloatNx y);
_DecimalN fminimum_mag_numdN(_DecimalN x, _DecimalN y);
_DecimalNx fminimum_mag_numdNx(_DecimalNx x, _DecimalNx y);
```

7.12.13.1 Fused multiply-add

```c
_FloatN fmafN(_FloatN x, _FloatN y, _FloatN z);
_FloatNx fmafNx(_FloatNx x, _FloatNx y, _FloatNx z);
_DecimalN fmadN(_DecimalN x, _DecimalN y, _DecimalN z);
_DecimalNx fmadNx(_DecimalNx x, _DecimalNx y, _DecimalNx z);
```

7.12.14 Functions that round result to narrower type

```c
_FloatM fMaddfN(_FloatN x, _FloatN y); // M < N
_FloatM fMaddfNx(_FloatNx x, _FloatNx y); // M <= N
_FloatMx fMxaddfN(_FloatN x, _FloatN y); // M < N
_FloatMx fMxaddfNx(_FloatNx x, _FloatNx y); // M < N
_DecimalM dMadddN(_DecimalN x, _DecimalN y); // M < N
_DecimalM dMadddNx(_DecimalNx x, _DecimalNx y); // M <= N
_DecimalMx dMxadddN(_DecimalN x, _DecimalN y); // M < N
_DecimalMx dMxadddNx(_DecimalNx x, _DecimalNx y); // M < N
_FloatM fMsubfN(_FloatN x, _FloatN y); // M < N
_FloatM fMsubfNx(_FloatNx x, _FloatNx y); // M <= N
_FloatMx fMxsubfN(_FloatN x, _FloatN y); // M < N
_FloatMx fMxsubfNx(_FloatNx x, _FloatNx y); // M < N
_DecimalM dMsubdN(_DecimalN x, _DecimalN y); // M < N
_DecimalM dMsubdNx(_DecimalNx x, _DecimalNx y); // M <= N
_DecimalMx dMxsubdN(_DecimalN x, _DecimalN y); // M < N
_DecimalMx dMxsubdNx(_DecimalNx x, _DecimalNx y); // M < N
_FloatM fMmulfN(_FloatN x, _FloatN y); // M < N
_FloatM fMmulfNx(_FloatNx x, _FloatNx y); // M <= N
_FloatMx fMxmulfN(_FloatN x, _FloatN y); // M < N
_FloatMx fMxmulfNx(_FloatNx x, _FloatNx y); // M < N
_DecimalM dMmuldN(_DecimalN x, _DecimalN y); // M < N
_DecimalM dMmuldNx(_DecimalNx x, _DecimalNx y); // M <= N
_DecimalMx dMxmuldN(_DecimalN x, _DecimalN y); // M < N
_DecimalMx dMxmuldNx(_DecimalNx x, _DecimalNx y); // M < N
_FloatM fMdivfN(_FloatN x, _FloatN y); // M < N
_FloatM fMdivfNx(_FloatNx x, _FloatNx y); // M <= N
_FloatMx fMxdivfN(_FloatN x, _FloatN y); // M < N
_FloatMx fMxdivfNx(_FloatNx x, _FloatNx y); // M < N
_DecimalM dMdivdN(_DecimalN x, _DecimalN y); // M < N
_DecimalM dMdivdNx(_DecimalNx x, _DecimalNx y); // M <= N
_DecimalMx dMxdivdN(_DecimalN x, _DecimalN y); // M < N
_DecimalMx dMxdivdNx(_DecimalNx x, _DecimalNx y); // M < N
_FloatM fMfmafN(_FloatN x, _FloatN y, _FloatN z); // M < N
_FloatM fMfmafNx(_FloatNx x, _FloatNx y, _FloatNx z); // M <= N
_FloatMx fMxfmafN(_FloatN x, _FloatN y, _FloatN z); // M < N
_FloatMx fMxfmafNx(_FloatNx x, _FloatNx y, _FloatNx z); // M < N
_DecimalM dMfmadN(_DecimalN x, _DecimalN y, _DecimalN z); // M < N
_DecimalM dMfmadNx(_DecimalNx x, _DecimalNx y, _DecimalNx z); // M <= N
_DecimalMx dMxfmadN(_DecimalN x, _DecimalN y, _DecimalN z); // M < N
_DecimalMx dMxfmadNx(_DecimalNx x, _DecimalNx y, _DecimalNx z); // M < N
_FloatM fMsqrtfN(_FloatN x); // M < N
_FloatM fMsqrtfNx(_FloatNx x); // M <= N
_FloatMx fMxsqrtfN(_FloatN x); // M < N
_FloatMx fMxsqrtfNx(_FloatNx x); // M < N
_DecimalM dMsqrtdN(_DecimalN x); // M < N
_DecimalM dMsqrtdNx(_DecimalNx x); // M <= N
_DecimalMx dMxsqrtdN(_DecimalN x); // M < N
_DecimalMx dMxsqrtdNx(_DecimalNx x); // M < N
```

7.12.15 Quantum and quantum exponent functions

```c
_DecimalN quantizedN(_DecimalN x, _DecimalN y);
_DecimalNx quantizedNx(_DecimalNx x, _DecimalNx y);
bool samequantumdN(_DecimalN x, _DecimalN y);
bool samequantumdNx(_DecimalNx x, _DecimalNx y);
_DecimalN quantumdN(_DecimalN x);
_DecimalNx quantumdNx(_DecimalNx x);
long long int llquantexpdN(_DecimalN x);
long long int llquantexpdNx(_DecimalNx x);
```

7.12.16 Decimal re-encoding functions

```c
void encodedecdN(unsigned char * restrict encptr,
const _DecimalN * restrict xptr);
void decodedecdN(_DecimalN * restrict xptr,
const unsigned char * restrict encptr);
void encodebindN(unsigned char * restrict encptr,
const _DecimalN * restrict xptr);
void decodebindN(_DecimalN * restrict xptr,
const unsigned char * restrict encptr);
```

F.10.12 Total order functions

```c
int totalorderfN(const _FloatN *x, const _FloatN *y);
int totalorderfNx(const _FloatNx *x, const _FloatNx *y);
int totalorderdN(const _DecimalN *x, const _DecimalN *y);
int totalorderdNx(const _DecimalNx *x, const _DecimalNx *y);
int totalordermagfN(const _FloatN *x, const _FloatN *y);
int totalordermagfNx(const _FloatNx *x, const _FloatNx *y);
int totalordermagdN(const _DecimalN *x, const _DecimalN *y);
int totalordermagdNx(const _DecimalNx *x, const _DecimalNx *y);
```

F.10.13 Payload functions

```c
_FloatN getpayloadfN(const _FloatN *x);
_FloatNx getpayloadfNx(const _FloatNx *x);
_DecimalN getpayloaddN(const _DecimalN *x);
_DecimalNx getpayloaddNx(const _DecimalNx *x);
int setpayloadfN(_FloatN *res, _FloatN pl);
int setpayloadfNx(_FloatNx *res, _FloatNx pl);
int setpayloaddN(_DecimalN *res, _DecimalN pl);
int setpayloaddNx(_DecimalNx *res, _DecimalNx pl);
int setpayloadsigfN(_FloatN *res, _FloatN pl);
int setpayloadsigfNx(_FloatNx *res, _FloatNx pl);
int setpayloadsigdN(_DecimalN *res, _DecimalN pl);
int setpayloadsigdNx(_DecimalNx *res, _DecimalNx pl);
```

2 `frexp` 함수(7.12.6.7)의 규정은 binary floating type에 대한 함수에도 standard floating type에서와 같은 방식으로 적용된다. 지수는 2의 정수 거듭제곱이며, 해당되는 경우 `value`는 `x * 2^exp`와 같다.

3 `ldexp` 함수(7.12.6.9)의 규정은 binary floating type에 대한 함수에도 standard floating type에서와 같은 방식으로 적용된다. 이 함수들은 `x * 2^exp`를 반환한다.

4 `logb` 함수(7.12.6.17)의 규정은 `b = 2`인 binary floating type에 적용된다.

5 `scalbn` 및 `scalbln` 함수(7.12.6.19)의 규정은 `b = 2`인 binary floating type에 적용된다.

#### H.11.3 Encoding conversion functions

1 이 하위절은 H.12의 수치 변환 함수와 함께, IEC 60559가 지정하는 비산술 interchange format을 지원하는 `<math.h>` 함수들을 도입한다. 이 형식들에 대한 지원은 이 annex의 선택 기능이다. 비산술 interchange format을 지원하지 않는 구현은 이 하위절의 함수들을 선언하지 않아도 된다.

2 비산술 interchange format은 floating type과 연결되지 않는다. conversion function의 매개변수로는 `unsigned char` 원소형 배열을 사용하며, 이는 비산술 형식일 수 있는 interchange format의 인코딩을 표현한다.

##### H.11.3.1 Encode and decode functions

1 이 하위절은 binary floating type의 표현을 `unsigned char` 배열의 인코딩과 상호 변환하는 함수를 지정한다.

###### H.11.3.1.1 The `encodefN` functions

Synopsis

```c
#define __STDC_WANT_IEC_60559_TYPES_EXT__
#include <math.h>
void encodefN(unsigned char encptr[restrict static N/8],
const _FloatN * restrict xptr);
```

Description

2 `encodefN` 함수는 `*xptr`를 IEC 60559 `binaryN` 인코딩으로 변환하고, 결과 인코딩을 배열 원소당 8비트를 갖는 `N/8` 원소 배열로서 `encptr`이 가리키는 객체에 저장한다. 배열 내 바이트 순서는 implementation-defined이다. 이 함수들은 `*xptr`의 값을 보존하며 어떠한 부동소수점 예외도 발생시키지 않는다. `*xptr`가 non-canonical이면, canonical encoding을 생성할 수도 있고 그렇지 않을 수도 있다.

Returns

3 `encodefN` 함수는 값을 반환하지 않는다.

###### H.11.3.1.2 The `decodefN` functions

Synopsis

```c
#define __STDC_WANT_IEC_60559_TYPES_EXT__
#include <math.h>
void decodefN(_FloatN * restrict xptr,
const unsigned char encptr[restrict static N/8]);
```

Description

2 `decodefN` 함수는 `encptr`이 가리키는 `N/8` 원소 배열을, 배열 원소당 8비트를 갖는 IEC 60559 `binaryN` 인코딩으로 해석한다. 배열 내 바이트 순서는 implementation-defined이다. 이 함수들은 주어진 인코딩을 `_FloatN` 형의 표현으로 변환하고, 그 결과를 `xptr`이 가리키는 객체에 저장한다. 이 함수들은 인코딩된 값을 보존하며 부동소수점 예외를 발생시키지 않는다. 인코딩이 non-canonical이면, canonical representation을 생성할 수도 있고 그렇지 않을 수도 있다.

Returns

3 `decodefN` 함수는 값을 반환하지 않는다.

4 예시는 H.11.3.2.1을 보라.

##### H.11.3.2 Encoding-to-encoding conversion functions

1 구현은 지원되는 IEC 60559 산술 또는 비산술 binary interchange format의 폭에 해당하는 각 `M`, `N`에 대해, `M != N`이면 `fMencfN` 함수를 선언해야 한다. 구현은 지원되는 IEC 60559 산술 또는 비산술 decimal interchange format의 폭에 해당하는 각 `M`, `N`에 대해, `M != N`이면 `dMencdecdN`과 `dMencbindN` 함수를 모두 제공해야 한다.

###### H.11.3.2.1 The `fMencfN` functions

Synopsis

```c
#define __STDC_WANT_IEC_60559_TYPES_EXT__
#include <math.h>
void fMencfN(unsigned char encMptr[restrict static M/8],
const unsigned char encNptr[restrict static N/8]);
```

Description

2 `fMencfN` 함수는 IEC 60559 binary interchange format 사이를 변환한다. 이 함수들은 `encNptr`이 가리키는 `N/8` 원소 배열을 폭 `N`비트의 인코딩으로 해석한다. 그 인코딩을 폭 `M`비트의 인코딩으로 변환하고, 결과 인코딩을 `M/8` 원소 배열로 `encMptr`이 가리키는 객체에 저장한다. 이 변환은 IEC 60559가 지정한 대로 반올림하며 부동소수점 예외를 발생시킨다. 배열 내 바이트 순서는 implementation-defined이다.

Returns

3 이 함수들은 값을 반환하지 않는다.

4 예시: IEC 60559 `binary16` 형식이 비산술 형식으로 지원된다면, `binary16` 형식의 데이터는 다음과 같이 `float` 형으로 변환할 수 있다.

```c
#define __STDC_WANT_IEC_60559_TYPES_EXT__
#include <math.h>
unsigned char b16[2]; // 입력 binary16 datum용
float f; // 결과용
unsigned char b32[4];
_Float32 f32;
// 입력 binary16 datum을 배열 b16에 저장
...
f32encf16(b32, b16);
decodef32(&f32, b32);
f = f32;
...
```

###### H.11.3.2.2 The `dMencdecdN` and `dMencbindN` functions

Synopsis

```c
#define __STDC_WANT_IEC_60559_TYPES_EXT__
#include <math.h>
void dMencdecdN(unsigned char encMptr[restrict static M/8],
const unsigned char encNptr[restrict static N/8]);
void dMencbindN(unsigned char encMptr[restrict static M/8],
const unsigned char encNptr[restrict static N/8]);
```

Description

2 `dMencdecdN`과 `dMencbindN` 함수는 같은 인코딩 방식을 사용하는 IEC 60559 decimal interchange format 사이를 변환한다. `dMencdecdN` 함수는 significand의 decimal encoding에 기반한 인코딩 방식을 사용하는 형식들 사이를 변환한다. `dMencbindN` 함수는 significand의 binary encoding에 기반한 인코딩 방식을 사용하는 형식들 사이를 변환한다. 이 함수들은 `encNptr`이 가리키는 `N/8` 원소 배열을 폭 `N`비트 인코딩으로 해석한다. 이를 폭 `M`비트 인코딩으로 변환하고, 결과 인코딩을 `M/8` 원소 배열로 `encMptr`이 가리키는 객체에 저장한다. 이 변환은 IEC 60559가 지정한 대로 반올림하며 부동소수점 예외를 발생시킨다. 배열 내 바이트 순서는 implementation-defined이다.

Returns

3 이 함수들은 값을 반환하지 않는다.

### H.12 Numeric conversion functions `<stdlib.h>`

1 이 절은 `<stdlib.h>`(7.24.1)의 numeric conversion function 규정을 확장하여, interchange 및 extended floating type에 대한 문자열 변환도 포함한다. floating에서 문자열로의 변환은 `strfromd` 함수와 유사한 함수들로 제공된다. 문자열에서 floating으로의 변환은 `strtod` 함수와 유사한 함수들로 제공된다.

2 이 절은 또한 IEC 60559 interchange format 인코딩과 문자열 사이를 변환하는 함수들도 지정한다.

3 구현이 제공하는 각 interchange 또는 extended floating type에 대해, `<stdlib.h>`는 아래 H.12.1 및 H.12.2에서 지정하는 관련 함수를 선언해야 한다(H.8 참조). 반대로, 구현이 제공하지 않는 그러한 형에 대해서는 `<stdlib.h>`가 관련 함수를 선언해서는 안 된다.

4 구현이 지원하는 각 IEC 60559 산술 또는 비산술 형식에 대해, `<stdlib.h>`는 아래 H.12.3 및 H.12.4에서 지정하는 관련 함수를 선언해야 한다(H.8 참조). 반대로, 구현이 제공하지 않는 그러한 형식에 대해서는 `<stdlib.h>`가 관련 함수를 선언해서는 안 된다.

#### H.12.1 String from floating

1 이 하위절은 7.24.1.3 및 7.24.1.4를 확장하여 interchange 및 extended floating type에 대한 함수도 포함한다. 7.24.1.3의 synopsis에는 다음 프로토타입을 추가한다.

```c
int strfromfN(char * restrict s, size_t n,
const char * restrict format, _FloatN fp);
int strfromfNx(char * restrict s, size_t n,
const char * restrict format, _FloatNx fp);
```

또한 7.24.1.4의 프로토타입은 다음으로 대체하여 포괄한다.

```c
int strfromdN(char * restrict s, size_t n,
const char * restrict format, _DecimalN fp);
int strfromdNx(char * restrict s, size_t n,
const char * restrict format, _DecimalNx fp);
```

2 추가된 함수들의 설명과 반환값은 7.24.1.3 및 7.24.1.4의 것과 유사하다.

#### H.12.2 String to floating

1 이 하위절은 7.24.1.5 및 7.24.1.6을 확장하여 interchange 및 extended floating type에 대한 함수도 포함한다. 7.24.1.5의 synopsis에는 다음 프로토타입을 추가한다.

```c
_FloatN strtofN(const char * restrict nptr,
char ** restrict endptr);
_FloatNx strtofNx(const char * restrict nptr,
char ** restrict endptr);
```

또한 7.24.1.6의 프로토타입은 다음으로 대체하여 포괄한다.

```c
_DecimalN strtodN(const char * restrict nptr,
char ** restrict endptr);
_DecimalNx strtodNx(const char * restrict nptr,
char ** restrict endptr);
```

2 추가된 함수들의 설명과 반환값은 7.24.1.5 및 7.24.1.6의 것과 유사하다.

3 binary floating type과 decimal floating type을 모두 지원하고, 또한 (binary 또는 decimal) 비산술 interchange format도 지원하는 구현에서는, `strtodN` 및 `strtodNx` 함수(따라서 H.12.4.2의 `strtoencdecdN` 및 `strtoencbindN` 함수도)는 hexadecimal floating number 형태의 subject sequence를 받아들여야 한다. 단, digit separator(6.4.4.1)는 제외하며 그 밖에는 subject sequence의 요구사항(7.24.1.6)을 충족해야 한다. 이 경우 decimal 결과는, subject sequence가 최대 `M`개의 유효 hexadecimal digit을 가지면 올바르게 반올림되어야 한다. 여기서 `M = ceil((P - 1)/4) + 1`이며 implementation-defined이고, `P`는 지원되는 binary floating type 및 binary 비산술 형식의 최대 precision이다. hexadecimal 형태의 모든 subject sequence가 정확히 반올림된다면, `M`은 무한대로 간주할 수 있다. subject sequence가 `M`개보다 많은 유효 hexadecimal digit을 가지면, 구현은 먼저 적용 가능한 반올림 방향 모드에 따라 `M`개의 유효 hexadecimal digit으로 반올림하고, 마치 더 넓은 형식에서 변환하는 것처럼 예외를 신호한 뒤, 잘린 hexadecimal 입력의 결과를 최종 결과형으로 다시 올바르게 반올림할 수 있다.

4 예시: IEC 60559 `binary128` 형식이 비산술 형식으로 지원된다면, `binary128` 형식의 데이터는 다음과 같이 `_Decimal128` 형으로 변환할 수 있다.

```c
#define __STDC_WANT_IEC_60559_TYPES_EXT__
#include <stdlib.h>
#define MAXSIZE 41 // 중간 hex string 길이보다 큼
unsigned char b128[16]; // 입력 binary128 datum용
_Decimal128 d128; // 결과용
char s[MAXSIZE];
// 입력 binary128 datum을 배열 b128에 저장
...
strfromencf128(s, MAXSIZE, "%a", b128);
d128 = strtod128(s, NULL);
...
```

서식으로 `"%a"`를 사용하면 binary format의 값을 문자 시퀀스로 정확하게 변환할 수 있다. 그 문자 시퀀스의 값은, 이 하위절 위에서 규정한 대로 `_Decimal128`으로 올바르게 반올림된다. `strfromencf128`의 출력용 배열 `s`는 41보다 클 필요가 없다. 이는 다음 형태 문자열의 최대 길이이기 때문이다.

```text
[+-]0xh.h...hp[+-]d
```

여기서 hexadecimal digit `h`는 최대 29개이고, `d`는 5자리이며, 여기에 널 문자 1자리가 더해진다.

#### H.12.3 String from encoding

1 구현은 지원되는 IEC 60559 산술 또는 비산술 binary interchange format의 폭 `N` 각각에 대해 `strfromencfN` 함수를 선언해야 한다. 구현은 지원되는 IEC 60559 산술 또는 비산술 decimal interchange format의 폭 `N` 각각에 대해 `strfromencdecdN`과 `strfromencbindN` 함수를 모두 선언해야 한다.

##### H.12.3.1 The `strfromencfN` functions

Synopsis

```c
#define __STDC_WANT_IEC_60559_TYPES_EXT__
#include <stdlib.h>
int strfromencfN(char * restrict s, size_t n, const char * restrict format,
const unsigned char encptr[restrict static N/8]);
```

Description

2 `strfromencfN` 함수는 `strfromfN` 함수와 유사하지만, 입력은 `encptr`이 가리키는 `N/8` 원소 배열의 값이며, 이를 IEC 60559 `binaryN` 인코딩으로 해석한다는 점이 다르다. 배열의 바이트 순서는 implementation-defined이다.

Returns

3 `strfromencfN` 함수는 대응하는 `strfromfN` 함수와 같은 값을 반환한다.

##### H.12.3.2 The `strfromencdecdN` and `strfromencbindN` functions

Synopsis

```c
#define __STDC_WANT_IEC_60559_TYPES_EXT__
#include <stdlib.h>
int strfromencdecdN(char * restrict s, size_t n, const char * restrict format,
const unsigned char encptr[restrict static N/8]);
int strfromencbindN(char * restrict s, size_t n, const char * restrict format,
const unsigned char encptr[restrict static N/8]);
```

Description

2 `strfromencdecdN` 함수는 `strfromdN` 함수와 유사하지만, 입력이 `encptr`이 가리키는 `N/8` 원소 배열의 값이며, significand의 decimal encoding에 기반한 부호화 방식의 IEC 60559 `decimalN` 인코딩으로 해석된다는 점이 다르다. `strfromencbindN` 함수는 `strfromdN` 함수와 유사하지만, 입력이 `encptr`이 가리키는 `N/8` 원소 배열의 값이며, significand의 binary encoding에 기반한 부호화 방식의 IEC 60559 `decimalN` 인코딩으로 해석된다는 점이 다르다. 배열의 바이트 순서는 implementation-defined이다.

Returns

3 `strfromencdecdN` 및 `strfromencbindN` 함수는 대응하는 `strfromdN` 함수와 같은 값을 반환한다.

#### H.12.4 String to encoding

1 구현은 지원되는 IEC 60559 산술 또는 비산술 binary interchange format의 폭 `N` 각각에 대해 `strtoencfN` 함수를 선언해야 한다. 구현은 지원되는 IEC 60559 산술 또는 비산술 decimal interchange format의 폭 `N` 각각에 대해 `strtoencdecdN`과 `strtoencbindN` 함수를 모두 선언해야 한다.

##### H.12.4.1 The `strtoencfN` functions

Synopsis

```c
#define __STDC_WANT_IEC_60559_TYPES_EXT__
#include <stdlib.h>
void strtoencfN(unsigned char encptr[restrict static N/8],
const char * restrict nptr, char ** restrict endptr);
```

Description

2 `strtoencfN` 함수는 `strtofN` 함수와 유사하지만, 결과의 IEC 60559 인코딩을 `N/8` 원소 배열로 `encptr`이 가리키는 객체에 저장한다는 점이 다르다. 배열의 바이트 순서는 implementation-defined이다.

Returns

3 이 함수들은 값을 반환하지 않는다.

##### H.12.4.2 The `strtoencdecdN` and `strtoencbindN` functions

Synopsis

```c
#define __STDC_WANT_IEC_60559_TYPES_EXT__
#include <stdlib.h>
void strtoencdecdN(unsigned char encptr[restrict static N/8],
const char * restrict nptr, char ** restrict endptr);
void strtoencbindN(unsigned char encptr[restrict static N/8],
const char * restrict nptr, char ** restrict endptr);
```

Description

2 `strtoencdecdN` 및 `strtoencbindN` 함수는 `strtodN` 함수와 유사하지만, 결과의 IEC 60559 인코딩을 `N/8` 원소 배열로 `encptr`이 가리키는 객체에 저장한다는 점이 다르다. `strtoencdecdN` 함수는 significand의 decimal encoding에 기반한 인코딩을 생성한다. `strtoencbindN` 함수는 significand의 binary encoding에 기반한 인코딩을 생성한다. 배열의 바이트 순서는 implementation-defined이다.

Returns

3 이 함수들은 값을 반환하지 않는다.

### H.13 Type-generic macros `<tgmath.h>`

1 이 절은 `<tgmath.h>`(7.27)의 type-generic macro 규정을 확장하여, standard floating type뿐 아니라 interchange 및 extended floating type에도 적용되도록 한다.

2 type-generic macro의 generic parameter 인수들 중, 어떤 인수의 corresponding real type이 standard floating type 또는 binary floating type이고 다른 인수가 decimal floating type이면 동작은 undefined이다.

3 7.27에서 정수형 인수를 다루는 방식은, 다른 인수가 extended type인 경우까지 확장된다. 정수형 인수는 다음 형을 갖는 것으로 간주된다.

- 어떤 인수라도 decimal extended type이면 `_Decimal64x`
- 그렇지 않고 어떤 인수라도 binary extended type이면 `_Float32x`
- 그렇지 않고 어떤 인수라도 decimal type이면 `_Decimal64`
- 그 밖의 경우 `double`

4 `carg`, `cimag`, `conj`, `cproj`, `creal` 매크로를 standard floating type, binary floating type, complex type, imaginary type 인수와 함께 사용하면 complex function을 호출한다. 이 매크로들을 decimal floating type 인수와 함께 사용하면 동작은 undefined이다.

5 결과를 더 좁은 형으로 반올림하는 함수들에는, 함수 이름에서 접미사를 제거해 얻는 이름의 type-generic macro가 있다. 따라서 `f` 또는 `d` 접두사를 갖는 매크로는 다음과 같다(7.27과 동일).

```text
fadd  fmul  ffma
dadd  dmul  dfma
fsub  fdiv  fsqrt
dsub  ddiv  dsqrt
```

그리고 `fM`, `fMx`, `dM`, `dMx` 접두사를 갖는 매크로는 다음과 같다.

```text
fMadd   fMxmul   dMfma
fMsub   fMxdiv   dMsqrt
fMmul   fMxfma   dMxadd
fMdiv   fMxsqrt  dMxsub
fMfma   dMadd    dMxmul
fMsqrt  dMsub    dMxdiv
fMxadd  dMmul    dMxfma
fMxsub  dMdiv    dMxsqrt
```

모든 인수는 generic이다. 어느 한 인수라도 real이 아니면, 이 매크로를 사용하는 동작은 undefined이다. 아래 규정에서는 `type1 ⊆ type2` 표기를, `type1`의 값들이 `type2`의 값들의 부분집합이거나 같은 경우를 의미하는 것으로 사용한다. 매크로가 호출하는 함수의 generic parameter type `T`는 다음과 같이 결정된다.

- 먼저 generic parameter들에 대한 예비 형 `P`를 구한다. 모든 인수가 정수형이면, 매크로 접두사가 `f`, `d`, `fN`, `fNx`일 때 `P`는 `double`이고, 접두사가 `dN` 또는 `dNx`일 때 `P`는 `_Decimal64`이다. 그렇지 않고 어떤 인수라도 정수형이 아니면, H.4.2의 usual arithmetic conversion 규칙을 사용하여 7.27의 "결과를 더 좁은 형으로 반올림하지 않는" 매크로들에 대한 generic parameter의 corresponding real type 결정 규칙을 적용해 `P`를 얻는다.
- generic parameter 형이 `P`인 corresponding function이 존재하면, `T`는 `P`이다.
- 그렇지 않으면, `T`는 `P`와 매크로 접두사로부터 다음과 같이 결정된다.
- 접두사 `f`의 경우: `P`가 standard 또는 binary floating type이면, `P ⊆ T`를 만족하는 `double` 또는 `long double` 중 첫 번째 standard floating type을 `T`로 한다. 그런 `T`가 없거나 `P`가 decimal floating type이면 동작은 undefined이다.
- 접두사 `d`의 경우: `P`가 standard 또는 binary floating type이면, `P ⊆ long double`일 때 `T`는 `long double`이다. 그렇지 않으면(`P ⊆ long double`이 거짓이거나 `P`가 decimal floating type이면) 동작은 undefined이다.
- 접두사 `fM`의 경우: `P`가 standard 또는 binary floating type이면, `P ⊆ T`를 만족하는 최소 `N > M`에 대한 `_FloatN`이 지원되면 그 형을 `T`로 한다. 그렇지 않으면 `P ⊆ T`를 만족하는 최소 `N >= M`에 대한 `_FloatNx`가 지원되면 그 형을 `T`로 한다. 그런 `_FloatN` 또는 `_FloatNx`가 지원되지 않거나 `P`가 decimal floating type이면 동작은 undefined이다.
- 접두사 `fMx`의 경우: `P`가 standard 또는 binary floating type이면, `P ⊆ T`를 만족하는 최소 `N > M`에 대한 `_FloatNx`가 지원되면 그 형을 `T`로 한다. 그렇지 않으면 `P ⊆ T`를 만족하는 최소 `N > M`에 대한 `_FloatN`이 지원되면 그 형을 `T`로 한다. 그런 `_FloatNx` 또는 `_FloatN`이 지원되지 않거나 `P`가 decimal floating type이면 동작은 undefined이다.
- 접두사 `dM`의 경우: `P`가 decimal floating type이면, `P ⊆ T`를 만족하는 최소 `N > M`에 대한 `_DecimalN`이 지원되면 그 형을 `T`로 한다. 그렇지 않으면 `P ⊆ T`를 만족하는 최소 `N >= M`에 대한 `_DecimalNx`를 `T`로 한다. `P`가 standard 또는 binary floating type이면 동작은 undefined이다.
- 접두사 `dMx`의 경우: `P`가 decimal floating type이면, `P ⊆ T`를 만족하는 최소 `N > M`에 대한 `_DecimalNx`가 지원되면 그 형을 `T`로 한다. 그렇지 않으면 `P ⊆ T`를 만족하는 최소 `N > M`에 대한 `_DecimalN`이 지원되면 그 형을 `T`로 한다. `P`가 standard 또는 binary floating type이면 동작은 undefined이다.

6 예시: 다음 선언이 있다고 하자.

```c
#define __STDC_WANT_IEC_60559_TYPES_EXT__
#include <tgmath.h>
int n;
double d;
long double ld;
double complex dc;
_Float32x f32x;
_Float64 f64;
_Float64x f64x;
_Float128 f128;
_Float64x complex f64xc;
```

그러면 type-generic macro 사용 시 호출되는 함수는 아래 표와 같다. 여기서 `type1 ⊆ type2`는 `type1`의 값이 `type2`의 값의 부분집합이거나 같은 경우를 뜻하고, `type1 ⊂ type2`는 `type1`의 값이 `type2`의 값의 진부분집합인 경우를 뜻한다.

```text
macro use          invokes
cos(f64xc)         ccosf64x
pow(dc, f128)      cpowf128
pow(f64, d)        powf64
pow(d, f32x)       pow, the function, if _Float32x ⊆ double, else powf32x
                   if double ⊆ _Float32x, else undefined
pow(f32, n)        pow, the function
pow(f32x, n)       pow32x
```

결과를 더 좁은 형으로 반올림하는 매크로:

```text
macro use               invokes
fsub(d, ld)             fsubl
dsub(d, f32)            dsubl
fmul(dc, d)             undefined
ddiv(ld, f128)          ddivl if _Float128 ⊆ long double, else undefined
f32add(f64x, f64)       f32addf64x
f32xsqrt(n)             f32xsqrtf64
f32mul(f128, f32x)      f32mulf128 if _Float32x ⊆ _Float128, else f32mulf32x
                        if _Float128 ⊆ _Float32x, else undefined
f32fma(f32x, n, f32x)   f32fmaf32x
f32add(f32, f32)        f32addf64
f32xsqrt(f32)           f32xsqrtf64x, as declaration above shows _Float64x is supported
f64div(f32x, f32x)      f64divf128 if _Float32x ⊆ _Float128, else f64divf64x
```
