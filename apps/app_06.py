import datetime
import json
import sys
from pathlib import Path
from typing import Final

# 区切線
BORDER_LINE: Final[str] = "***{0}***"

# 出力先のフォルダ作成
OUT_FOLDER = Path(__file__).parent / "my_task"

# ディレクトリパス
DIR_PATH = Path(__file__).parent / "my_json"

# 当日
TODAY: Final[str] = datetime.datetime.now().strftime("%Y/%m/%d")


class Task:
    def __init__(self):
        OUT_FOLDER.mkdir(exist_ok=True)
        print(BORDER_LINE.format("<フォルダ作成完了>"))
        self.new_list = []

    # jsonデータ取得
    def get_json(self):
        with open(DIR_PATH.joinpath("task.json"), mode="r", encoding="utf-8") as fp:
            self.r = json.load(fp)

    # 共通タスク生成
    def get_common_list(self):
        self.new_list.append(f"作成日:{TODAY}")
        self.new_list.append("<共通タスク>")
        for value in self.r["task"]:
            self.new_list.append(value)
        self.new_list.append("<追加タスク>")

    # 追加タスク生成
    def get_add_list(self, fmt):
        for num in range(1, 6):
            try:
                print(fmt.format("Enterキー", "5件"))
                self.input_obj = input(">")
                print(f"{num}.件目 入力完了.")

                # Enterキー実行時処理
                if self.input_obj == "":
                    self.input_obj = "-"
                else:
                    self.input_obj = self.input_obj
                self.new_list.append(f"{num}件目:{self.input_obj}")

            # 例外処理
            except KeyboardInterrupt:
                sys.exit("入力をやり直してください.プログラムを終了します")

    # 文字型変換
    def get_task_obj(self):
        self.task_obj = "\n".join(self.new_list)

    # タスク保存
    def write_file(self):
        with open(
            OUT_FOLDER.joinpath("day_task.txt"), mode="w", encoding="utf-8"
        ) as file:
            file.write(self.task_obj)


def get_save_obj():
    t1 = Task()
    t1.get_json()
    t1.get_common_list()
    t1.get_add_list(fmt="追加タスク不要: {0}を押してください. 最大 {1} 追加可能.")
    t1.get_task_obj()
    t1.write_file()


def main():
    get_save_obj()


# プログラム実行
main()


# テキストサンプル
"""
技術書の再読.
"""
