import sys
from datetime import date
from pathlib import Path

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
# クラス定義
class Info:
    today_date = date.today()
    date_obj = today_date.strftime("%Y/%m/%d")

    @staticmethod
    def date_info():
        # プログラム実行日 YYYY/MM/DD
        print(f"当日:\n{Info.date_obj}")


# 静的メソッド
Info.date_info()


# ======================================
# 出力先パス取得
def get_path(name="コマンドライン引数"):
    dir_path = Path(__file__).parent
    if sys.argv[1] == "day_task.txt":
        save_path = dir_path / sys.argv[1]
    else:
        info = f"{name}を設定してください."
        sys.exit(f"{info}プログラムを終了します.")

    return save_path


# ========================================
# 共通タスク生成に関するコード
# ========================================
def get_common_task(*args):
    main_list = []
    for task in args:
        common_task = task
        main_list.append(common_task)

    return main_list


def get_common_info(func):
    # インスタンス生成
    info = Info()

    return func(
        "<設定日>",
        info.date_obj,
        line_obj,
        "<共通タスク>",
        "アプリ製作:アイデア言語化・要件定義・コーディング・動作検証",
        "公開作業:Github・Note・Youtube",
        "コード整理:関数化・データ構造化",
        "分析作業:Noteのダッシュボード確認・前日比・差分集計",
        line_obj,
        "<追加タスク>",
    )


# ========================================
# タスク追加に関するコード
# ========================================
def get_new_task(main_list, msg):
    try:
        # 空リスト
        new_list = []
        print(f"{msg}は5行まで追加可能です.")
        for num in range(1, 6):
            print(f"{msg}が無ければEnterキー入力を押してください.")
            input_obj = input(">")
            if input_obj == "":
                input_obj = "-"
            new_list.append(f"{num}件目:{input_obj}")
            print(f"{num}件目: 処理完了")

    # 例外処理
    except KeyboardInterrupt:
        info = "入力をやり直してください."
        sys.exit(f"{info}プログラムを終了します")

    main_list.extend(new_list)
    save_obj = "\n".join(main_list)

    return save_obj


# タスク追加時の参照先　Pythonライブラリ一覧 (辞書型)
def get_my_dict(**kwargs):
    for key, value in kwargs.items():
        print(f"<{key}操作>:{value}")


# 関数オブジェクト呼び出し
def get_lib_info(func):
    print("<Pythonライブラリ一覧>")

    return func(
        クリップボード="pyperclip",
        検索と置換="re",
        フォルダ="pathlib・os",
        コマンド="sys",
        URL="webbrowser",
        日時="datetime",
        Excel="openpyxl",
        PDF="pypdf",
        データベース="sqlite3",
    )


# ========================================
# タスク保存
def write_file(save_obj, save_path):
    with open(save_path, "w", encoding="utf-8") as file:
        file.write(save_obj)


# ========================================
# プログラム実行結果
def get_save_obj():
    save_path = get_path()
    main_list = get_common_info(get_common_task)
    save_obj = get_new_task(main_list, msg="<追加タスク>")

    return save_obj, save_path


# ========================================
# 機能の集約
def main():
    get_lib_info(get_my_dict)
    save_obj, save_path = get_save_obj()
    write_file(save_obj, save_path)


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
<データベース操作>:sqlite3に関する情報整理
"""
