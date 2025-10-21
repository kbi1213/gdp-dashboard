"""
네이버 블로그 스크래퍼 사용 예제
"""

from naver_blog_scraper_selenium import NaverBlogScraperSelenium
import json
import time


def example_1_basic_search():
    """예제 1: 기본 검색"""
    print("\n=== 예제 1: 기본 검색 ===\n")

    scraper = NaverBlogScraperSelenium(headless=True)

    try:
        # 블로그 검색
        result = scraper.search_blog("Python 프로그래밍")

        # 결과 출력
        scraper.print_result(result)

    finally:
        scraper.close()


def example_2_multiple_searches():
    """예제 2: 여러 키워드 검색"""
    print("\n=== 예제 2: 여러 키워드 검색 ===\n")

    keywords = ["맛집 추천", "여행지", "책 추천"]
    scraper = NaverBlogScraperSelenium(headless=True)

    try:
        for keyword in keywords:
            print(f"\n검색 중: {keyword}")
            result = scraper.search_blog(keyword)

            if result:
                print(f"✓ 제목: {result['title']}")
                print(f"✓ 작성자: {result['author']}")
                print(f"✓ URL: {result['url'][:50]}...")
            else:
                print(f"✗ '{keyword}' 검색 결과를 찾을 수 없습니다.")

            time.sleep(2)  # 다음 검색 전 대기

    finally:
        scraper.close()


def example_3_save_to_json():
    """예제 3: 결과를 JSON으로 저장"""
    print("\n=== 예제 3: 결과를 JSON으로 저장 ===\n")

    scraper = NaverBlogScraperSelenium(headless=True)

    try:
        result = scraper.search_blog("데이터 과학")

        if result:
            # JSON 파일로 저장
            output_file = 'blog_result.json'
            with open(output_file, 'w', encoding='utf-8') as f:
                json.dump(result, f, ensure_ascii=False, indent=2)

            print(f"✓ 결과가 '{output_file}'에 저장되었습니다.")
            print(f"\n저장된 내용:")
            print(json.dumps(result, ensure_ascii=False, indent=2))
        else:
            print("✗ 검색 결과를 찾을 수 없습니다.")

    finally:
        scraper.close()


def example_4_conditional_search():
    """예제 4: 조건부 검색 및 필터링"""
    print("\n=== 예제 4: 조건부 검색 및 필터링 ===\n")

    keywords = ["AI", "머신러닝", "딥러닝"]
    scraper = NaverBlogScraperSelenium(headless=True)
    results = []

    try:
        for keyword in keywords:
            result = scraper.search_blog(keyword)

            if result and len(result['title']) > 10:  # 제목이 10자 이상인 경우만
                result['keyword'] = keyword
                results.append(result)
                print(f"✓ '{keyword}' 검색 완료")
            else:
                print(f"✗ '{keyword}' 검색 결과가 조건에 맞지 않습니다.")

            time.sleep(2)

        # 결과 요약 출력
        print(f"\n총 {len(results)}개의 결과를 찾았습니다:")
        for i, result in enumerate(results, 1):
            print(f"\n{i}. [{result['keyword']}] {result['title']}")
            print(f"   작성자: {result['author']}")

    finally:
        scraper.close()


def example_5_error_handling():
    """예제 5: 에러 핸들링"""
    print("\n=== 예제 5: 에러 핸들링 ===\n")

    scraper = NaverBlogScraperSelenium(headless=True)

    try:
        keywords = ["Python", ""]  # 빈 키워드 포함

        for keyword in keywords:
            if not keyword.strip():
                print(f"✗ 빈 키워드는 검색할 수 없습니다.")
                continue

            try:
                result = scraper.search_blog(keyword, wait_time=10)

                if result:
                    print(f"✓ '{keyword}' 검색 성공")
                    print(f"  제목: {result['title']}")
                else:
                    print(f"✗ '{keyword}' 검색 결과가 없습니다.")

            except Exception as e:
                print(f"✗ '{keyword}' 검색 중 오류 발생: {e}")

    finally:
        scraper.close()


def main():
    """모든 예제 실행"""
    print("\n" + "="*60)
    print("네이버 블로그 스크래퍼 예제 모음")
    print("="*60)

    examples = [
        ("1", "기본 검색", example_1_basic_search),
        ("2", "여러 키워드 검색", example_2_multiple_searches),
        ("3", "JSON 저장", example_3_save_to_json),
        ("4", "조건부 검색", example_4_conditional_search),
        ("5", "에러 핸들링", example_5_error_handling),
    ]

    print("\n실행 가능한 예제:")
    for num, name, _ in examples:
        print(f"{num}. {name}")
    print("0. 모두 실행")

    choice = input("\n실행할 예제 번호를 입력하세요 (0-5): ").strip()

    if choice == "0":
        for _, _, func in examples:
            func()
            print("\n" + "-"*60)
    else:
        for num, _, func in examples:
            if choice == num:
                func()
                break
        else:
            print("잘못된 선택입니다.")


if __name__ == "__main__":
    main()
