import sys
import webbrowser
from datetime import date

# ======================================

# 区切線
line_obj = "=" * 30

# ======================================

# プログラム実行日 YYYY/MM/DD
date_obj = date.today()
print(f"{line_obj}\n今日の日付:\n{date_obj.strftime('%Y/%m/%d')}\n{line_obj}")

# ======================================

# new_list
new_list = []

# ========================================
# 記事見出し取得に関するコード
# ========================================


# 投稿日の入力
def get_input_obj(msg, other="Enter入力"):
    try:
        while True:
            print(f"{msg}\n終了する場合は{other}してください")
            input_obj = input(">")
            if input_obj == "":
                info = "プログラムを終了します"
                sys.exit(info)

            if len(input_obj) != 4 or not input_obj.isdecimal():
                info = "4桁の数値を入力してください"
                print(info)
                continue
            else:
                info = "入力成功!"
                print(info)
                break

    # 例外処理
    except KeyboardInterrupt:
        info = "入力をやり直してください. プログラムを終了します"
        sys.exit(info)

    return input_obj


# 投稿日の見出し取得
def get_first_head(input_obj, year):
    first_head = f"[{year}{input_obj}]"

    # 文字数検証　"[YYYYMMDD]"
    assert len(first_head) == 10

    # 記事の見出しリスト
    head_list = [
        "公開",
        "Python3",
        "アプリ-Number",
        "コード整理",
    ]

    return first_head, head_list


# new_list 取得
def get_new_list(first_head, head_list):
    if not new_list:
        new_list.append(first_head)
        for obj in head_list:
            obj = f"[{obj}]"
            new_list.append(obj)

    # 投稿日見出しの開始位置検証
    assert new_list[0] == first_head

    return new_list


# new_listのstr型変換
def get_new_obj(new_list):
    new_obj = " ".join(new_list)
    # 文字検証 [西暦8桁]　半角スペース
    assert new_obj[10] == " "
    # 次の見出しの開始位置検証
    assert new_obj[11] == "["

    return new_obj


# 記事見出し取得の関数集約
def get_head_obj(name):
    input_obj = get_input_obj(msg="投稿日を入力をしてください. 例:0101")
    first_head, head_list = get_first_head(input_obj, "2026")
    new_list = get_new_list(first_head, head_list)
    head_obj = get_new_obj(new_list)
    print(f"{line_obj}\n{name}\n{head_obj}")


# ========================================
# 本文取得に関するコード
# ========================================


# テンプレートの本文取得 (辞書型)
def get_tmp_content(**kwargs):
    for key, value in kwargs.items():
        print(f"<{key}>:\n{value}")


# ========================================
# 該当URL起動確認に関するコード
# ========================================


# 該当URL起動確認
def get_my_url(**kwargs):
    for key, value in kwargs.items():
        if len(kwargs) >= 1:
            webbrowser.open(value, new=0, autoraise=True)
            print(line_obj)
            info = "<起動チェック完了>"
            print(f"{info} {key}:\n{value}")
        else:
            info = "該当のURLがありません."
            print(info)


# ========================================
# #タグ形式として取得に関するコード
# ========================================


# #タグ形式として取得
def get_tag_list(*args):
    print(line_obj)
    for tag in args:
        tag = f"#{tag}"
        print(tag)


# ========================================


# 機能の集約
def main():
    get_head_obj("<記事見出し>")

    get_tmp_content(
        結論="[Python3]の[Github公開]を行いました.",
        目的="[効率化できた主な作業や機能名を記載する]の効率化・自動化の実現のため.",
        内容="下記がアプリのリポジトリです.\nもし良ければ見ていただけると幸いです.",
        URL="[検証済のURLを記事に埋め込む]",
        今後="効率化や自動化に繋がるアプリが完了出来次第\n順次公開を続けていきます.",
    )

    get_my_url(
        Py_app="https://github.com/SusumeYukichi/py_single_app",
    )

    get_tag_list(
        "python3",
        "プログラミング学習記録",
        "Github",
        "自動化ツール",
        "リファクタリング",
    )

    print(f"{line_obj}\nすべて取得完了\n<記事見出し・本文・URL・#タグ>\n{line_obj}")


# ========================================
# プログラム実行
main()
