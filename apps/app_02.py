import sys
from pathlib import Path

# ======================================

"""
<実行コマンド>
python3 app_02.py sample.txt output.txt
<詳細>
引数-2:読込先
引数-3:出力先
"""

# ======================================

# 区切線
line_obj = "=" * 30

# 空のリスト
new_list = []

# ======================================


# ファイルパス 取得
def get_path(name="コマンドライン引数"):
    dir_path = Path(__file__).parent
    if sys.argv[1] == "sample.txt" and sys.argv[2] == "output.txt":
        file_path, save_path = dir_path / sys.argv[1], dir_path / sys.argv[2]
    else:
        info = f"{name}を設定してください."
        sys.exit(f"{info} プログラムを終了します")

    return file_path, save_path


# ファイル取得
def read_file(file_path, name="<ファイル読込>"):
    try:
        with open(file_path, encoding="utf-8") as file:
            read_obj = file.read()

            # 空行削除
            if read_obj.endswith("\n"):
                read_obj = read_obj.rstrip("\n")
            else:
                pass

    # 例外処理 読込ファイル検証
    except FileNotFoundError:
        info = f"{name}が存在しません."
        sys.exit(f"{info}プログラムを終了します.")

    return read_obj


# オブジェクトのlist型変換
def get_list_obj(read_obj):
    list_obj = read_obj.split("\n")

    return list_obj


# 記号追加処理
def get_new_list(list_obj, name="<整形処理>"):
    for i, obj in enumerate(list_obj):
        lines = obj.replace("：", ":").replace("。", ".")
        new_list.append(lines)
        print(f"{i + 1}. {name} 完了")

    save_obj = "\n".join(new_list)

    return save_obj


# ファイル出力
def write_file(save_obj, save_path, info):
    with open(save_path, "w", encoding="utf-8") as file:
        file.write(save_obj)
        print(f"{info} <完了>")


# ======================================
# ファイル情報取得 ファイル情報 行数・1行あたりの文字数
# ======================================


def file_info(file_path, info):
    print(f"{line_obj}\n{info} 表示\n{line_obj}")
    with open(file_path, encoding="utf-8") as file:
        for i, line in enumerate(file):
            line = line.rstrip("\n")
            print(f"{i + 1}.({len(line)}文字)\n{line}")


# ========================================
# プログラム実行結果
def get_save_obj():
    file_path, save_path = get_path()
    file_info(file_path, info="<ファイル情報> 行数・1行あたりの文字数")
    read_obj = read_file(file_path)
    list_obj = get_list_obj(read_obj)
    save_obj = get_new_list(list_obj)

    return save_path, save_obj


# ========================================
# 機能の集約
def main():
    save_path, save_obj = get_save_obj()
    write_file(save_obj, save_path, info="<ファイル出力処理>")


# ========================================
# プログラム実行
main()

# ======================================
# コマンドサンプル-1
# ======================================
"""
python3 app_02.py sample
python3 app_02.py sample.txt output
"""
