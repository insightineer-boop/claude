#!/usr/bin/env python3
"""간단한 인사 프로그램"""


def greet(name: str) -> str:
    """주어진 이름으로 인사 메시지를 반환합니다."""
    return f"안녕하세요, {name}님! 반갑습니다."


def main():
    """메인 함수"""
    names = ["철수", "영희", "민수"]

    for name in names:
        message = greet(name)
        print(message)

    print("\n프로그램을 종료합니다.")


if __name__ == "__main__":
    main()
