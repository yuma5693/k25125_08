
from flask import Flask, request, render_template
import random
from datetime import datetime

app = Flask(__name__)


# 1. プロジェクトのトップ画面
@app.route('/')
def index():
    return render_template('index.html')


# 2. じゃんけんアプリの入力画面
@app.route('/janken')
def janken():
    return render_template('janken_form.html')


# 3. じゃんけんの結果表示
@app.route('/janken/play', methods=["POST"])
def janken_play():

    # 名前を取得
    name = request.form.get("name")
    if not name:
        name = "名無しさん"

    # プレイヤーの手を取得
    hand = request.form.get("hand", None)

    # 手が未選択の場合はグーにする
    if hand is None:
        hand = "rock"

    # 接待モードの確認
    is_settai = request.form.get("is_settai")

    # CPUの手を決定
    if is_settai == "on":
        if hand == "rock":
            cpu = "scissor"
        elif hand == "scissor":
            cpu = "paper"
        else:
            cpu = "rock"
    else:
        cpu = random.choice(["rock", "scissor", "paper"])

    # 勝敗判定
    if hand == cpu:
        result_message = "あいこ"

    elif hand == "rock":
        if cpu == "scissor":
            result_message = "{}の勝ち".format(name)
        else:
            result_message = "{}の負け".format(name)

    elif hand == "scissor":
        if cpu == "paper":
            result_message = "{}の勝ち".format(name)
        else:
            result_message = "{}の負け".format(name)

    elif hand == "paper":
        if cpu == "rock":
            result_message = "{}の勝ち".format(name)
        else:
            result_message = "{}の負け".format(name)

    else:
        result_message = "後出しはダメです。"

    return render_template(
        'janken_play.html',
        result_message=result_message,
        name=name,
        hand=hand,
        cpu=cpu
    )


# 4. 占いアプリの入力画面
@app.route('/uranai')
def uranai():
    return render_template('uranai_form.html')


# 5. 占いの結果表示
@app.route('/uranai/play', methods=["POST"])
def uranai_play():

    # 名前と生年月日を取得
    name = request.form.get("name", "")
    birthday_str = request.form.get("birthday", "")

    # 名前の前後の空白を取り除く
    name = name.strip()

    # 入力不備の場合
    if not name or not birthday_str:
        rank = 1
        message = "入力不備で占えませんでした"

    else:
        try:
            # 今日の日付を整数に変換
            today_int = int(datetime.now().strftime("%Y%m%d"))

            # 生年月日を整数に変換
            birth_int = int(
                datetime.strptime(
                    birthday_str, "%Y-%m-%d"
                ).strftime("%Y%m%d")
            )

            # 日付の差を計算
            diff = abs(today_int - birth_int)

            # 占いの順位を計算
            index = (diff * len(name)) % 5
            rank = [5, 1, 3, 2, 4][index]

            # 順位ごとのメッセージ
            fortune_messages = {
                5: "最高の一日になります！何事もうまくいくでしょう。",
                4: "良いことがありそうです。積極的に行動しましょう。",
                3: "平穏な一日です。いつも通りのペースを大切に。",
                2: "少し注意が必要な日です。忘れ物に気をつけましょう。",
                1: "今日は無理をせず、ゆっくり休むのが吉です。"
            }
        


            message = fortune_messages[rank]

        except ValueError:
            # 不正な日付の場合
            rank = 1
            message = "入力不備で占えませんでした"

    return render_template(
        'uranai_play.html',
        name=name,
        rank=rank,
        message=message
    )


if __name__ == '__main__':
    app.run(host="0.0.0.0", port=8888, debug=True)
