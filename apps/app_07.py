import datetime
import sys
import time
from datetime import date

# 型ヒントの宣言
from typing import Final

# 投稿記事表示回数を想定
IMPRESSION: Final[str] = "<インプレッション>"
# 投稿記事クリック数を想定
PAGE_VIEW: Final[str] = "<ページビュー>"
# 区切線
BORDER_LINE: Final[str] = "=" * 30


# ======================================
# クラス定義
class DATE:
    @staticmethod
    def info():
        TODAY = date.today()
        PREVIOUS = datetime.datetime.now() - datetime.timedelta(days=1)
        print(f"(当日):{TODAY.strftime('%Y/%m/%d')}")
        print(f"(昨日):{PREVIOUS.strftime('%Y/%m/%d')}")


# ========================================
# 指標値の入力に関するコード
# ========================================
# 指標値の入力
def get_input_obj(msg="整数を入力", info="入力をやり直してください."):
    try:
        while True:
            print(f"{IMPRESSION, PAGE_VIEW} <当日値> {msg}してください")
            # 1秒待つ
            time.sleep(1)
            today_obj = input(">")
            print(f"{IMPRESSION, PAGE_VIEW} <前日値> {msg}してください")
            # 1秒待つ
            time.sleep(1)
            previous_obj = input(">")

            if today_obj.isdecimal() and previous_obj.isdecimal():
                today_obj, previous_obj = int(today_obj), int(previous_obj)
                break
            else:
                print(f"再入力してください. {msg}以外が入力されました.")
                continue

    # 例外処理
    except KeyboardInterrupt:
        sys.exit(f"{info}プログラムを終了します")

    return today_obj, previous_obj


# 前日差分の集計
def get_subtract(func, subtract_func):
    today_obj, previous_obj = func()

    # 型ヒント
    result: int = subtract_func(today_obj, previous_obj)

    # スペースで5文字中央寄せ
    print(f"差分値: {result:^5} 回")


# 前日比の集計
def get_ratio(func, ratio_func, info):
    try:
        today_obj, previous_obj = func()

        # 型ヒント
        result: float = ratio_func(today_obj, previous_obj)

        # スペースで5文字中央寄せ
        print(f"前日比: {result:^5} 倍")

    # 例外処理 <ゼロ除算>
    except ZeroDivisionError:
        sys.exit(f"{info} プログラムを終了します")


# ========================================
# 指標結果の分析に関するコード
# ========================================


# 分析用語入力
def get_analysis(msg, sample):
    try:
        print(f"{BORDER_LINE}\n{msg} 記載できます.\n記載例:{sample}\n{BORDER_LINE}")

        result = input(">")
        print(f"<主な要因>\n{result}")

    # 例外処理
    except KeyboardInterrupt:
        sys.exit("入力をやり直してください.プログラムを終了します")


# 分析用語
def get_my_dict(**kwargs):
    for key, value in kwargs.items():
        print(f"<{key}>\n{value}")


# 関数オブジェクト呼び出し
def get_lib_info(func):
    print("分析用語")

    return func(
        プラス="倍増・増加・微増",
        変化なし="同値・横ばい",
        マイナス="減少・半減・急落",
        記事要素="見出し・サムネイル・#タグ・人気・急上昇などの集計アルゴリズム",
        投稿タイミング="投稿日・投稿時間・投稿頻度",
    )


# ========================================
# 指標集計の関数集約
def get_index():
    print(f"{BORDER_LINE}\n<差分値 当日-前日> 集計\n{BORDER_LINE}")
    # 無名関数　前日差分　絶対値表示
    subtract = lambda a, b: abs(a - b)
    get_subtract(get_input_obj, subtract)
    print(f"{BORDER_LINE}\n<前日比 当日/前日> 集計\n{BORDER_LINE}")
    # 無名関数　前日比 小数第2位表示
    ratio = lambda a, b: round(a / b, 2)
    get_ratio(get_input_obj, ratio, info="0で割ることは出来ません.")


# 機能の集約
def main():
    # 実行日・昨日の表示
    DATE.info()

    # 3秒待つ
    time.sleep(3)

    get_index()
    print(f"{BORDER_LINE}\n<指標集計完了>\n{BORDER_LINE}")

    # 3秒待つ
    time.sleep(3)
    get_lib_info(get_my_dict)

    get_analysis(
        msg=f"{IMPRESSION, PAGE_VIEW}の要因について",
        sample="倍増したのは人気・急上昇などの集計アルゴリズムが考えられる.",
    )

    # 3秒待つ
    time.sleep(3)
    print(f"{BORDER_LINE}\n<集計・分析 すべて完了>\n{BORDER_LINE}")


# ========================================
# プログラム実行
main()
