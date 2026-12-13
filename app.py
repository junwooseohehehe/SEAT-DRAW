from flask import Flask, render_template, request, jsonify
import random

app = Flask(__name__)

@app.route("/")
def home():
    return render_template("index.html")

@app.route("/draw", methods=["POST"])
def draw():
    data = request.get_json(silent=True) or {}

    try:
        total = int(data.get("total", 0))
        groups = int(data.get("groups", 0))
        per_group = int(data.get("per_group", 0))
    except (TypeError, ValueError):
        return jsonify(error="숫자를 올바르게 입력해 주세요."), 400

    if not (1 <= total <= 200):
        return jsonify(error="학생 수는 1명부터 200명까지 설정할 수 있어요."), 400
    if not (1 <= groups <= 50):
        return jsonify(error="모둠 개수는 1개부터 50개까지 설정할 수 있어요."), 400
    if not (1 <= per_group <= 50):
        return jsonify(error="모둠당 인원은 1명부터 50명까지 설정할 수 있어요."), 400

    # 앞 모둠들은 설정한 인원만큼, 마지막 모둠은 남은 번호를 모두 받습니다.
    minimum_needed = (groups - 1) * per_group + 1
    if total < minimum_needed:
        return jsonify(
            error=f"현재 설정으로는 학생이 부족해요. 최소 {minimum_needed}명이 필요합니다."
        ), 400

    numbers = list(range(1, total + 1))
    random.shuffle(numbers)

    result = []
    index = 0
    for group_index in range(groups):
        if group_index == groups - 1:
            members = numbers[index:]
        else:
            members = numbers[index:index + per_group]
        index += len(members)
        result.append({
            "name": f"{group_index + 1}모둠",
            "members": members
        })

    return jsonify(result=result)

if __name__ == "__main__":
    app.run(debug=True)
