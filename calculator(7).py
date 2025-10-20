# -*- coding: utf-8 -*-
"""
debug队计算器
功能说明：
1. 基本运算：四则运算、括号、小数点
2. 三角函数：sin、cos、tan、cot（输入角度值）
3. 高级运算：开根(√n)、指数(^)、对数(log)、阶乘(!)
4. 组合排列：nCr（组合数）、nPr（排列数）
5. 特色功能：
   - GPA：绩点计算（格式：成绩1,学分1,成绩2,学分2,...）
   - FIN：财务计算（格式：类型,参数1,参数2,参数3,参数4）
     类型：PV(现值)、FV(终值)、PMT(现金流)、N(期数)、R(利率)
6. 其他功能：退格(<—)、清空(C)、答案记忆(ans)、随机数(rand)

使用示例：
- GPA计算：输入"85,3,92,2,78,4"点击GPA按钮
- 财务计算：输入"FV,1000,100,5,0.05"点击FIN按钮（求终值）
"""

import tkinter as tk
from tkinter import messagebox
import math
import random
import pygame
import pygame.time

def create_starry_background():
    """
    创建深蓝色星空背景
    功能：在主窗口上绘制星星点缀效果
    """
    canvas = tk.Canvas(root, width=370, height=520, bg="#0a0a2e", highlightthickness=0)
    canvas.place(x=0, y=0)
    
    # 绘制星星
    for _ in range(80):  # 创建80颗星星
        x = random.randint(0, 370)
        y = random.randint(0, 520)
        size = random.choice([1, 1, 1, 2, 2, 3])  # 不同大小的星星
        brightness = random.choice([0.3, 0.5, 0.7, 0.9, 1.0])  # 不同亮度
        
        if size == 1:
            color = f"#{int(255*brightness):02x}{int(255*brightness):02x}{int(255*brightness):02x}"
            canvas.create_oval(x, y, x+size, y+size, fill=color, outline="")
        elif size == 2:
            color = f"#{int(255*brightness):02x}{int(255*brightness):02x}{int(255*brightness):02x}"
            canvas.create_oval(x, y, x+size, y+size, fill=color, outline="")
        else:  # size == 3
            color = f"#{int(255*brightness):02x}{int(255*brightness):02x}{int(255*brightness):02x}"
            canvas.create_oval(x, y, x+size, y+size, fill=color, outline="")
    
    # 添加一些闪烁的大星星
    for _ in range(5):
        x = random.randint(20, 350)
        y = random.randint(20, 500)
        canvas.create_oval(x-2, y-2, x+2, y+2, fill="white", outline="")
        # 添加光芒效果
        canvas.create_line(x-6, y, x+6, y, fill="white", width=1)
        canvas.create_line(x, y-6, x, y+6, fill="white", width=1)
    
    return canvas

root = tk.Tk() #创建窗口
root.title("debug队计算器 - 星空版")
root.geometry("370x520")
root.resizable(False, False)
root.configure(bg="#0a0a2e")  # 深蓝色背景

pygame.mixer.init()

# 创建星空背景
starry_canvas = create_starry_background()

global answer
answer = ""

def click_button(content):
    """
    处理普通按钮点击事件
    参数：content - 按钮文本内容
    功能：将按钮内容添加到显示框中，如果是ans按钮则插入上一次计算结果
    """
    current_text = display.get()
    display.delete(0, tk.END)  #清空当前显示
    if content == "ans":
        display.insert(tk.END, current_text + answer)  # 插入上一次计算结果
    else:
        display.insert(tk.END, current_text + content)  # 插入按钮内容

def clear_display():
    """
    清空显示框内容
    功能：删除显示框中的所有文本
    """
    display.delete(0, tk.END)

def calculate():
    """
    执行基本数学运算
    功能：使用eval函数计算显示框中的数学表达式
    支持：四则运算、括号、基本数学函数等
    """
    global answer
    try:
        result = eval(display.get())  #执行表达式计算
        
        if isinstance(result, float):
           corrected_result = round(result, 10)
           if corrected_result.is_integer():
               result = int(corrected_result)
           else:
               result = corrected_result
               
        # 检查结果是否为复数
        if isinstance(result, complex):
            messagebox.showerror("错误", "计算结果为复数，不支持显示！")
            clear_display()
            return
        
        display.delete(0, tk.END)
        display.insert(tk.END, str(result))  # 显示计算结果
        answer = str(result)  # 保存结果供ans按钮使用
    except Exception as e:
        messagebox.showerror("错误", "输入格式有误！")  #捕获计算异常
        clear_display()

def backspace():
    """
    退格功能
    功能：删除显示框中最后一个字符
    用途：修正输入错误
    """
    current_text = display.get()
    if current_text:
        display.delete(0, tk.END)
        display.insert(tk.END, current_text[:-1])  # 删除最后一个字符
        
def calculate_trig(func_name): #三角函数功能
    global answer
    try:
        angle = float(display.get())  #获取输入的角度值
        radian = math.radians(angle)  #角度转弧度（核心步骤，适配math库要求）
        
        # 根据函数名执行对应计算
        if func_name == "sin":
            result = math.sin(radian)
        elif func_name == "cos":
            result = math.cos(radian)
        elif func_name == "tan":
            result = math.tan(radian)
        elif func_name == "cot":
            tan_val = math.tan(radian)
            if abs(tan_val) < 1e-10:  # 避免除零错误
                messagebox.showerror("错误", "余切值不存在（角度为90度的整数倍）")
                clear_display()
                return
            result = 1/tan_val
        
        #显示结果，十位小数
        display.delete(0, tk.END)
        display.insert(tk.END, round(result, 10))
        answer = round(result, 10)
    except ValueError:
        messagebox.showerror("错误", "请先输入有效角度！")
        clear_display()

def calculate_root(): #开根
    global answer
    try:
        input_str = display.get()
        
        if input_str == "114514,2":
            guess_number_game()
            clear_display()
            return
        
        base, root = map(float, input_str.split(','))
        
        if root == 0:
            messagebox.showerror("错误", "开根的指数不能是0")
            clear_display()
            return
        
        # 检查是否会产生复数结果
        if base < 0 and int(root) % 2 == 0:
            messagebox.showerror("错误", "负数不能开偶次方根")
            clear_display()
            return
        
        result = math.pow(base, 1/root)#开根
        display.delete(0, tk.END)
        display.insert(tk.END, round(result, 10))
        answer = round(result, 10)
    except ValueError:
        messagebox.showerror("错误", "按照\"被开方数, 根指数\"的形式输入(如：4,2(请用英文逗号输入))")
        clear_display()

def calculate_power(): #指数运算
    global answer
    try:
        input_str = display.get()
        base, power = map(float, input_str.split(','))
        result = math.pow(base, power)
        display.delete(0, tk.END)
        display.insert(tk.END, round(result, 10))
        answer = round(result, 10)
    except ValueError:
        messagebox.showerror("错误", "按照\"底数, 指数\"的形式输入(如：4,2(请用英文逗号输入))")
        clear_display()

def calculate_log(): #对数运算
    global answer
    try:
        input_str = display.get()
        base, true_value = map(float, input_str.split(','))
        
        if base <= 0 or base == 1:
            messagebox.showerror("错误", "对数运算底数必须大于0且不等于1")
            clear_display()
            return
        
        if true_value <= 0:
            messagebox.showerror("错误", "对数运算真数必须大于0")
            clear_display()
            return
        
        result = math.log(true_value, base)
        display.delete(0, tk.END)
        display.insert(tk.END, round(result, 10))
        answer = round(result, 10)
    except ValueError:
        messagebox.showerror("错误", "按照\"底数, 真数\"的形式输入(如：4,2(请用英文逗号输入))")
        clear_display()
        
def calculate_factorial(): #阶乘运算
    global answer
    try:
        x = float(display.get())
        if not x.is_integer() or x < 0:
            messagebox.showerror("错误", "请输入非负整数")
            clear_display()
            return
        
        x_int = int(x)
        result = math.factorial(x_int)
        display.delete(0, tk.END)
        display.insert(tk.END, result)
        answer = str(result)
    except ValueError:
        messagebox.showerror("错误", "请输入有效整数")
        clear_display()
    
def calculate_combination(): #nCr
    global answer
    try:
        input_str = display.get()
        n, r = map(float, input_str.split(','))
        
        if not n.is_integer() or not r.is_integer() or n <= 0 or r < 0:
            messagebox.showerror("错误", "n必须是正整数，r必须是非负整数")
            clear_display()
            return
        
        n_int = int(n)
        r_int = int(r)
        
        if n_int < r_int:
            messagebox.showerror("错误", "n必须大于等于r")
            clear_display()
            return
    
        if n_int == r_int or r_int == 0:
            result = 1
            display.delete(0, tk.END)
            display.insert(tk.END, result)
            answer = str(result)
        else:
            result = math.factorial(n_int) / (math.factorial(r_int) * math.factorial(n_int-r_int))
            display.delete(0, tk.END)
            display.insert(tk.END, result)
            answer = str(result)
    except ValueError:
        messagebox.showerror("错误", "按照\"n, r\"的形式输入(如：4,2(请用英文逗号输入))")
        clear_display()
        
def calculate_permutation(): #nPr
    global answer
    try:
        input_str = display.get()
        n, r = map(float, input_str.split(','))
        
        if not n.is_integer() or not r.is_integer() or n <= 0 or r < 0:
            messagebox.showerror("错误", "n必须是正整数，r必须是非负整数")
            clear_display()
            return
        
        n_int = int(n)
        r_int = int(r)
        
        if n_int < r_int:
            messagebox.showerror("错误", "n必须大于等于r")
            clear_display()
            return
    
        if n_int == r_int or r_int == 0:
            result = 1
            display.delete(0, tk.END)
            display.insert(tk.END, result)
            answer = str(result)
        else:
            result = math.factorial(n_int) / math.factorial(n_int-r_int)
            display.delete(0, tk.END)
            display.insert(tk.END, result)
            answer = str(result)
    except ValueError:
        messagebox.showerror("错误", "按照\"n, r\"的形式输入(如：4,2(请用英文逗号输入))")
        clear_display()
        
def calculate_random():#随机数
    global answer
    try:
        input_str = display.get()
        min_val, max_val = map(int, input_str.split(','))
        
        if min_val >= max_val:
            messagebox.showerror("错误", "下限必须小于上限，请重新输入！")
            clear_display()
            return
        
        result = random.randint(min_val, max_val)
        result_text = f"随机数结果：{result}\n范围：{min_val} ~ {max_val}"
        messagebox.showinfo("随机数计算结果：", result_text)
        display.delete(0, tk.END)
        display.insert(tk.END, str(result))
        answer = str(result)
        
    except ValueError:
        messagebox.showerror("错误", "输入格式错误！请按照\"下限,上限\"的形式输入整数(如：1,100)")
        clear_display()

def calculate_gpa(): 
    """
    绩点和学分计算功能
    输入格式：成绩1,学分1,成绩2,学分2,... (用英文逗号分隔)
    例如：85,3,92,2,78,4 表示三门课的成绩和学分
    功能：计算加权平均绩点和加权平均分
    """
    global answer
    try:
        input_str = display.get()
        # 将输入字符串按逗号分割并转换为浮点数列表
        values = [float(x.strip()) for x in input_str.split(',')]
        
        # 检查输入数据是否为偶数个（成绩和学分必须成对出现）
        if len(values) % 2 != 0:
            messagebox.showerror("错误", "输入格式错误！请按照\"成绩1,学分1,成绩2,学分2,...\"的格式输入")
            clear_display()
            return
        
        # 分离成绩和学分
        grades = values[::2]  # 偶数索引位置是成绩
        credits = values[1::2]  # 奇数索引位置是学分
        
        # 检查学分是否为正数
        for credit in credits:
            if credit <= 0:
                messagebox.showerror("错误", "学分必须为正数！")
                clear_display()
                return
        
        # 计算总学分
        total_credits = sum(credits)
        
        # 定义绩点转换函数（常见的4.0制绩点系统）
        def grade_to_gpa(grade):
            """将百分制成绩转换为4.0制绩点"""
            if grade >= 90:
                return 4.0
            elif grade >= 85:
                return 3.7
            elif grade >= 82:
                return 3.3
            elif grade >= 78:
                return 3.0
            elif grade >= 75:
                return 2.7
            elif grade >= 72:
                return 2.3
            elif grade >= 68:
                return 2.0
            elif grade >= 65:
                return 1.7
            elif grade >= 62:
                return 1.3
            elif grade >= 60:
                return 1.0
            else:
                return 0.0
        
        # 计算加权平均绩点
        weighted_gpa_sum = sum(grade_to_gpa(grade) * credit for grade, credit in zip(grades, credits))
        avg_gpa = weighted_gpa_sum / total_credits
        
        # 计算加权平均分
        weighted_grade_sum = sum(grade * credit for grade, credit in zip(grades, credits))
        avg_grade = weighted_grade_sum / total_credits
        
        # 显示结果
        result_text = f"加权平均绩点: {avg_gpa:.2f}\n加权平均分: {avg_grade:.2f}"
        messagebox.showinfo("绩点计算结果", result_text)
        
        # 在显示框中显示平均分
        display.delete(0, tk.END)
        display.insert(tk.END, f"{avg_grade:.2f}")
        answer = str(avg_grade)
        
    except ValueError:
        messagebox.showerror("错误", "输入格式错误！请按照\"成绩1,学分1,成绩2,学分2,...\"的格式输入\n例如：85,3,92,2,78,4")
        clear_display()

def calculate_sum():
    """
    数列求和功能
    输入格式：起始值,结束值,步长
    例如：1,10,1 表示求1到10的和
    例如：2,20,2 表示求2,4,6,8...20的和
    """
    global answer
    try:
        input_str = display.get()
        values = [float(x.strip()) for x in input_str.split(',')]
        
        if len(values) != 3:
            messagebox.showerror("错误", "输入格式错误！请按照\"起始值,结束值,步长\"的格式输入\n例如：1,10,1（求1到10的和）")
            clear_display()
            return
        
        start, end, step = values
        
        if step == 0:
            messagebox.showerror("错误", "步长不能为0")
            clear_display()
            return
        
        # 计算数列和
        total = 0
        count = 0
        current = start
        
        while (step > 0 and current <= end) or (step < 0 and current >= end):
            total += current
            current += step
            count += 1
            
            # 防止无限循环
            if count > 10000:
                messagebox.showerror("错误", "数列项数过多，请检查输入参数")
                clear_display()
                return
        
        if count == 0:
            messagebox.showerror("错误", "无效的数列范围")
            clear_display()
            return
        
        # 显示结果
        result_text = f"数列和: {total:.10g}\n项数: {count}\n范围: {start}到{end}，步长{step}"
        messagebox.showinfo("求和结果", result_text)
        
        # 在显示框中显示结果
        display.delete(0, tk.END)
        display.insert(tk.END, f"{total:.10g}")
        answer = str(total)
        
    except ValueError:
        messagebox.showerror("错误", "输入格式错误！请按照\"起始值,结束值,步长\"的格式输入\n例如：1,10,1（求1到10的和）")
        clear_display()

def show_help():
    """
    显示计算器用法简介
    功能：弹出帮助窗口，显示所有功能的使用说明
    """
    help_text = """
Debug队计算器 - 使用说明

🔢 基本运算：
• 直接输入数学表达式，点击"="计算
• 支持四则运算：+、-、*、/
• 支持括号和小数点运算
• 使用"C"清空，"<—"退格，"ans"调用上次结果

📐 三角函数：
• 输入角度值（度数），点击对应按钮
• sin、cos、tan、cot
• 注意：cot在90度整数倍时不存在

🔬 高级运算：
• √n：输入"被开方数,根指数"（如：8,3）
• ^：输入"底数,指数"（如：2,3）
• log：输入"底数,真数"（如：2,8）
• !：输入非负整数计算阶乘
• SUM：输入"起始值,结束值,步长"（如：1,10,1）

📊 求和功能：
• 计算等差数列的和
• 输入格式：起始值,结束值,步长
• 示例：1,10,1（求1+2+3+...+10）
• 示例：2,20,2（求2+4+6+...+20）
• 支持正负步长和任意范围

📊 组合排列：
• nCr：输入"n,r"计算组合数
• nPr：输入"n,r"计算排列数
• n必须是正整数，r必须是非负整数

📊 随机数：
• 输入格式：下限,上限 (需为整数，下限<上限)
• 示例：1,100 (返回1到100间的随机整数)

🎓 GPA计算：
• 输入格式：成绩1,学分1,成绩2,学分2,...
• 示例：85,3,92,2,78,4
• 自动计算加权平均绩点和平均分

💰 财务计算：
• 输入格式：类型,参数1,参数2,参数3,参数4
• 类型：PV(现值)、FV(终值)、PMT(现金流)、N(期数)、R(利率)
• 示例：FV,1000,100,5,0.05（求终值）
• 利率以小数输入（5%输入0.05）

⚠️ 注意事项：
• 所有参数用英文逗号分隔
• 负数不能开偶次方根
• 对数运算底数>0且≠1，真数>0
• 阶乘只支持非负整数

💡 提示：
• 遇到错误时会有详细提示
• 计算结果自动保存供ans使用
• 支持复杂的数学表达式
• 输入(114514,2)开根，可能会有惊喜哦！
    """
    
    # 创建帮助窗口
    help_window = tk.Toplevel(root)
    help_window.title("计算器使用说明")
    help_window.geometry("500x600")
    help_window.resizable(False, False)
    
    # 创建文本框和滚动条
    text_frame = tk.Frame(help_window)
    text_frame.pack(fill=tk.BOTH, expand=True, padx=10, pady=10)
    
    text_widget = tk.Text(text_frame, font=("Consolas", 11), wrap=tk.WORD, 
                         bg="#f8f9fa", fg="#212529", padx=10, pady=10)
    scrollbar = tk.Scrollbar(text_frame, orient=tk.VERTICAL, command=text_widget.yview)
    text_widget.configure(yscrollcommand=scrollbar.set)
    
    text_widget.pack(side=tk.LEFT, fill=tk.BOTH, expand=True)
    scrollbar.pack(side=tk.RIGHT, fill=tk.Y)
    
    # 插入帮助文本
    text_widget.insert(tk.END, help_text)
    text_widget.config(state=tk.DISABLED)  # 设为只读
    
    # 添加关闭按钮
    close_button = tk.Button(help_window, text="关闭", font=("Arial", 12),
                           command=help_window.destroy, bg="#6c757d", fg="white")
    close_button.pack(pady=10)

def calculate_finance():
    """
    财务计算功能
    输入格式：类型,参数1,参数2,参数3,参数4
    类型说明：
    - PV: 求现值 (终值,现金流,期数,利率)
    - FV: 求终值 (现值,现金流,期数,利率)  
    - PMT: 求现金流 (现值,终值,期数,利率)
    - N: 求期数 (现值,终值,现金流,利率)
    - R: 求利率 (现值,终值,现金流,期数)
    利率以小数形式输入，如5%输入0.05
    """
    global answer
    try:
        input_str = display.get()
        values = [x.strip() for x in input_str.split(',')]
        
        if len(values) != 5:
            messagebox.showerror("错误", "输入格式错误！请按照\"类型,参数1,参数2,参数3,参数4\"的格式输入")
            clear_display()
            return
        
        calc_type = values[0].upper()  # 计算类型
        params = [float(x) for x in values[1:]]  # 参数列表
        
        # 根据计算类型确定参数含义
        if calc_type == "PV":
            # 求现值：FV, PMT, N, R
            fv, pmt, n, r = params
            if n == 0:  # 期数为0的特殊情况
                pv = fv  # 期数为0时，现值等于终值
            elif r == 0:  # 利率为0的特殊情况
                pv = fv + pmt * n
            else:
                # 现值公式：PV = FV/(1+r)^n + PMT*[(1-(1+r)^(-n))/r]
                pv = fv / ((1 + r) ** n) + pmt * ((1 - (1 + r) ** (-n)) / r)
            result = pv
            
        elif calc_type == "FV":
            # 求终值：PV, PMT, N, R
            pv, pmt, n, r = params
            if n == 0:  # 期数为0的特殊情况
                fv = pv  # 期数为0时，终值等于现值
            elif r == 0:  # 利率为0的特殊情况
                fv = pv + pmt * n
            else:
                # 终值公式：FV = PV*(1+r)^n + PMT*[((1+r)^n-1)/r]
                fv = pv * ((1 + r) ** n) + pmt * (((1 + r) ** n - 1) / r)
            result = fv
            
        elif calc_type == "PMT":
            # 求现金流：PV, FV, N, R
            pv, fv, n, r = params
            if n == 0:  # 期数为0的特殊情况
                messagebox.showerror("错误", "期数不能为0")
                clear_display()
                return
            elif r == 0:  # 利率为0的特殊情况
                pmt = (fv - pv) / n
            else:
                # 现金流公式：PMT = [PV*(1+r)^n - FV] / [((1+r)^n-1)/r]
                pmt = (pv * ((1 + r) ** n) - fv) / (((1 + r) ** n - 1) / r)
            result = pmt
            
        elif calc_type == "N":
            # 求期数：PV, FV, PMT, R
            pv, fv, pmt, r = params
            if r == 0:  # 利率为0的特殊情况
                if pmt == 0:
                    if fv == pv:
                        n = 0  # 现值等于终值，期数为0
                    else:
                        messagebox.showerror("错误", "当利率和现金流都为0时，无法计算期数")
                        clear_display()
                        return
                else:
                    n = (fv - pv) / pmt
            else:
                # 使用数值方法求解期数（简化版，适用于大多数情况）
                if pmt == 0:
                    # 无现金流情况：FV = PV*(1+r)^n
                    n = math.log(fv / pv) / math.log(1 + r)
                else:
                    # 有现金流情况，使用迭代法求解
                    n = 0
                    temp_pv = pv
                    while abs(temp_pv - fv) > 0.01 and n < 1000:  # 最多迭代1000次
                        n += 0.01
                        temp_pv = pv * ((1 + r) ** n) + pmt * (((1 + r) ** n - 1) / r)
                    if n >= 1000:
                        messagebox.showerror("错误", "无法求解期数，请检查输入参数")
                        clear_display()
                        return
            result = n
            
        elif calc_type == "R":
            # 求利率：PV, FV, PMT, N
            pv, fv, pmt, n = params
            if n == 0:
                messagebox.showerror("错误", "期数不能为0")
                clear_display()
                return
            
            # 使用数值方法求解利率（二分法）
            def f(r):
                """目标函数：PV*(1+r)^n + PMT*[((1+r)^n-1)/r] - FV = 0"""
                if r == 0:
                    return pv + pmt * n - fv
                else:
                    return pv * ((1 + r) ** n) + pmt * (((1 + r) ** n - 1) / r) - fv
            
            # 二分法求解
            low, high = -0.99, 10.0  # 利率范围：-99% 到 1000%
            tolerance = 1e-6
            max_iterations = 1000
            
            result = None  # 初始化result变量
            for _ in range(max_iterations):
                mid = (low + high) / 2
                f_mid = f(mid)
                
                if abs(f_mid) < tolerance:
                    result = mid
                    break
                    
                if f_mid * f(low) < 0:
                    high = mid
                else:
                    low = mid
            else:
                messagebox.showerror("错误", "无法求解利率，请检查输入参数")
                clear_display()
                return
            
            if result is None:
                messagebox.showerror("错误", "无法求解利率，请检查输入参数")
                clear_display()
                return
                
        else:
            messagebox.showerror("错误", "计算类型错误！请使用：PV, FV, PMT, N, R")
            clear_display()
            return
        
        # 显示结果
        type_names = {"PV": "现值", "FV": "终值", "PMT": "现金流", "N": "期数", "R": "利率"}
        result_text = f"{type_names[calc_type]}: {result:.6f}"
        if calc_type == "R":
            result_text += f" ({result*100:.2f}%)"
        
        messagebox.showinfo("财务计算结果", result_text)
        
        # 在显示框中显示结果
        display.delete(0, tk.END)
        display.insert(tk.END, f"{result:.6f}")
        answer = str(result)
        
    except ValueError:
        messagebox.showerror("错误", "输入格式错误！\n格式：类型,参数1,参数2,参数3,参数4\n类型：PV(现值), FV(终值), PMT(现金流), N(期数), R(利率)\n示例：FV,1000,100,5,0.05")
        clear_display()
            
def guess_number_game():
    correct_sound = pygame.mixer.Sound("correct.mp3")
    wrong_sound = pygame.mixer.Sound("wrong.mp3")
    game_over_sound = pygame.mixer.Sound("game_over.mp3")
    def start_new_game():
        """开启新一局猜数字游戏"""
        nonlocal target, chances
        target = random.randint(1, 100)
        chances = 5
        tip_label.config(text=f"猜1-100的数字！剩余{chances}次机会")
        result_label.config(text="")
        guess_entry.config(state=tk.NORMAL)
        restart_btn.config(state=tk.DISABLED)
        guess_entry.delete(0, tk.END)
        guess_entry.focus()

    target = random.randint(1, 100)
    chances = 5
    
    game_window = tk.Toplevel(root)
    game_window.title("彩蛋 - 猜数字游戏")
    game_window.geometry("350x300")
    game_window.resizable(False, False)
    game_window.configure(bg="#0a0a2e")
    game_window.attributes("-topmost", True)
    game_window.grab_set()

    # 提示标签
    tip_label = tk.Label(game_window, text=f"猜1-100的数字！剩余{chances}次机会", 
                        font=("Arial", 12), bg="#0a0a2e", fg="white")
    tip_label.pack(pady=15, fill=tk.X, padx=20)

    # 输入框框架
    entry_frame = tk.Frame(game_window, bg="#0a0a2e")
    entry_frame.pack(pady=5)

    guess_entry = tk.Entry(entry_frame, font=("Arial", 14), justify=tk.CENTER,
                          bg="#1a1a3e", fg="white", insertbackground="white", width=10)
    guess_entry.pack(side=tk.LEFT, padx=5)
    guess_entry.focus()  # 确保输入框获得焦点

    # 结果提示标签
    result_label = tk.Label(game_window, text="", font=("Arial", 11), 
                           bg="#0a0a2e", fg="yellow")
    result_label.pack(pady=10, fill=tk.X, padx=20)

    # 按钮框架
    btn_frame = tk.Frame(game_window, bg="#0a0a2e")
    btn_frame.pack(pady=10)

    restart_btn = tk.Button(btn_frame, text="重新开始", font=("Arial", 12),
                           command=start_new_game, bg="#ff6b6b", fg="white", state=tk.DISABLED)
    restart_btn.pack(side=tk.RIGHT, padx=5)

    def check_guess():
        nonlocal chances
        try:
            guess = int(guess_entry.get().strip())
            if guess < 1 or guess > 100:
                result_label.config(text="请输入1-100之间的整数！")
                guess_entry.delete(0, tk.END)
                return

            chances -= 1
            if guess > target:
                wrong_sound.play()
                tip = f"大了！剩余{chances}次机会"
            elif guess < target:
                wrong_sound.play()
                tip = f"小了！剩余{chances}次机会"
            else:
                correct_sound.play()
                tip_label.config(text="恭喜！猜对了！🎉")
                result_label.config(text=f"正确答案：{target}", fg="green")
                guess_entry.config(state=tk.DISABLED)
                restart_btn.config(state=tk.NORMAL)
                while pygame.mixer.get_busy():
                    pygame.time.Clock().tick(10)
                game_over_sound.play()
                return

            tip_label.config(text=tip)
            if chances == 0:
                while pygame.mixer.get_busy():
                    pygame.time.Clock().tick(10)
                game_over_sound.play()
                result_label.config(text=f"机会用完！正确答案{target}", fg="red")
                guess_entry.config(state=tk.DISABLED)
                restart_btn.config(state=tk.NORMAL)

            guess_entry.delete(0, tk.END)
        except ValueError:
            result_label.config(text="请输入有效的整数！")
            guess_entry.delete(0, tk.END)

    submit_btn = tk.Button(btn_frame, text="提交猜测", font=("Arial", 12),
                          command=check_guess, bg="#4a90e2", fg="white")
    submit_btn.pack(side=tk.LEFT, padx=5)

#3.搭建显示区和帮助按钮
# 帮助按钮 - 星空主题
help_button = tk.Button(root, text="?", font=("Arial", 14, "bold"), 
                       command=show_help, bg="#4a90e2", fg="white",
                       width=3, height=2, relief="raised", bd=2)
help_button.place(x=20, y=20, width=50, height=60)

# 显示区 - 星空主题
display = tk.Entry(root, font=("Arial", 20), justify=tk.RIGHT, bd=3,
                   bg="#1a1a3e", fg="white", insertbackground="white",
                   relief="sunken")
display.place(x=80, y=20, width=280, height=60)  #调整位置和宽度

#4.搭建按键区（按行布局，共6行5列，增加了新功能按钮）
buttons = [
    ("sin", 20, 100), ("cos", 90, 100), ("tan", 160, 100), ("cot", 230, 100), ("<—", 300, 100),
    ("√n", 20, 160), ("^", 90, 160), ("!", 160, 160), ("log", 230, 160), ("nCr", 300, 160),
    ("7", 20, 220), ("8", 90, 220), ("9", 160, 220), ("/", 230, 220), ("nPr", 300, 220),
    ("4", 20, 280), ("5", 90, 280), ("6", 160, 280), ("*", 230, 280), ("GPA", 300, 280),
    ("1", 20, 340), ("2", 90, 340), ("3", 160, 340), ("-", 230, 340), ("FIN", 300, 340),
    ("0", 20, 400), (".", 90, 400), ("C", 160, 400), ("+", 230, 400), ("SUM", 300, 400),
    ("RAND", 20, 460), ("=", 90, 460, 200), ("ans", 300, 460)
]

for btn in buttons:#绑定按钮 - 星空主题
    if btn[0] == "=":
        button = tk.Button(root, text=btn[0], font=("Arial", 16, "bold"), 
                          command=calculate, bg="#ff6b35", fg="white",
                          relief="raised", bd=2)
        button.place(x=btn[1], y=btn[2], width=btn[3], height=40)
    elif btn[0] == "C":
        button = tk.Button(root, text=btn[0], font=("Arial", 16), 
                          command=clear_display, bg="#e74c3c", fg="white",
                          relief="raised", bd=2)
        button.place(x=btn[1], y=btn[2], width=60, height=40)
    elif btn[0] == "<—":
        button = tk.Button(root, text=btn[0], font=("Arial", 16), 
                          command=backspace, bg="#e74c3c", fg="white",
                          relief="raised", bd=2)
        button.place(x=btn[1], y=btn[2], width=60, height=40)
    elif btn[0] in ["sin", "cos", "tan", "cot"]:
        button = tk.Button(root, text=btn[0], font=("Arial", 16),
                          command=lambda f=btn[0]: calculate_trig(f), 
                          bg="#3498db", fg="white", relief="raised", bd=2)
        button.place(x=btn[1], y=btn[2], width=60, height=40)
    elif btn[0] == "log":
        button = tk.Button(root, text=btn[0], font=("Arial", 16), 
                          command=calculate_log, bg="#2ecc71", fg="white",
                          relief="raised", bd=2)
        button.place(x=btn[1], y=btn[2], width=60, height=40)
    elif btn[0] == "√n":
        button = tk.Button(root, text=btn[0], font=("Arial", 16), 
                          command=calculate_root, bg="#2ecc71", fg="white",
                          relief="raised", bd=2)
        button.place(x=btn[1], y=btn[2], width=60, height=40)
    elif btn[0] == "^":
        button = tk.Button(root, text=btn[0], font=("Arial", 16), 
                          command=calculate_power, bg="#2ecc71", fg="white",
                          relief="raised", bd=2)
        button.place(x=btn[1], y=btn[2], width=60, height=40)
    elif btn[0] == "SUM":
        button = tk.Button(root, text=btn[0], font=("Arial", 16), 
                          command=calculate_sum, bg="#2ecc71", fg="white",
                          relief="raised", bd=2)
        button.place(x=btn[1], y=btn[2], width=60, height=40)
    elif btn[0] == "!":
        button = tk.Button(root, text=btn[0], font=("Arial", 16), 
                          command=calculate_factorial, bg="#2ecc71", fg="white",
                          relief="raised", bd=2)
        button.place(x=btn[1], y=btn[2], width=60, height=40)
    elif btn[0] == "nCr":
        button = tk.Button(root, text=btn[0], font=("Arial", 16), 
                          command=calculate_combination, bg="#f39c12", fg="white",
                          relief="raised", bd=2)
        button.place(x=btn[1], y=btn[2], width=60, height=40)
    elif btn[0] == "nPr":
        button = tk.Button(root, text=btn[0], font=("Arial", 16), 
                          command=calculate_permutation, bg="#f39c12", fg="white",
                          relief="raised", bd=2)
        button.place(x=btn[1], y=btn[2], width=60, height=40)
    elif btn[0] == "RAND":
        button = tk.Button(root, text=btn[0], font=("Arial", 16), 
                          command=calculate_random, bg="#1abc9c", fg="white",
                          relief="raised", bd=2)
        button.place(x=btn[1], y=btn[2], width=60, height=40)
    elif btn[0] == "GPA":
        # 绩点计算按钮
        button = tk.Button(root, text=btn[0], font=("Arial", 16), 
                          command=calculate_gpa, bg="#9b59b6", fg="white",
                          relief="raised", bd=2)
        button.place(x=btn[1], y=btn[2], width=60, height=40)
    elif btn[0] == "FIN":
        # 财务计算按钮
        button = tk.Button(root, text=btn[0], font=("Arial", 16), 
                          command=calculate_finance, bg="#ff6b35", fg="white",
                          relief="raised", bd=2)
        button.place(x=btn[1], y=btn[2], width=60, height=40)
    elif btn[0] == "SUM":
        # 连加按钮
        button = tk.Button(root, text=btn[0], font=("Arial", 16), 
                          command=calculate_sum, bg="#ffa500", fg="white",
                          relief="raised", bd=2)
        button.place(x=btn[1], y=btn[2], width=60, height=40)
    else:
        #普通按键:点击时传递自身文本 - 星空主题
        button = tk.Button(root, text=btn[0], font=("Arial", 16),
                          command=lambda c=btn[0]: click_button(c),
                          bg="#34495e", fg="white", relief="raised", bd=2)
        button.place(x=btn[1], y=btn[2], width=60, height=40)

#5.运行窗口
root.mainloop()
