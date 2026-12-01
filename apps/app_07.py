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

# <指標> <インプレッション> (投稿記事表示回数を想定)
imp = "<インプレッション>"
# <指標> <ページビュー> (投稿記事クリック数を想定)
pag = "<ページビュー>"

# ======================================

# ========================================
# 指標値の入力に関するコード
# ========================================


# 指標値の入力
def get_input_obj(index):
    try:
        while True:
            print(f"{index} <当日値>を入力してください>")
            today_index = input(">")
            print(f"{index} <前日値>を入力してください>")
            previous_index = input(">")
            if today_index.isdecimal() and previous_index.isdecimal():
                today_index, previous_index = int(today_index), int(previous_index)
                break
            else:
                print("数値を入力してください.")
                continue

    # 例外処理
    except KeyboardInterrupt:
        sys.exit("入力をやり直してください プログラムを終了します")

    return today_index, previous_index


# 前日比 (当日/前日)
def get_ratio(today_index, previous_index):
    try:
        # 小数第2位まで表示
        ratio_obj = round((today_index / previous_index), 2)

    # 例外処理 <ゼロ除算>
    except ZeroDivisionError:
        sys.exit("0で割ることは出来ません.プログラムを終了します")

    return ratio_obj


# 差分 (当日-前日)
def get_subtract(today_index, previous_index):
    subtract_obj = today_index - previous_index

    if subtract_obj >= 1:
        print("<差分はプラス.>")
    elif subtract_obj == 0:
        print("<差分は同値で変化なし>")
    elif subtract_obj <= -1:
        print("<差分はマイナス>")

    return subtract_obj


# インプレッション集計
def get_imp(today_index, previous_index):
    ratio_obj = get_ratio(today_index, previous_index)
    print(f"{line_obj}\n{imp} <前日比> {ratio_obj} 倍")
    print(line_obj)
    subtract_obj = get_subtract(today_index, previous_index)
    print(f"{imp} <前日差分値> {abs(subtract_obj)} 回")


# ページビュー集計
def get_pag(today_index, previous_index):
    ratio_obj = get_ratio(today_index, previous_index)
    print(f"{line_obj}\n{pag} <前日比> {ratio_obj} 倍")
    print(line_obj)
    subtract_obj = get_subtract(today_index, previous_index)
    print(f"{pag} <前日差分値> {abs(subtract_obj)} 回")


# 指標集計の関数集約
def get_index():
    today_index, previous_index = get_input_obj(imp)
    get_imp(today_index, previous_index)
    print(line_obj)
    today_index, previous_index = get_input_obj(pag)
    get_pag(today_index, previous_index)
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
        print(f"{imp, pag} <指標結果の要因>を記載してください")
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
    print(f"{line_obj}\n<主な要因> {imp, pag}\n{analysis_obj}")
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
