from flask import Flask, render_template, request

# 初始化Flask应用
app = Flask(__name__)

# 全局字典存储学生数据
students = {}

# 路由1：主页路由（首页）
@app.route('/')
def index():
    return render_template('index.html')

# 路由2：表单提交&数据处理路由（核心逻辑）
@app.route('/process', methods=['POST'])
def process():
    # 接收前端表单数据
    func = request.form.get("function")
    name = request.form.get("student_name", "")
    score_str = request.form.get("score", "")

    output = ""

    # 1. 添加学生
    if func == "add_student":
        if not name:
            output = "⚠️ 请输入学生姓名！"
        elif name in students:
            output = f"⚠️ 学生【{name}】已存在，无需重复添加！"
        else:
            students[name] = []
            output = f"✅ 成功添加学生：{name}"

    # 2. 添加成绩
    elif func == "add_score":
        if not name:
            output = "⚠️ 请输入学生姓名！"
        elif name not in students:
            output = f"⚠️ 学生【{name}】不存在，请先添加学生！"
        elif not score_str.isdigit():
            output = "⚠️ 成绩必须为数字！"
        else:
            score = int(score_str)
            students[name].append(score)
            output = f"✅ 成功为【{name}】添加成绩：{score}"

    # 3. 查看所有学生
    elif func == "show_all":
        if not students:
            output = "📋 暂无任何学生数据"
        else:
            output = "📋 全部学生及成绩：<br>"
            for stu_name, scores in students.items():
                output += f"{stu_name} ：{scores}<br>"

    # 4. 单个学生成绩统计（平均分/最高分/最低分）
    elif func == "stu_stat":
        if not name:
            output = "⚠️ 请输入学生姓名！"
        elif name not in students:
            output = f"⚠️ 学生【{name}】不存在！"
        else:
            score_list = students[name]
            if not score_list:
                output = f"📌 【{name}】暂无成绩记录"
            else:
                avg = sum(score_list) / len(score_list)
                max_s = max(score_list)
                min_s = min(score_list)
                output = f"📊 【{name}】成绩统计<br>"
                output += f"平均分：{avg:.2f}<br>"
                output += f"最高分：{max_s}<br>"
                output += f"最低分：{min_s}"

    # 5. 班级整体平均分
    elif func == "class_avg":
        all_scores = []
        for s_list in students.values():
            all_scores.extend(s_list)
        if not all_scores:
            output = "⚠️ 暂无任何成绩，无法计算班级平均分"
        else:
            class_average = sum(all_scores) / len(all_scores)
            output = f"🎯 全班总平均分：{class_average:.2f}"

    # 6. 删除学生
    elif func == "del_student":
        if not name:
            output = "⚠️ 请输入要删除的学生姓名！"
        elif name not in students:
            output = f"⚠️ 学生【{name}】不存在！"
        else:
            del students[name]
            output = f"❌ 已删除学生：{name}"

    # 无效选项
    else:
        output = "⚠️ 请选择正确的功能选项！"

    # 把处理结果传给结果页面
    return render_template("result.html", result=output)

# 运行程序
if __name__ == '__main__':
    app.run(debug=True)
