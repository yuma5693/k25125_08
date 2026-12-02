
from flask import Flask, request, render_template
import random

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


if __name__ == '__main__':
    app.run(host="0.0.0.0", port=8888, debug=True)
