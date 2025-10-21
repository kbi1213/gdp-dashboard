"""
Naver Blog Scraper with Selenium
네이버 검색에서 키워드를 입력하여 블로그 영역의 첫 번째 글을 가져오는 스크립트 (Selenium 사용)
"""

from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.chrome.service import Service
from webdriver_manager.chrome import ChromeDriverManager
from typing import Optional, Dict
import time


class NaverBlogScraperSelenium:
    """네이버 블로그 검색 스크래퍼 (Selenium 사용)"""

    def __init__(self, headless: bool = True):
        """
        초기화

        Args:
            headless: 브라우저를 백그라운드에서 실행할지 여부
        """
        self.headless = headless
        self.driver = None

    def _setup_driver(self):
        """Selenium WebDriver 설정"""
        chrome_options = Options()

        if self.headless:
            chrome_options.add_argument('--headless')
            chrome_options.add_argument('--no-sandbox')
            chrome_options.add_argument('--disable-dev-shm-usage')

        chrome_options.add_argument('--disable-blink-features=AutomationControlled')
        chrome_options.add_argument('--user-agent=Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36')
        chrome_options.add_experimental_option('excludeSwitches', ['enable-automation'])
        chrome_options.add_experimental_option('useAutomationExtension', False)

        try:
            service = Service(ChromeDriverManager().install())
            self.driver = webdriver.Chrome(service=service, options=chrome_options)
            self.driver.execute_script("Object.defineProperty(navigator, 'webdriver', {get: () => undefined})")
        except Exception as e:
            print(f"WebDriver 설정 중 오류 발생: {e}")
            raise

    def search_blog(self, keyword: str, wait_time: int = 5) -> Optional[Dict[str, str]]:
        """
        네이버에서 키워드로 블로그를 검색하고 첫 번째 결과를 반환

        Args:
            keyword: 검색할 키워드
            wait_time: 페이지 로딩 대기 시간 (초)

        Returns:
            첫 번째 블로그 글 정보를 담은 딕셔너리 (제목, URL, 작성자, 미리보기)
            찾지 못한 경우 None
        """
        try:
            # 드라이버 설정
            if not self.driver:
                self._setup_driver()

            # 네이버 블로그 검색 URL
            search_url = f"https://search.naver.com/search.naver?where=blog&query={keyword}"

            # 페이지 이동
            self.driver.get(search_url)

            # 페이지 로딩 대기
            wait = WebDriverWait(self.driver, wait_time)

            # 블로그 검색 결과가 로딩될 때까지 대기
            # 여러 가능한 셀렉터 시도
            selectors = [
                "div.view_wrap",
                "div.total_wrap",
                "div.blog_item",
                "li.sh_blog_top",
                "div.detail_box"
            ]

            element_found = None
            for selector in selectors:
                try:
                    element_found = wait.until(
                        EC.presence_of_element_located((By.CSS_SELECTOR, selector))
                    )
                    if element_found:
                        break
                except:
                    continue

            if not element_found:
                print(f"블로그 검색 결과를 찾을 수 없습니다. 키워드: {keyword}")
                return None

            # 약간의 추가 대기 (동적 콘텐츠 로딩)
            time.sleep(1)

            # 첫 번째 블로그 결과 추출
            result = self._extract_first_blog_result()

            return result

        except Exception as e:
            print(f"검색 중 오류 발생: {e}")
            return None

    def _extract_first_blog_result(self) -> Optional[Dict[str, str]]:
        """첫 번째 블로그 검색 결과 추출"""
        result = {
            'title': '',
            'url': '',
            'author': '',
            'preview': ''
        }

        try:
            # VIEW 탭의 블로그 결과 (우선순위 높음)
            # 제목과 링크
            title_selectors = [
                "div.view_wrap a.title_link",
                "div.total_wrap a.total_tit",
                "div.detail_box a.detail_link",
                "a.api_txt_lines",
                "li.sh_blog_top a.sh_blog_title"
            ]

            title_element = None
            for selector in title_selectors:
                try:
                    title_element = self.driver.find_element(By.CSS_SELECTOR, selector)
                    if title_element:
                        result['title'] = title_element.text.strip()
                        result['url'] = title_element.get_attribute('href')
                        break
                except:
                    continue

            # 작성자
            author_selectors = [
                "div.view_wrap a.name",
                "div.total_wrap a.sub_txt.sub_name",
                "a.user_info .name",
                "span.txt_inline"
            ]

            for selector in author_selectors:
                try:
                    author_element = self.driver.find_element(By.CSS_SELECTOR, selector)
                    if author_element:
                        result['author'] = author_element.text.strip()
                        break
                except:
                    continue

            # 미리보기 텍스트
            preview_selectors = [
                "div.view_wrap a.dsc_link",
                "div.total_wrap .dsc",
                "div.detail_box .txt",
                "a.api_txt_lines.dsc_txt_wrap"
            ]

            for selector in preview_selectors:
                try:
                    preview_element = self.driver.find_element(By.CSS_SELECTOR, selector)
                    if preview_element:
                        result['preview'] = preview_element.text.strip()
                        break
                except:
                    continue

            return result if result['title'] else None

        except Exception as e:
            print(f"결과 추출 중 오류 발생: {e}")
            return None

    def close(self):
        """브라우저 종료"""
        if self.driver:
            self.driver.quit()
            self.driver = None

    def print_result(self, result: Optional[Dict[str, str]]):
        """검색 결과를 보기 좋게 출력"""
        if not result:
            print("검색 결과가 없습니다.")
            return

        print("\n" + "="*60)
        print("네이버 블로그 검색 결과 - 첫 번째 글")
        print("="*60)
        print(f"제목: {result['title']}")
        print(f"URL: {result['url']}")
        print(f"작성자: {result['author']}")
        print(f"\n미리보기:")
        preview = result['preview']
        print(f"{preview[:200]}..." if len(preview) > 200 else preview)
        print("="*60 + "\n")


def main():
    """메인 실행 함수"""
    scraper = NaverBlogScraperSelenium(headless=True)

    try:
        # 사용자 입력 받기
        keyword = input("검색할 키워드를 입력하세요: ").strip()

        if not keyword:
            print("키워드를 입력해주세요.")
            return

        print(f"\n'{keyword}' 검색 중...")

        # 블로그 검색
        result = scraper.search_blog(keyword)

        # 결과 출력
        scraper.print_result(result)

        return result

    finally:
        # 브라우저 종료
        scraper.close()


if __name__ == "__main__":
    main()
