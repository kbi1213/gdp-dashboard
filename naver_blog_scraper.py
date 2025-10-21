"""
Naver Blog Scraper
네이버 검색에서 키워드를 입력하여 블로그 영역의 첫 번째 글을 가져오는 스크립트
"""

import requests
from bs4 import BeautifulSoup
from typing import Optional, Dict
import time


class NaverBlogScraper:
    """네이버 블로그 검색 스크래퍼"""

    def __init__(self):
        self.headers = {
            'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36',
            'Accept': 'text/html,application/xhtml+xml,application/xml;q=0.9,image/webp,*/*;q=0.8',
            'Accept-Language': 'ko-KR,ko;q=0.9,en-US;q=0.8,en;q=0.7',
        }

    def search_blog(self, keyword: str, delay: float = 1.0) -> Optional[Dict[str, str]]:
        """
        네이버에서 키워드로 블로그를 검색하고 첫 번째 결과를 반환

        Args:
            keyword: 검색할 키워드
            delay: 요청 간 대기 시간 (초)

        Returns:
            첫 번째 블로그 글 정보를 담은 딕셔너리 (제목, URL, 작성자, 미리보기)
            찾지 못한 경우 None
        """
        try:
            # 네이버 블로그 검색 URL
            search_url = f"https://search.naver.com/search.naver?where=blog&query={keyword}"

            # 요청 전 대기
            time.sleep(delay)

            # 검색 페이지 요청
            response = requests.get(search_url, headers=self.headers, timeout=10)
            response.raise_for_status()

            # HTML 파싱
            soup = BeautifulSoup(response.text, 'lxml')

            # 블로그 검색 결과 찾기
            # 네이버 검색 결과는 여러 형태로 나올 수 있으므로 다양한 셀렉터 시도

            # VIEW 영역의 블로그 검색 결과
            blog_item = soup.select_one('.view_wrap .total_wrap .detail_info')

            if not blog_item:
                # API 형태의 검색 결과 (일반 블로그 리스트)
                blog_item = soup.select_one('.lst_total .total_wrap')

            if not blog_item:
                # 다른 형태의 검색 결과
                blog_item = soup.select_one('.blog_lst .sh_blog_top')

            if not blog_item:
                print(f"블로그 검색 결과를 찾을 수 없습니다. 키워드: {keyword}")
                return None

            # 결과 추출
            result = self._extract_blog_info(blog_item, soup)

            return result

        except requests.exceptions.RequestException as e:
            print(f"검색 요청 중 오류 발생: {e}")
            return None
        except Exception as e:
            print(f"예상치 못한 오류 발생: {e}")
            return None

    def _extract_blog_info(self, blog_item, soup) -> Dict[str, str]:
        """블로그 아이템에서 정보 추출"""
        result = {
            'title': '',
            'url': '',
            'author': '',
            'preview': ''
        }

        # 제목 추출 (여러 셀렉터 시도)
        title_elem = blog_item.select_one('.title_link') or \
                     blog_item.select_one('.total_tit') or \
                     blog_item.select_one('.api_txt_lines.total_tit') or \
                     blog_item.select_one('a.this_text')

        if title_elem:
            result['title'] = title_elem.get_text(strip=True)
            result['url'] = title_elem.get('href', '')

        # 작성자 추출
        author_elem = blog_item.select_one('.name') or \
                      blog_item.select_one('.sub_txt.sub_name') or \
                      blog_item.select_one('.user_info .name')

        if author_elem:
            result['author'] = author_elem.get_text(strip=True)

        # 미리보기 텍스트 추출
        preview_elem = blog_item.select_one('.dsc_link') or \
                       blog_item.select_one('.total_group .dsc') or \
                       blog_item.select_one('.api_txt_lines.dsc_txt_wrap')

        if preview_elem:
            result['preview'] = preview_elem.get_text(strip=True)

        return result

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
        print(f"{result['preview'][:200]}..." if len(result['preview']) > 200 else result['preview'])
        print("="*60 + "\n")


def main():
    """메인 실행 함수"""
    scraper = NaverBlogScraper()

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


if __name__ == "__main__":
    main()
