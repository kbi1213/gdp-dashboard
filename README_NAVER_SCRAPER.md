# 네이버 블로그 스크래퍼

네이버 검색에서 키워드를 입력하여 블로그 영역의 첫 번째 글을 가져오는 Python 스크래퍼입니다.

## 기능

- 네이버 블로그 검색 결과의 첫 번째 글 정보 추출
- 제목, URL, 작성자, 미리보기 텍스트 수집
- Selenium을 사용하여 동적 콘텐츠 처리

## 필요 패키지

```bash
pip install -r requirements.txt
```

주요 패키지:
- `selenium`: 웹 브라우저 자동화
- `webdriver-manager`: ChromeDriver 자동 설치 및 관리
- `beautifulsoup4`: HTML 파싱 (선택적)
- `requests`: HTTP 요청 (선택적)

## Chrome 브라우저 설치

### Ubuntu/Debian
```bash
wget -q -O - https://dl-ssl.google.com/linux/linux_signing_key.pub | sudo apt-key add -
sudo sh -c 'echo "deb [arch=amd64] http://dl.google.com/linux/chrome/deb/ stable main" >> /etc/apt/sources.list.d/google-chrome.list'
sudo apt-get update
sudo apt-get install -y google-chrome-stable
```

### macOS
```bash
brew install --cask google-chrome
```

### Windows
Chrome을 [공식 사이트](https://www.google.com/chrome/)에서 다운로드하여 설치하세요.

## 사용 방법

### 1. 기본 사용 (대화형 모드)

```bash
python naver_blog_scraper_selenium.py
```

실행 후 검색할 키워드를 입력하세요.

### 2. Python 코드에서 사용

```python
from naver_blog_scraper_selenium import NaverBlogScraperSelenium

# 스크래퍼 인스턴스 생성
scraper = NaverBlogScraperSelenium(headless=True)

try:
    # 블로그 검색
    result = scraper.search_blog("Python 프로그래밍")

    # 결과 출력
    if result:
        print(f"제목: {result['title']}")
        print(f"URL: {result['url']}")
        print(f"작성자: {result['author']}")
        print(f"미리보기: {result['preview'][:100]}...")
    else:
        print("검색 결과를 찾을 수 없습니다.")

finally:
    # 브라우저 종료
    scraper.close()
```

### 3. 테스트 스크립트 실행

```bash
python test_selenium_scraper.py
```

## API 레퍼런스

### NaverBlogScraperSelenium

#### `__init__(headless: bool = True)`

스크래퍼 인스턴스를 생성합니다.

**Parameters:**
- `headless` (bool): 브라우저를 백그라운드에서 실행할지 여부 (기본값: True)

#### `search_blog(keyword: str, wait_time: int = 5) -> Optional[Dict[str, str]]`

네이버에서 키워드로 블로그를 검색하고 첫 번째 결과를 반환합니다.

**Parameters:**
- `keyword` (str): 검색할 키워드
- `wait_time` (int): 페이지 로딩 대기 시간 (초, 기본값: 5)

**Returns:**
- `Dict[str, str]`: 블로그 글 정보 딕셔너리
  - `title`: 글 제목
  - `url`: 글 URL
  - `author`: 작성자
  - `preview`: 미리보기 텍스트
- `None`: 검색 결과를 찾지 못한 경우

#### `close()`

브라우저를 종료합니다. 사용 후 반드시 호출해야 합니다.

#### `print_result(result: Optional[Dict[str, str]])`

검색 결과를 보기 좋게 출력합니다.

**Parameters:**
- `result` (Dict[str, str] | None): 검색 결과 딕셔너리

## 예제

### 예제 1: 여러 키워드 검색

```python
from naver_blog_scraper_selenium import NaverBlogScraperSelenium
import time

keywords = ["Python", "JavaScript", "React"]
scraper = NaverBlogScraperSelenium(headless=True)

try:
    for keyword in keywords:
        print(f"\n검색 중: {keyword}")
        result = scraper.search_blog(keyword)
        scraper.print_result(result)
        time.sleep(2)  # 다음 검색 전 대기
finally:
    scraper.close()
```

### 예제 2: 결과를 JSON으로 저장

```python
from naver_blog_scraper_selenium import NaverBlogScraperSelenium
import json

scraper = NaverBlogScraperSelenium(headless=True)

try:
    result = scraper.search_blog("데이터 분석")

    if result:
        # JSON 파일로 저장
        with open('blog_result.json', 'w', encoding='utf-8') as f:
            json.dump(result, f, ensure_ascii=False, indent=2)
        print("결과가 blog_result.json에 저장되었습니다.")
finally:
    scraper.close()
```

### 예제 3: 결과를 DataFrame으로 변환

```python
from naver_blog_scraper_selenium import NaverBlogScraperSelenium
import pandas as pd

keywords = ["AI", "머신러닝", "딥러닝"]
scraper = NaverBlogScraperSelenium(headless=True)
results = []

try:
    for keyword in keywords:
        result = scraper.search_blog(keyword)
        if result:
            result['keyword'] = keyword
            results.append(result)
finally:
    scraper.close()

# DataFrame 생성
df = pd.DataFrame(results)
print(df)

# CSV로 저장
df.to_csv('blog_results.csv', index=False, encoding='utf-8-sig')
```

## 주의사항

1. **과도한 요청 금지**: 네이버 서버에 부담을 주지 않도록 검색 간 충분한 대기 시간을 두세요.

2. **로봇 배제 표준 준수**: 네이버의 robots.txt를 확인하고 준수하세요.

3. **법적 책임**: 스크래핑한 데이터의 사용은 사용자 책임입니다. 저작권 및 네이버 이용약관을 확인하세요.

4. **구조 변경**: 네이버 페이지 구조가 변경되면 스크래퍼가 작동하지 않을 수 있습니다.

## 문제 해결

### Chrome 바이너리를 찾을 수 없음
Chrome 브라우저가 설치되어 있는지 확인하세요.

### WebDriver 오류
```bash
pip install --upgrade selenium webdriver-manager
```

### 검색 결과를 찾을 수 없음
- 네이버 페이지 구조가 변경되었을 수 있습니다.
- `wait_time` 값을 늘려보세요.
- `headless=False`로 설정하여 브라우저를 직접 확인해보세요.

## 라이선스

이 프로젝트는 교육 및 연구 목적으로 제공됩니다.
