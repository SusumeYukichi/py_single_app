import sys
from datetime import date
from pathlib import Path
from pprint import pprint

# ======================================

"""
<実行コマンド>
python3 app_06.py day_task.txt
<詳細>
<実行プログラム>:app_06.py
<出力ファイル名指定>:day_task.txt
"""

# ======================================

# 区切線
line_obj = "=" * 30

# ======================================

# プログラム実行日 YYYY/MM/DD
date_obj = date.today()
print(f"{line_obj}\n今日の日付:\n{date_obj.strftime('%Y/%m/%d')}\n{line_obj}")

# ======================================

# Pythonライブラリ一覧
lib_list = [
    [
        "クリップボード:pyperclip",
    ],
    [
        "検索・置換:re",
    ],
    [
        "フォルダ:pathlib・os",
    ],
    [
        "コマンド:sys",
    ],
    [
        "URL:webbrowser",
    ],
    [
        "日時:datetime",
    ],
    [
        "Excel:openpyxl",
        "PDF:pypdf",
    ],
    [
        "データベース:sqlite3",
    ],
]

# ======================================


# 出力先パス取得
def get_path():
    dir_path = Path(__file__).parent
    if sys.argv[1] == "day_task.txt":
        save_path = dir_path / sys.argv[1]
    else:
        sys.exit("コマンドライン引数を設定してください プログラムを終了します")

    return save_path


# new_list 生成
def get_new_list(name="<共通タスク>"):
    new_list = []
    new_list.append(f"<設定日>\n{date_obj.strftime('%Y/%m/%d')}")
    new_list.append(name)
    return new_list


# 共通タスク　保存オブジェクト取得
def get_common_task(new_list, name="共通タスク"):
    task_list = [
        "アプリ製作:アイデア言語化・要件定義・コーディング・動作検証",
        "公開作業:Github・Note・Youtube",
        "コード整理:関数化・データ構造化",
        "分析作業:Noteのダッシュボード確認・前日比・差分集計",
    ]

    print(f"{line_obj}\n{name}\n{line_obj}")
    pprint(task_list)

    i = 0
    for i in range(len(task_list)):
        common_task = task_list[i]
        new_list.append(common_task)


# ========================================
# タスク追加に関するコード
# ========================================


# タスク追加のオブジェクト取得
def get_new_task(new_list, name="<追加タスク>", list_name="<Python ライブラリ>"):
    new_list.append(name)
    print(f"{line_obj}\n{list_name}\n{line_obj}")
    pprint(lib_list)
    print(line_obj)
    print(f"{name} 5行まで追加可能です.")
    try:
        for num in range(1, 6):
            print(f"{name}が無ければEnterを押してください.")
            input_obj = input(">")
            if input_obj == "":
                input_obj = "-"

            new_task = f"{num}件目:{input_obj}"
            new_list.append(new_task)
            print(f"{num}件目: {name} 処理完了")

    # 例外処理
    except KeyboardInterrupt:
        sys.exit("入力をやり直してください プログラムを終了します")


# タスク保存
def write_file(save_obj, save_path):
    with open(save_path, "w", encoding="utf-8") as file:
        file.write(save_obj)


# ========================================
# プログラム実行結果
def get_save_obj():
    save_path = get_path()
    new_list = get_new_list()
    get_common_task(new_list)
    get_new_task(new_list)
    save_obj = "\n".join(new_list)
    write_file(save_obj, save_path)


# ========================================
# 機能の集約
def main():
    get_save_obj()


# ========================================
# プログラム実行
main()

# ======================================
# テキストサンプル-1
# ======================================
"""
ローカル環境のフォルダ整理.
新規のライブラリについて情報整理.
Noteの投稿記事表記揺れチェック.
AIのプロンプト情報整理.
技術書の再読.
"""
# ======================================
# テキストサンプル-2
# ======================================
"""
ローカル環境のフォルダ整理.
"""
