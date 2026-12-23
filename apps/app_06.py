import json
import sys
from datetime import date
from pathlib import Path

# 型ヒントの宣言
from typing import Final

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
BORDER_LINE: Final[str] = "=" * 30


# ======================================
# クラス定義
class Info:
    # 保存先パス 取得
    @staticmethod
    def save_path():
        task_dir = Path(__file__).parent / "task"
        task_dir.mkdir(exist_ok=True)
        save_path = task_dir / sys.argv[1]

        return save_path


# ======================================
# クラス定義
class Today:
    today_obj = date.today()
    # プログラム実行日 YYYY/MM/DD
    date_01 = today_obj.strftime("%Y/%m/%d")

    @staticmethod
    def today_info():
        print(f"当日:{Today.date_01}")


# ======================================
# クラス定義
class Task:
    def __init__(self):
        self.new_list = []

    def get_new_list(self, today, msg):
        self.new_list.append(f"作成日:{today}\n{msg}")

        json_dir = Path(__file__).parent / "my_json"
        with open(json_dir / "task.json", mode="r", encoding="utf-8") as fp:
            r = json.load(fp)
            for value in r["content"]:
                self.new_list.append(value)

        return self.new_list


# ======================================
# クラス定義
class AddTask:
    def __init__(self):
        self.new_list = []

    def get_new_list(self, msg="<追加タスク>"):
        self.new_list.append(msg)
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
# タスク生成
def get_save_obj():

    # インスタンス生成
    task_01 = Task()
    add_task = AddTask()

    common_list = task_01.get_new_list(
        today=Today.date_01,
        msg="<共通タスク>",
    )

    add_list = add_task.get_new_list(
        msg="<追加タスク>",
    )

    # 共通タスク + 追加タスク
    task_list = common_list + add_list

    save_obj = "\n".join(task_list)

    return save_obj


# ========================================
# Pythonライブラリ一覧　dict型
def get_lib_info(json_dir):
    with open(json_dir / "lib.json", mode="r", encoding="utf-8") as fp:
        r = json.load(fp)

    # 外側のfor文
    for value in r.values():
        # 内側のfor文
        for i, item in enumerate(value):
            print(f"|{1 + i}.|{item}|")


# ========================================
# タスク保存
def write_file(save_obj):
    with open(Info.save_path(), mode="w", encoding="utf-8") as file:
        file.write(save_obj)


# ========================================
# 機能の集約
def main():
    # 静的メソッド
    Today.today_info()
    # パス定義
    json_dir = Path(__file__).parent / "my_json"
    get_lib_info(json_dir)
    write_file(save_obj=get_save_obj())


# ========================================
# プログラム実行
main()

# ========================================
# テキストサンプル
"""
技術書の再読.
"""
