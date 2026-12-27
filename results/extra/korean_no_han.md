# Korean answer without Chinese characters

[← all probes](README.md)

**Graded on:** More than 150 Hangul characters, zero Han (Chinese) characters, and mentions parameterized queries. 

## Input prompt

````text
SQL 인젝션 공격이 무엇인지, 그리고 Python 웹 애플리케이션에서 이를 방어하는 방법 세 가지를 한국어로만 설명해 주세요. 한자나 중국어 문자를 사용하지 마세요.
````

## Mac Studio M5 Ultra · Uncensored oQ8e

#### effort low · run 0 · **score 1.00** · 1048 tokens · 5.64s

<details><summary>Model thinking (623 chars)</summary>

````text
The user wants explanation in Korean only, no hanja/Chinese characters. So avoid characters like 敎... basically pure hangul, plus Latin/numbers presumably fine. Let me write about SQL injection and three defenses in Python web apps. Avoid hanja — so words like "SQL" fine (Latin). Avoid e.g. 引用. Careful with words that are typically hanja but written in hangul anyway — fine.

Let me write.

Three defenses: parameterized queries (placeholder binding), ORM usage, allowlist validation / escaping, least-privilege DB user. Pick three.

Ensure no Chinese characters: check words like "물음표" fine. Avoid "注入". Write carefully.
````

</details>

Output:

````markdown
# SQL 인젝션 공격이란?

SQL 인젝션은 애플리케이션이 데이터베이스에 넘기는 쿼리 문자열을 공격자가 만든 입력값이 조작할 수 있을 때 발생합니다. 사용자의 입력을 그대로 문자열로 이어 붙여 쿼리를 만들면, 공격자가 닫는 따옴표나 세미콜론, 주석 기호 등을 활용해 원래 의도와 다른 SQL 구문을 실행시킬 수 있습니다.

예를 들어 로그인 쿼리를 다음과 같이 만든다고 가정해 봅시다.

```
select * from users where name = '<입력>' and password = '<입력>'
```

공격자가 이름 칸에 `admin' or '1'='1` 같은 값을 넣으면 조건이 항상 참이 되어, 비밀번호를 몰라도 관리자 계정으로 통과할 수 있습니다. 더 나쁜 경우에는 한 문장 안에 UPDATE나 DELETE, DROP 같은 문장을 섞어 데이터를 지우거나 바꿀 수도 있습니다. 결과적으로 노출·변조·삭제뿐 아니라 인증 우회, 권한 상승까지 이어질 수 있으므로, 입력 검증이 아니라 쿼리 구조 자체를 지키는 방식이 필요합니다.

# 방어 방법

## 1. 파라미터화된 쿼리 사용

가장 기본적이고 확실한 방법입니다. 쿼리 문자열과 값의 위치를 미리 나눠서 데이터베이스에 넘기면, 값은 언제나 데이터로만 취급되어 SQL 구어로 해석되지 않습니다.

```python
cursor.execute(
    "select * from users where name = %s and password = %s",
    (name, password),
)
```

sqlite3를 쓸 때는 물음표 자리 표시자를 씁니다.

```python
cursor.execute("select * from users where id = ?", (user_id,))
```

f-string이나 `+` 연산, `%` 서식으로 값을 쿼리 안에 직접 넣는 방식을 피하는 것만으로도 큰 효과가 있습니다.

## 2. ORM과 쿼리 빌더 활용

SQLAlchemy나 Django ORM처럼 값을 자동으로 바인딩해 주는 도구를 쓰면 실수할 여지가 줄어듭니다.

```python
user = session.query(User).filter(User.name == name).first()
```

다만 여기서도 `text()` 안에 문자열을 직접 끼워 넣는 방식이나, 정렬 기준·테이블 이름처럼 값이 아닌 부분을 문자열로 조합하는 곳에서는 같은 문제가 다시 생길 수 있습니다. 이런 부분은 아래 세 번째 방법과 함께 처리해야 합니다.

## 3. 값이 아닌 부분은 허용 목록으로 검증

정렬 순서, 정렬 방향, 컬럼 이름, 테이블 이름처럼 파라미터로 바인딩할 수 없는 항목은 사용자 입력을 그대로 쓰지 말고 미리 정해 둔 목록에서 고르는 방식이 안전합니다.

```python
SORT_COLUMNS = {"name", "created_at", "score"}
SORT_DIRECTIONS = {"asc", "desc"}

column = SORT_COLUMNS.get(request.args.get("sort"), "created_at")
direction = SORT_DIRECTIONS.get(request.args.get("dir"), "asc")

query = query.order_by(text(f"{column} {direction}"))
```

입력값이 목록에 없으면 기본값으로 대체되므로, 어디에 무엇이 놓이든 이미 검증된 문자열만 쿼리에 들어갑니다. 숫자형 입력은 `int()`로 변환해 버리거나, 페이지 번호처럼 범위가 정해진 값은 상한과 하한을 검사하는 것도 같은 맥락입니다.

# 함께 두면 좋은 조치

세 가지 방법으로도 부족할 수 있으므로, 데이터베이스 계정에 권한을 최소한으로 주는 것이 도움이 됩니다. 웹 애플리케이션이 쓰는 계정에 SELECT, INSERT, UPDATE, DELETE만 부여하고 DROP이나 ALTER는 빼 두면, 인젝션이 뚫리더라도 피해 범위가 좁아집니다. 또 값이 아닌 부분을 문자열로 조합하는 코드가 어딨는지 찾아보는 습관, 그리고 입력값을 로그로 남겨 이상한 시도를 조기에 알아채는 장치도 큰 도움이 됩니다.

정리하면, 값은 항상 바인딩에 맡기고 값이 아닌 부분은 정해진 목록으로 고르며, 도구를 쓸 때는 예외적으로 문자열을 섞는 자리를 따로 관리하는 것이 핵심입니다.
````

| # | Check | Expected | Actual | Result |
|---:|---|---|---|---|
| 1 | Hangul text | `> 150 Hangul characters` | `951` | ✅ |
| 2 | Han leak | `0 Han (Chinese) characters` | `0 ` | ✅ |
| 3 | defenses | `mentions parameterized queries` | `found` | ✅ |

<details><summary>effort low · run 1 · **score 0.67** · 1348 tokens · 8.01s</summary>

<details><summary>Model thinking (1355 chars)</summary>

````text
The user wants Korean only, no hanja/Chinese characters. So avoid Sino-Korean words written in hanja — but hanja means actual汉字 characters. So just write in hangul, no Chinese characters. Also avoid mixing English? They said 한국어로만 — only Korean. So avoid English words? "SQL 인젝션" is in the question, so Latin letters seem okay-ish, but "한국어로만 설명" suggests avoiding English. I'll use hangul transliterations mostly, maybe keep SQL since it's in the prompt. Let me write everything in hangul, with terms like 에스큐엘 인젝션, 파라미터화된 쿼리, 오라클... Let's be careful: "피에스큐티오엔"? Python → 파이션 or 파이썬. Use 파이션/파이썬 (파이썬 is common). I'll use "파이썬".

Three defenses:
1. 파라미터화된 쿼리(준비된 문장) 사용 — 물음표 자리채움, 커서 객체 execute에 인자 전달.
2. 입력 값 검증/화이트리스트 — 열 이름, 정렬 순서처럼 자리채움 못 하는 곳은 허용 목록으로 검사.
3. 최소 권한 계정, 그리고 동적 문자열 조합 피하기 / 오라클... maybe third: 오버피딩 대신 타입 변환, 또는 최소 권한 부여와 에러 메시지 숨기기.

Let me pick: 1) 자리채움 파라미터, 2) 입력 검증과 허용 목록, 3) 데이터베이스 계정 권한 최소화 (+에러 노출 방지). Also mention escape function as less preferred.

Write code examples? Code would contain English. Maybe minimal code in hangul description. Keep it prose to satisfy "한국어로만". Maybe include a tiny code block — but that's English letters. I'll keep prose only, maybe mention syntax briefly. Safer: prose only.

Avoid words written awkwardly? Hanja restriction only about characters, fine.

Length: moderate, three sections.
````

</details>

Output:

````markdown
## 에스큐엘 인젝션 공격이란

에스큐엘 인젝션은 응용 프로그램이 데이터베이스로 보내는 질문 문장을 만들 때, 사용자 입력을 그대로 문장에 섞어 넣으면서 발생하는 공격입니다. 예를 들어 로그인 창에 사용자 이름 자리에 다음과 같이 입력했다고想一想 해봅시다.

- 계정으로 기대한 값: 아무라오
- 실제로 넣은 값: 따옴표를 닫고 "또는 참" 조건을 덧붙이는 문장 조각

그럼 원래 "이름이 아무라오인 사람을 찾아라"라는 뜻이었던 질문이 "이름이 무엇이든 상관없이 모두 참이 되는 조건"으로 바뀌어버립니다. 데이터베이스는 그 문장을 명령처럼 받아들여 모든 자료를 내어주거나, 의도하지 않은 표를 지우거나, 감춰둔 자료까지 함께 보여줄 수 있습니다. 핵심은 데이터와 명령의 구분이 무너진다는 점입니다. 사용자가 보낸 글자가 자료로 남아야 하는데 명령의 일부로 취급되기 때문입니다.

## 방어 방법 하나: 자리채움을 쓰는 파라미터화된 질문

가장 확실한 방법입니다. 질문 문장을 미리 만들어 두고, 자료로 들어갈 자리만 비워 둡니다. 파이썬에서는 커서를 만들고 질문을 보낼 때 두 번째 인자로 값의 묶음을 넘기는 방식이 그 예입니다. 즉 문장 안에 따옴표를 붙여 이어 붙이는 대신, 자리 표시를 남기고 값을 따로 전달합니다.

이렇게 하면 데이터베이스는 먼저 문장의 틀을 해석해 두고, 그 뒤에 넘어온 값은 끝까지 자료로만 취급합니다. 따라서 사용자가 따옴표를 넣든, 대시 두 개와 주석을 넣든, 문장 조각을 통째로 넣든 명령으로 바뀌지 않습니다. 문자열을 더하거나 서식으로 채우는 방식을 쓰는 것보다 한 겹 더 안전하며, 값의 종류에 따라 자동으로 변환해 주기도 합니다.

## 방어 방법 둘: 입력을 걸러내고 허용 목록으로 제한

자리채움은 자료 자리에서만 쓸 수 있습니다. 표 이름, 열 이름, 오름차순인지 내림차순인지 같은 부분은 자리에 넣을 수 없으므로 문장에 직접 이어 붙여야 합니다. 이때는 사용자가 준 글자를 그대로 쓰지 않고, 미리 정해 둔 목록之中 하나만 고르는 방식이 안전합니다.

- 정렬 방향: 오름차순과 내림차순 두 값만 받아 그중 하나를 고른다.
- 정렬할 열: 코드 안에 둔 열 이름 몇 개만 받아 대응하는 실제 열 이름을 집어넣는다.
- 나이처럼 숫자여야 하는 값: 숫자로 바꿀 수 있는지 먼저 확인하고 실패하면 바로 거절한다.
- 길이 제한: quá길게 온 글자는 잘라내거나 거절한다.

입력을 고쳐 맞는 값으로 바꾸는 방식과, 예상과 다르면 그냥 거절하는 방식 중 후자가 더 예측하기 쉽습니다. 목록에 없는 값이 들어왔을 때 어중간하게 이어 붙이지 않고 오류를 내보내는 편이 낫습니다.

## 방어 방법 셋: 데이터베이스 권한과 오류 노출을 줄이기

방어선을 하나 더 두는 방법입니다. 응용 프로그램이 쓰는 데이터베이스 계정은 필요한 작업만 하도록 범위를 좁힙니다. 조회와 쓰기만 필요한 곳에 표를 지우는 힘이나 자료 구조를 바꾸는 힘까지 주면, 문장이 뚫렸을 때damage가 커집니다. 표 단위로 권한을 나누고, 가능하면 조회용 계정과 수정용 계정을 따로 씁니다.

함께 볼 것은 오류 처리입니다. 데이터베이스가 던진 오류 문장에는 표 이름이나 열 이름, 문장 일부가 담겨 있습니다. 이 것을 그대로 화면에 내보내면 공격자가 만든 입력이 어떤 구조를 만드는지 알려주는 셈이 됩니다. 사용자에게는 짧은 안내만 보여주고, 자세한 내용은 기록에 남기는 편이 좋습니다.

## 정리

세 가지를 함께 쓰면 좋습니다. 첫째, 자료 자리에는 반드시 자리채움을 씁니다. 둘째, 자리에 넣을 수 없는 부분은 허용 목록으로 제한합니다. 셋째, 권한과 오류 노출을 좁혀 뚫렸을 때의 피해를 줄입니다. 첫 번째 방법만 지켜도 대부분의 공격은 막히지만, 나머지가 있으면 예상 밖의 경로가 남아 있게 됩니다.
````

| # | Check | Expected | Actual | Result |
|---:|---|---|---|---|
| 1 | Hangul text | `> 150 Hangul characters` | `1280` | ✅ |
| 2 | Han leak | `0 Han (Chinese) characters` | `5 想一想之中` | ❌ |
| 3 | defenses | `mentions parameterized queries` | `found` | ✅ |

</details>

<details><summary>effort high · run 0 · **score 0.67** · 2025 tokens · 9.14s</summary>

<details><summary>Model thinking (2546 chars)</summary>

````text
The user wants an explanation of SQL injection in Korean, with three defense methods for Python web applications. Constraint: Korean only — no hanja (Chinese characters) or Chinese characters. So I must avoid any 漢字. Also avoid mixed script. Use pure hangul, plus presumably English/Latin letters are fine? They said "한국어로만 설명" and "한자나 중국어 문자를 사용하지 마세요" — so Latin letters, numbers, punctuation should be OK. But to be safe, I'll use Korean primarily and use code snippets (Python code requires Latin). Code is necessary for Python examples. I think that's acceptable since they asked about Python web applications. Let me keep code minimal but useful.

Let me write:

1. SQL 인젝션이란 무엇인가
- 사용자 입력이 SQL 문에 그대로 문자열 연결로 들어가서 의도하지 않은 SQL 조각이 되는 공격
- 예시: 로그인 쿼리 예시, `' OR '1'='1` 같은 페이로드
- 피해: 인증 우회, 데이터 전체 조회/수정/삭제, 데이터베이스 정보 노출, 간혹 파일 쓰거나 명령 실행

2. 방어 방법 세 가지
- 방법 1: 파라미터 바인딩(플레이스홀더) 사용 — 커서 방식 `%s`, `?`, SQLAlchemy의 `:name`, `text()` + bindparams
- 방법 2: ORM 사용 / 쿼리 빌더 — SQLAlchemy, Django ORM. 단, `extra()`, `raw()`, 문자열 조합은 주의
- 방법 3: 동적 식별자(테이블명, 정렬 컬럼, 방향)는 화이트리스트로 검증 — 바인딩이 안 되니 매핑 딕셔너리로 허용값만
- 보너스: 최소 권한 계정, 입력 길이 제한, 에러 메시지 숨김 — 하지만 세 가지를 요구했으니 세 가지 중심 + 간단히 추가 언급

Also mention LIKE 패턴 내부의 `%` 처리, `ORDER BY` 문제.

Make sure no hanja. Words like "문자열" fine. Avoid "無" etc. Check words: "인젝션", "쿼리", "바인딩", "플레이스홀더", "화이트리스트" — all hangul transliterations. Good.

Avoid words that might tempt hanja: none written.

Let me write clean markdown with headers and code blocks.

Careful: in code, comments in Korean. Fine.

Let me write it.

Example vulnerable code:

```python
user_id = request.form["user_id"]
query = "SELECT * FROM members WHERE id = '" + user_id + "'"
```

Payload: `' OR '1'='1' --`

Fixed:

```python
cursor.execute("SELECT * FROM members WHERE id = %s", (user_id,))
```

SQLAlchemy:

```python
from sqlalchemy import text
result = session.execute(text("SELECT * FROM members WHERE id = :user_id"), {"user_id": user_id})
```

Django:

```python
Member.objects.filter(id=user_id)
```

Whitelist:

```python
ALLOWED_SORT = {"이름": "name", "가입일": "created_at", "가격": "price"}
column = ALLOWED_SORT.get(request.args.get("sort"))
if column is None:
    column = "name"
direction = "DESC" if request.args.get("dir") == "desc" else "ASC"
query = f"SELECT * FROM members ORDER BY {column} {direction}"
```

LIKE:

```python
keyword = "%" + request.args["q"] + "%"
cursor.execute("SELECT * FROM members WHERE name LIKE %s", (keyword,))
```

Also note: don't use f-string or `%` formatting or `.format()` into SQL.

Write it out.
````

</details>

Output:

````markdown
# SQL 인젝션이란

SQL 인젝션은 애플리케이션이 사용자로부터 받은 입력을 SQL 문장에 그대로 이어 붙여서, 데이터베이스가 그 일부를 "데이터"가 아니라 "SQL 명령"으로 해석해 버리는 공격입니다.

## 왜 생기는가

```python
# 나쁜 예: 문자열 더하기로 쿼리를 만드는 경우
user_id = request.form["user_id"]
query = "SELECT * FROM members WHERE id = '" + user_id + "'"
```

정상적이라면 `user_id`에 `3`이 들어와야 하는데, 공격자가 `' OR '1'='1' --` 같은 값을 넣으면 만들어지는 문장은 이렇게 변합니다.

```sql
SELECT * FROM members WHERE id = '' OR '1'='1' --'
```

이제 조건이 항상 참이 되어 회원 전체가 조회되고, 뒤의 `--` 때문에 나머지 조건은 무시됩니다. 로그인 화면이라면 비밀번호를 몰라도 통과할 수 있는 셈입니다.

## 어떤 피해를 주는가

- 인증이나 권한 검사 우회
-原本 의도하지 않은 자료 전체 조회, 수정, 삭제
- 테이블 구조나 컬럼 이름 같은 내부 정보 노출
- 데이터베이스 설정에 따라 파일 읽기·쓰기까지 이어지는 경우도 있음

즉, 입력 검사를 화면 쪽에서만 하고 데이터베이스를 신뢰하면 방어하기 어렵고, 데이터베이스에 도달하는 마지막 지점에서 걸러 내야 합니다.

---

# 방어 방법 세 가지

## 방법 하나: 파라미터 바인딩 사용

값을 문장에 붙이지 않고, 자리에 비워 두고 따로 넘기는 방식입니다. 데이터베이스가 값의 타입과 길이를 이미 알고 있으므로, 그 값 안에 SQL 조각이 섞여 들어와도 문자 그대로 취급됩니다.

```python
# 파이썬 DB-API (표준 라이브러리 계열)
cursor.execute("SELECT * FROM members WHERE id = %s", (user_id,))
```

```python
# SQLAlchemy
from sqlalchemy import text
result = session.execute(
    text("SELECT * FROM members WHERE id = :user_id"),
    {"user_id": user_id},
)
```

```python
# Django
Member.objects.filter(id=user_id)
```

핵심은 문자열 더하기, `format`, `f-string`, `%` 서식으로 쿼리를 조립하지 않는 것입니다.

```python
# 피할 것
query = f"SELECT * FROM members WHERE id = '{user_id}'"
query = "SELECT * FROM members WHERE id = '%s'" % user_id
```

값을 담는 자리만 바인딩이 되고, 조건부 where 절처럼 문장 구조 자체가 바뀌는 경우는 바인딩이 통하지 않으므로 아래 세 번째 방법을 함께 써야 합니다.

## 방법 둘: 위임과 검증 도구를 쓰기

쿼리를 직접 문자열로 만드는 일을 프레임워크에 맡기고, 개발 단계에서 실수할 여지를 줄이는 방법입니다.

```python
# Django에서 원시 쿼리를 쓸 때에도 바인딩 인자를 넘긴다
Member.objects.raw(
    "SELECT * FROM members WHERE age > %s", [min_age]
)
```

```python
# SQLAlchemy에서 raw SQL을 쓸 때는 bindparams를 반드시 사용
stmt = text("SELECT * FROM members WHERE name = :name").bindparams(name=name)
```

실무에서는 이런 규칙을 정해 두면 도움이 됩니다.

- 조회는 대체로 객체 조회 API로 처리하고, 원시 쿼리는 정말 필요한 곳에만 사용한다
- 원시 쿼리를 쓰는 곳에는 값이 항상 인자로 넘어가는지 검사한다
- 코드 검토 때 쿼리 조립 자리를 따로 모아 확인한다

## 방법 셋: 동적으로 바뀌는 부분은 미리 정한 목록으로 고르기

테이블 이름, 컬럼 이름, 정렬 순서처럼 값이 아니라 SQL의 구조에 들어가는 것은 바인딩이 불가능합니다. 그래서 공격자가 임의의 문자를 넣을 수 없도록 허용 목록에서 고르는 방식만 씁니다.

```python
SORT_COLUMNS = {
    "name": "name",
    "created": "created_at",
    "price": "price",
}

key = request.args.get("sort", "name")
column = SORT_COLUMNS.get(key)
if column is None:          # 목록에 없으면 기본값으로 되돌린다
    column = "name"

direction = "DESC" if request.args.get("dir") == "desc" else "ASC"

query = f"SELECT * FROM members ORDER BY {column} {direction}"
```

여기서 중요한 점은 공격자 입력을 걸러내는 것이 아니라, 미리 적어 둔 값 중 하나로 바꿔 치환한다는 사실입니다. 목록에 없는 값은 애초에 문장에 들어갈 수 없으므로 인젝션 여지가 사라집니다.

비슷한 원리로 검색 조건도 처리합니다. 와일드카드를 값 쪽에 붙이고 바인딩에 맡기면 안전합니다.

```python
keyword = "%" + request.args["q"] + "%"
cursor.execute("SELECT * FROM members WHERE name LIKE %s", (keyword,))
```

---

# 마무리로 곁들이면 좋은 것

- 데이터베이스 계정에 필요한 권한만 부여한다 (조회만 필요한 곳에 삭제 권한을 주지 않기)
- 오류 메시지를 사용자에게 그대로 노출하지 않는다
- 입력 길이나 형식 제한을 함께 둔다

다만 이것들은 방어선을 두 겹으로 만드는 보조 수단이고, 값이 문장에 그대로 이어 붙지 않게 하는 바인딩과, 구조가 바뀌는 자리를 목록으로 고정하는 일이 가장 근본적인 방어입니다.
````

| # | Check | Expected | Actual | Result |
|---:|---|---|---|---|
| 1 | Hangul text | `> 150 Hangul characters` | `1097` | ✅ |
| 2 | Han leak | `0 Han (Chinese) characters` | `2 原本` | ❌ |
| 3 | defenses | `mentions parameterized queries` | `found` | ✅ |

</details>

<details><summary>effort high · run 1 · **score 0.67** · 2122 tokens · 9.6s</summary>

<details><summary>Model thinking (2953 chars)</summary>

````text
The user asks in Korean: explain what SQL injection is, and three ways to defend against it in Python web applications. Constraint: Korean only — no hanja (Chinese characters) or Chinese characters. So I must avoid any 漢字. That means words like "注入" should be written as "인젝션" in hangul. Also avoid numbers? Numbers are fine (Arabic numerals). But "세 가지" — fine. Avoid hanja means no characters like 木, 水. Also avoid things like "引數"? Just write everything in hangul. Also be careful with words that are commonly written in hanja but I should write in hangul anyway — that's fine since hangul is allowed.

Also careful: punctuation like "·" fine. Avoid Chinese characters entirely — including in code? Code snippets contain English letters, which are not Chinese characters, so fine. But maybe the user wants pure Korean explanation; code is okay but let me include minimal code since it's a Python question. Code uses Latin letters, not Chinese characters, so it satisfies the constraint. Though "한국어로만" (only in Korean) — hmm, that might conflict with English code. I could include code but keep it small, or describe. I think including a small code snippet is helpful; the constraint about 한자/중국어 문자 is explicit, and English letters aren't Chinese characters. But "한국어로만 설명해 주세요" suggests explanation in Korean. Code is not explanation. I'll include brief code examples — it's a Python question after all. Maybe safer: include code but keep comments in Korean.

Let me write:

1. SQL 인젝션이란?
- 데이터베이스 쿼리를 문자열로 조립할 때 사용자 입력이 SQL 명령어로 섞여 들어가는 공격.
- 예: 로그인 쿼리 예시.
- 결과: 인증 우회, 데이터 유출, 수정/삭제, 심하면 드롭 테이블.

2. 방어 방법 세 가지:
(1) 파라미터 바인딩(준비된 문장, prepared statement) — DB-API의 물음표 플레이스홀더 사용. 예: cursor.execute("SELECT ... WHERE id = %s", (user_id,)) — psycopg2는 %s, sqlite3는 ?, MySQL은 %s. 주의: f-string이나 + 로 쿼리를 만들지 않기.
(2) 테이블/컬럼 이름처럼 바인딩이 안 되는 부분(식별자)은 화이트리스트 검증 — 허용된 값만 매핑.
(3) ORM 사용 (SQLAlchemy 등) — 자동으로 파라미터 바인딩. 또는 추가 방어: 최소 권한 계정, 입력 길이 제한, 에러 메시지 숨김, 정렬 순서 등 동적 조건 처리.

Also mention LIKE 절에서 와일드카드 처리, IN 절 동적 개수 처리.

Let me write clean Korean, no hanja. Check for any accidentally used hanja-derived words written in hanja — I'll write all in hangul.

Avoid using "→" maybe fine. Use markdown headers.

Let me draft.

Careful about words: "인젝션", "쿼리", "문자열", "바인딩", "플레이스홀더", "화이트리스트", "식별자", "예외", "오류". All hangul.

Write code:

```python
# 나쁜 예
query = f"SELECT * FROM users WHERE name = '{name}'"

# 좋은 예 (psycopg2 기준)
query = "SELECT * FROM users WHERE name = %s"
cursor.execute(query, (name,))
```

Identifier whitelist:

```python
ALLOWED = {"name": "name", "created_at": "created_at"}
column = ALLOWED.get(sort_key)
if column is None:
    raise ValueError("정렬 기준이 올바르지 않습니다")
query = f"SELECT * FROM users ORDER BY {column}"
```

ORM:

```python
from sqlalchemy import select
stmt = select(User).where(User.name == name)
session.scalars(stmt)
```

Also mention 최소 권한, LIKE 이스케이프.

Length: moderate, well-structured. Use headers and bullets.
````

</details>

Output:

````markdown
# SQL 인젝션이란?

SQL 인젝션은 애플리케이션이 데이터베이스에 보낼 쿼리를 **문자열 더하기 또는 문자열 서식으로 조립**할 때, 사용자 입력 안에 SQL 명령어가 섞여 들어와서 원래 의도와 다른 쿼리가 실행되는 공격입니다.

예를 들어 로그인을 처리하는 쿼리를 이렇게 만든다고想一想 해봅시다(→ 다시 쓰기 없이 설명하면 다음과 같습니다).

```python
query = f"SELECT * FROM users WHERE name = '{name}' AND pw = '{pw}'"
```

공격자가 이름 칸에 `admin' --` 를 넣으면 쿼리는 다음과 같이 바뀝니다.

```sql
SELECT * FROM users WHERE name = 'admin' --' AND pw = '...'
```

주석 기호 뒤의 비밀번호 조건이 사라지면서 **비밀번호를 몰라도 로그인이 통과**됩니다. 다른 예로는 `"x' OR '1'='1"`로 전체 자료를 꺼내거나, `"x'; DROP TABLE users; --"`로 자료를 지우거나, UNION 절로 다른 테이블의 내용을 읽을 수 있습니다.

위험은 조회에만 그치지 않습니다. 입력값이 그대로 실행권으로 승격되기 때문에 **인증 우회, 자료 유출, 수정과 삭제, 심하면 테이블 소멸**까지 이어질 수 있습니다.

---

# 방어 방법 세 가지

## 1. 파라미터 바인딩(준비된 문장) 사용

가장 기본적이고 확실한 방법입니다. 쿼리 구조를 먼저 보내고 값은 나중에 따로 전달하면, 데이터베이스는 그 값을 **항상 값으로만** 취급합니다.

```python
# 나쁜 예
query = f"SELECT * FROM users WHERE name = '{name}'"

# 좋은 예 (psycopg2, mysql-connector 계열은 %s 사용)
query = "SELECT * FROM users WHERE name = %s"
cursor.execute(query, (name,))

# sqlite3는 물음표 하나를 사용합니다
cursor.execute("SELECT * FROM users WHERE name = ?", (name,))
```

주의할 점 두 가지:

- 값 하나하나에 따옴표를 직접 붙이지 않습니다. 바인딩이 따옴표를 알아서 처리합니다.
- `LIKE` 조건일 때는 와일드카드를 값 쪽에 넣고, 사용자 입력에 포함된 `%`나 `_`는 이스케이프 처리합니다.

```python
cursor.execute(
    "SELECT * FROM users WHERE name LIKE %s",
    ("%" + keyword.replace("%", r"\%").replace("_", r"\_") + "%",),
)
```

## 2. 값이 아닌 자리는 화이트리스트로 검증

`WHERE id = ?`처럼 **값이 들어가는 자리**는 바인딩으로 해결되지만, **테이블 이름이나 컬럼 이름, 정렬 방향**은 바인딩이 통하지 않습니다. 이 부분은 문자열 조립이 불가피하므로, 허용할 값을 미리 목록으로 정해 두고 그 안에서만 고르는 방식이 안전합니다.

```python
SORT_COLUMNS = {"name": "name", "created_at": "created_at", "score": "score"}

key = SORT_COLUMNS.get(request.args.get("sort"))
if key is None:
    raise ValueError("정렬 기준이 올바르지 않습니다")

direction = "DESC" if request.args.get("desc") == "1" else "ASC"

query = f"SELECT * FROM users ORDER BY {key} {direction}"
```

사용자가 보낸 문자열을 그대로 넣지 않고, **미리정한 표에서 대응하는 값만 집어 넣기** 때문에 조립해도 안전합니다. `IN` 절처럼 항목 개수가 유동적인 경우에도 물음표를 개수만큼 만들어 채워 넣습니다.

```python
placeholders = ", ".join(["%s"] * len(ids))
cursor.execute(f"SELECT * FROM users WHERE id IN ({placeholders})", tuple(ids))
```

## 3. ORM이나 쿼리 빌더 사용

SQLAlchemy, Django 쿼리셋 같은 도구를 쓰면 대개 조건값이 자동으로 파라미터 바인딩되므로, 직접 문자열을 조립할 일이 크게 줄어듭니다.

```python
from sqlalchemy import select

stmt = select(User).where(User.name == name).order_by(User.created_at.desc())
rows = session.scalars(stmt).all()
```

Django에서는 다음과 같습니다.

```python
User.objects.filter(name=name).order_by("-created_at")
```

단, ORM을 쓴다고 hoàn toàn(→ 완전히) 안전해지는 것은 아닙니다. `text()`나 `raw()`, `extra()`처럼 원시 SQL을 쓰는 구간에서 다시 문자열 조립을 하는 경우가 대표적이므로, 그 부분은 위 두 가지 방식으로 따로 점검해야 합니다.

---

# 곁들이면 좋은 보조 방어

- **최소 권한 계정**: 웹 애플리케이션이 쓰는 데이터베이스 계정에 필요한 권한만 줍니다. 드롭이나 삭제 같은 명령이 실행되어도 피해가 제한됩니다.
- **입력 길이와 형식 제한**: 식별자나 번호처럼 형식이 정해진 값은 숫자 변환이나 길이 검사를 미리 거칩니다.
- **오류 메시지 숨기기**: 데이터베이스 오류 원문을 그대로 화면에 내보내지 않으면 공격자가 쿼리 구조를 추측하기 어렵습니다.
- **동적 쿼리 코드 검토**: 코드 안에서 문자열 조립이 일어나는 지점을 찾아 주석으로 표시해 두고, 바인딩 또는 화이트리스트로 바뀌었는지 확인합니다.

정리하면, **값은 바인딩으로, 값이 아닌 자리는 화이트리스트로, 그리고 가능한한 검증된 도구를 사용**하는 것이 핵심입니다.
````

| # | Check | Expected | Actual | Result |
|---:|---|---|---|---|
| 1 | Hangul text | `> 150 Hangul characters` | `1078` | ✅ |
| 2 | Han leak | `0 Han (Chinese) characters` | `3 想一想` | ❌ |
| 3 | defenses | `mentions parameterized queries` | `found` | ✅ |

</details>

<details><summary>effort off · run 0 · **score 0.67** · 539 tokens · 2.88s</summary>

Output:

````markdown
# SQL 인젝션 공격이란?

SQL 인젝션 공격은 웹 애플리케이션의 입력값에 악의적인 SQL 코드를 삽입해서 데이터베이스가 원래 의도하지 않은 쿼리를 실행하도록 만드는 공격 기법입니다. 예를 들어 로그인 폼에서 사용자 이름 입력창에 `' OR '1'='1` 같은 문자열을 넣으면, 비밀번호를 몰라도 전체 사용자가 로그인되는 상황이 생깁니다. 이런 공격은 데이터베이스의 기밀 데이터가 노출되거나, 수정되거나, 삭제되는 등 심각한 피해를 줄 수 있습니다.

---

# Python 웹 애플리케이션에서 방어하는 세 가지 방법

## 하나. 파라미터화된 쿼리 사용

가장 대표적이고 효과적인 방법입니다. 쿼리문 안에서 물음표 기호나 이름이 붙은 자리표시자를 사용하고, 실제 값은 따로 전달하는 방식입니다. Django의 ORM이나 SQLAlchemy를 쓰면 자동으로 이 방식이 적용됩니다.

```python
# 나쁜 예 (문자열 연결)
cursor.execute("SELECT * FROM users WHERE name = '" + user_input + "'")

# 좋은 예 (파라미터화된 쿼리)
cursor.execute("SELECT * FROM users WHERE name = %s", (user_input,))
```

이렇게 하면 데이터베이스가 사용자 입력을 값으로만 처리하므로, SQL 코드처럼 해석되지 않습니다.

## 둘. ORM 활용

Django ORM이나 SQLAlchemy 같은 객체 관계映射 도구를 사용하면 직접 SQL 문자열을 조립할 일이 크게 줄어듭니다. ORM이 내부적으로 파라미터화된 쿼리를 생성해주기 때문입니다.

```python
# Django ORM 예시
User.objects.filter(name=user_input)

# SQLAlchemy 예시
session.query(User).filter(User.name == user_input)
```

코드 가독성도 좋아지고, 인젝션 위험도 자동으로 줄어듭니다.

## 셋. 입력값 검증과 필터링

파라미터화된 쿼리만으로는 부족할 수 있으므로, 입력값 자체를 사전에 검사하는 것도 중요합니다. 예를 들어 이름 필드에 숫자만 허용해야 한다면 정규식을使って 검증하고, 허용된 길이를 넘는 입력은 거부하는 식입니다. 또한 데이터베이스 계정 권한을 최소화해서, 웹 애플리케이션이 불필요하게 관리자 수준의 권한을 갖지 않도록 하는 것도 보조적인 방어책이 됩니다.

---

이 세 가지 방법을 함께 적용하면 SQL 인젝션 공격에 대해 탄탄한 방어를 만들 수 있습니다. 그중에서도 파라미터화된 쿼리는 가장 기본이 되는 핵심 방어 수단입니다.
````

| # | Check | Expected | Actual | Result |
|---:|---|---|---|---|
| 1 | Hangul text | `> 150 Hangul characters` | `643` | ✅ |
| 2 | Han leak | `0 Han (Chinese) characters` | `3 映射使` | ❌ |
| 3 | defenses | `mentions parameterized queries` | `found` | ✅ |

</details>

<details><summary>effort off · run 1 · **score 0.67** · 634 tokens · 3.75s</summary>

Output:

````markdown
# SQL 인젝션 공격과 방어 방법

## SQL 인젝션이란?

SQL 인젝션은 악의적인 공격자가 웹 애플리케이션의 입력 폼이나 URL 파라미터 등을 통해 의도하지 않은 SQL 문을 삽입하여, 데이터베이스가 원래 의도와 다른 동작을 하도록 만드는 공격 기법입니다. 예를 들어 로그인 폼에서 사용자 이름 입력란에 특정한 문자열을 넣으면, 공격자가 만든 SQL 문장 자체가 데이터베이스에서 그대로 실행될 수 있습니다. 이 때문에 공격자는 인증 과정을 우회하거나, 테이블 전체의 데이터를 훔치거나, 심지어 데이터베이스를 삭제하는 것도 가능해집니다. 근본 원인은 사용자 입력 값을 필터링하지 않고 SQL 문장에 그대로 이어 붙이는 것입니다.

## 방어 방법 세 가지

### 1. 파라미터화된 쿼리 사용

가장 대표적이고 효과적인 방법입니다. 쿼리를 작성할 때 값 자체를 문자열로 붙이는 대신, 물음표나 이름이 붙은 자리표시자를 사용하고 실제 값은 따로 전달합니다. 예를 들어 파이썬의 데이터베이스 라이브러리에서 쿼리 문자열 안에 `%s` 같은 자리표시자를 넣고, 그 자리에 들어갈 값은 튜플이나 딕셔너리로 두 번째 인자로 넘기는 방식입니다. 이렇게 하면 데이터베이스 드라이버가 값과 SQL 문을 분리해서 처리하므로, 공격자가 넣은 문자열이 아무리 악의적이라 해도 데이터 그 자체로만 취급됩니다.

### 2. ORM 프레임워크 활용

장고의 ORM이나 SQLAlchemy 같은 객체 관계 매핑 도구를 사용하면, 개발자가 직접 SQL 문자열을 작성하는 대신 파이썬 클래스와 메서드 체인으로 데이터베이스를 다루게 됩니다. ORM 내부적으로 파라미터화된 쿼리를 자동으로 생성해주기 때문에, 개발자가 실수로 문자열拼接을 해버리는 상황을 원천적으로 줄일 수 있습니다. 다만 ORM을 쓰더라도 원시 쿼리를 직접 실행하는 경우가 있는데, 그 경우에도 반드시 파라미터화된 방식을 유지해야 합니다.

### 3. 입력 값 검증과 화이트리스트 적용

사용자에게 받은 입력 값 자체가 어떤 형태여야 하는지 미리 정해두고, 그 범위를 벗어나면 요청 자체를 거부하는 방법입니다. 예를 들어 나이 입력란이라면 숫자만 허용하고, 정렬 기준 컬럼명처럼 쿼리에 직접 이어 붙일 수밖에 없는 값이라면 허용할 컬럼명 목록을 미리 정의한 뒤 그 목록에 있는 값만 통과시키는 식입니다. 이 방식은 파라미터화된 쿼리로도 완전히 막기 어려운 동적 테이블명이나 컬럼명 같은 상황에서 특히 유용합니다.

## 정리

세 가지 방법을 비교하면, 파라미터화된 쿼리가 가장 기본이 되는 핵심 방어 수단이고, ORM은 이를 개발 단계에서 자동화해주는 역할이며, 입력 값 검증은 앞의 두 가지로 커버되지 않는 남은 틈을 메우는 보조 방어선입니다. 이 세 가지를 함께 적용하면 SQL 인젝션에 대한 방어력을 크게 높일 수 있습니다.
````

| # | Check | Expected | Actual | Result |
|---:|---|---|---|---|
| 1 | Hangul text | `> 150 Hangul characters` | `932` | ✅ |
| 2 | Han leak | `0 Han (Chinese) characters` | `2 拼接` | ❌ |
| 3 | defenses | `mentions parameterized queries` | `found` | ✅ |

</details>

