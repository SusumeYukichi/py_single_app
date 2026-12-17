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

# 区切線
line_obj = "=" * 30


# ======================================
# クラス定義
class Info:
    today_date = date.today()
    date_obj = today_date.strftime("%Y/%m/%d")
    dir_path = Path(__file__).parent

    @staticmethod
    def date_info():
        # プログラム実行日 YYYY/MM/DD
        print(f"当日:\n{Info.date_obj}")

    def save_path(self, info="コマンドライン引数を設定してください."):
        if sys.argv[1] == "day_task.txt":
            save_path = Info.dir_path / sys.argv[1]
        else:
            sys.exit(f"{info}プログラムを終了します.")

        return save_path


# 静的メソッド
Info.date_info()


# ======================================
# クラス定義
class Copy:
    def __init__(self):
        self.new_list = []

    def get_new_list(self, *args):
        for task in args:
            obj = task
            self.new_list.append(obj)

        return self.new_list


# ======================================
# クラス定義
class AddTask:
    def __init__(self):
        self.new_list = []

    def get_new_list(self, msg="<追加タスク>"):
        try:
            print(f"{msg}は5行まで追加可能です.")
            for num in range(1, 6):
                print(f"{msg}が無ければEnterキー入力を押してください.")
                input_obj = input(">")
                if input_obj == "":
                    input_obj = "-"
                self.new_list.append(f"{num}件目:{input_obj}")
                print(f"{num}件目: 処理完了")

        # 例外処理
        except KeyboardInterrupt:
            info = "入力をやり直してください."
            sys.exit(f"{info}プログラムを終了します")

        return self.new_list


# ========================================
# インスタンス生成
info = Info()
common_task = Copy()
add_task = AddTask()


# ========================================


def get_save_obj():

    common_list = common_task.get_new_list(
        "<設定日>",
        Info.date_obj,
        line_obj,
        "<共通タスク>",
        "アプリ製作:アイデア言語化・要件定義・コーディング・動作検証",
        "公開作業:Github・Note・Youtube",
        "コード整理:関数化・データ構造化",
        "分析作業:Noteのダッシュボード確認・前日比・差分集計",
        line_obj,
        "<追加タスク>",
    )

    add_list = add_task.get_new_list()

    # 共通タスク + 追加タスク
    task_list = common_list + add_list

    save_obj = "\n".join(task_list)

    return save_obj


# ========================================
# タスク保存
def write_file(save_obj, save_path):
    with open(save_path, mode="w", encoding="utf-8") as file:
        file.write(save_obj)


# ========================================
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
# 機能の集約
def main():
    get_lib_info(get_my_dict)

    write_file(
        save_obj=get_save_obj(),
        save_path=info.save_path(),
    )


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
