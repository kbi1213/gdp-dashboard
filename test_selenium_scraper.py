"""테스트 스크립트 - 네이버 블로그 스크래퍼 (Selenium)"""

from naver_blog_scraper_selenium import NaverBlogScraperSelenium


def test_scraper():
    """스크래퍼 테스트"""
    scraper = NaverBlogScraperSelenium(headless=True)

    try:
        # 테스트 키워드
        test_keywords = ["Python 프로그래밍", "맛집"]

        for keyword in test_keywords:
            print(f"\n{'='*60}")
            print(f"테스트 키워드: '{keyword}'")
            print(f"{'='*60}")

            result = scraper.search_blog(keyword)
            scraper.print_result(result)

            print("\n대기 중...\n")
            import time
            time.sleep(2)  # 다음 검색 전 대기

    finally:
        # 브라우저 종료
        scraper.close()


if __name__ == "__main__":
    test_scraper()
