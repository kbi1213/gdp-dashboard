"""테스트 스크립트 - 네이버 블로그 스크래퍼"""

from naver_blog_scraper import NaverBlogScraper


def test_scraper():
    """스크래퍼 테스트"""
    scraper = NaverBlogScraper()

    # 테스트 키워드
    test_keywords = ["Python", "파이썬 프로그래밍"]

    for keyword in test_keywords:
        print(f"\n테스트 키워드: '{keyword}'")
        result = scraper.search_blog(keyword)
        scraper.print_result(result)


if __name__ == "__main__":
    test_scraper()
