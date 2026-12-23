import datetime
import json
import sys
from pathlib import Path

# 型ヒントの宣言
from typing import Final

# ======================================
# 区切線
BORDER_LINE: Final[str] = "=" * 30

# 出力先のフォルダ作成
OUT_FOLDER = Path(__file__).parent / "task"

# ディレクトリパス
DIR_PATH = Path(__file__).parent / "my_json"

# 当日
TODAY: Final[str] = datetime.datetime.now().strftime("%Y/%m/%d")


# ======================================
# クラス定義
class Task:
    def __init__(self):
        self.new_list = []

    def get_new_list(self, msg):
        self.new_list.append(f"作成日:{TODAY}\n{msg}")
        with open(DIR_PATH.joinpath("task.json"), mode="r", encoding="utf-8") as fp:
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
def get_lib_info():
    with open(DIR_PATH.joinpath("lib.json"), mode="r", encoding="utf-8") as fp:
        r = json.load(fp)

    # 外側のfor文
    for value in r.values():
        # 内側のfor文
        for i, item in enumerate(value):
            print(f"|{1 + i}.|{item}|")


# ========================================
# タスク保存
def write_file(save_obj):
    with open(OUT_FOLDER.joinpath("day_task.txt"), mode="w", encoding="utf-8") as file:
        file.write(save_obj)


# ========================================
# 機能の集約
def main():
    # フォルダ作成
    OUT_FOLDER.mkdir(exist_ok=True)
    print(f"タスク作成日:{TODAY}")

    get_lib_info()
    write_file(save_obj=get_save_obj())


# ========================================
# プログラム実行
main()

# ========================================
# テキストサンプル
"""
技術書の再読.
"""
