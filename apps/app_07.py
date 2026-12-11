import datetime
import sys
from datetime import date
from pprint import pprint

# ======================================

# 区切線
line_obj = "=" * 30

# ======================================

# プログラム実行日 YYYY/MM/DD
today_date = date.today()
print(f"{line_obj}\n今日の日付:\n{today_date.strftime('%Y/%m/%d')}")

# ======================================

# 昨日 YYYY/MM/DD
previous_date = datetime.datetime.now() - datetime.timedelta(days=1)
print(f"昨日:\n{previous_date.strftime('%Y/%m/%d')}")

# ======================================


# クラス定義
class Index:
    # <指標> <インプレッション> (投稿記事表示回数を想定)
    imp = "<インプレッション>"
    # <指標> <ページビュー> (投稿記事クリック数を想定)
    pag = "<ページビュー>"

    today = "<当日値>"

    previous = "<前日値>"


# ======================================
# インスタンス生成
index = Index()


# ========================================
# 指標値の入力に関するコード
# ========================================


# 指標値の入力
def get_input_obj():
    try:
        while True:
            print(f"{index.imp} {index.today}を入力してください>")
            today_imp = input(">")
            print(f"{index.imp} {index.previous}を入力してください>")
            previous_imp = input(">")
            print(f"{index.pag} {index.today}を入力してください>")
            today_pag = input(">")
            print(f"{index.pag} {index.previous}を入力してください>")
            previous_pag = input(">")

            if (
                today_imp.isdecimal()
                and previous_imp.isdecimal()
                and today_pag.isdecimal()
                and previous_pag.isdecimal()
            ):
                input_obj = [
                    int(today_imp),
                    int(previous_imp),
                    int(today_pag),
                    int(previous_pag),
                ]
                break

            else:
                print("数値を入力してください.")
                continue

    # 例外処理
    except KeyboardInterrupt:
        sys.exit("入力をやり直してください プログラムを終了します")

    return input_obj


# 前日比 (当日/前日)
def get_ratio(input_obj):
    try:
        # 小数第2位まで表示
        ratio_imp, ratio_pag = (
            round((input_obj[0] / input_obj[1]), 2),
            round((input_obj[2] / input_obj[-1]), 2),
        )

    # 例外処理 <ゼロ除算>
    except ZeroDivisionError:
        sys.exit("0で割ることは出来ません.プログラムを終了します")

    return ratio_imp, ratio_pag


# 差分 (当日-前日)
def get_subtract(input_obj):

    subtract_imp, subtract_pag = (
        input_obj[0] - input_obj[1],
        input_obj[2] - input_obj[-1],
    )

    return subtract_imp, subtract_pag


# 指標集計の関数集約
def get_index():
    input_obj = get_input_obj()
    ratio_imp, ratio_pag = get_ratio(input_obj)
    subtract_imp, subtract_pag = get_subtract(input_obj)
    print(line_obj)
    print(f"{index.imp} <前日比> {ratio_imp} 倍")
    print(f"{index.imp} <前日差分値> {abs(subtract_imp)} 回")
    print(line_obj)
    print(f"{index.pag} <前日比> {ratio_pag} 倍")
    print(f"{index.pag} <前日差分値> {abs(subtract_pag)} 回")
    print(line_obj)


# ========================================
# 指標結果の分析に関するコード
# ========================================

# 分析用語リスト
analysis_list = [
    [
        "倍増",
        "増加",
        "微増",
    ],
    [
        "同値",
        "横ばい",
    ],
    [
        "減少",
        "半減",
        "急落",
    ],
    [
        "見出し・サムネイル・#タグ",
        "投稿日・投稿時間",
        "投稿頻度",
        "人気・急上昇などの集計アルゴリズム",
    ],
]


# 分析用語入力
def get_analysis():
    print("<分析用語リスト>")
    pprint(analysis_list)
    try:
        print(f"{index.imp, index.pag} <指標結果の要因>を記載してください")
        analysis_obj = input(">")

    # 例外処理
    except KeyboardInterrupt:
        sys.exit("入力をやり直してください プログラムを終了します")

    return analysis_obj


# ========================================
# 機能の集約
def main():
    get_index()
    print(f"{line_obj}\n<指標集計完了>\n{line_obj}")
    analysis_obj = get_analysis()
    print(f"{line_obj}\n<主な要因> {index.imp, index.pag}\n{analysis_obj}")
    print(f"{line_obj}\n<集計・分析 すべて完了>\n{line_obj}")


# ========================================
# プログラム実行
main()

# ======================================
# テキストサンプル-1
# ======================================
"""
倍増したのは人気・急上昇などの集計アルゴリズムが考えられる.
急落したのは見出し・サムネイル・#タグのばらつきが考えられる.
"""
