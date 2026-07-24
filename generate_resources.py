# -*- coding: utf-8 -*-
"""Generate all 9 PDF resources for the 幼小衔接 app."""

import os
from fpdf import FPDF

RESOURCES_DIR = os.path.join(os.path.dirname(__file__), 'resources')
os.makedirs(RESOURCES_DIR, exist_ok=True)

# Font paths
FONT_KAI = 'C:/Windows/Fonts/simkai.ttf'
FONT_HEI = 'C:/Windows/Fonts/simhei.ttf'
FONT_YAHEI = 'C:/Windows/Fonts/msyh.ttc'

class ChinesePDF(FPDF):
    def __init__(self):
        super().__init__('P', 'mm', 'A4')
        self.add_font('kai', '', FONT_KAI)
        self.add_font('hei', '', FONT_HEI)
        self.add_font('yh', '', FONT_YAHEI)
        self.set_auto_page_break(True, 15)

    def title_page(self, title, subtitle=''):
        self.add_page()
        self.ln(30)
        self.set_font('hei', '', 28)
        self.set_text_color(255, 140, 66)
        self.cell(0, 15, title, new_x="LMARGIN", new_y="NEXT", align='C')
        if subtitle:
            self.ln(5)
            self.set_font('kai', '', 14)
            self.set_text_color(120, 120, 120)
            self.cell(0, 10, subtitle, new_x="LMARGIN", new_y="NEXT", align='C')
        self.ln(15)

    def section_title(self, text):
        self.set_font('hei', '', 16)
        self.set_text_color(255, 140, 66)
        self.cell(0, 10, text, new_x="LMARGIN", new_y="NEXT")
        self.set_draw_color(255, 180, 128)
        self.line(self.l_margin, self.get_y(), self.w - self.r_margin, self.get_y())
        self.ln(5)

    def body_text(self, text, size=12):
        self.set_font('kai', '', size)
        self.set_text_color(51, 51, 51)
        self.multi_cell(0, 8, text, align='L')

    def draw_grid(self, rows, cols, cell_w, cell_h, start_x=None, start_y=None):
        """Draw a grid of cells."""
        if start_x is None:
            start_x = self.get_x()
        if start_y is None:
            start_y = self.get_y()
        for i in range(rows + 1):
            self.line(start_x, start_y + i * cell_h, start_x + cols * cell_w, start_y + i * cell_h)
        for j in range(cols + 1):
            self.line(start_x + j * cell_w, start_y, start_x + j * cell_w, start_y + rows * cell_h)

    def cell_in_grid(self, text, x, y, w, h, size=10, align='C'):
        """Place text centered in a grid cell."""
        self.set_xy(x, y)
        self.set_font('kai', '', size)
        self.cell(w, h, text, align=align)


def generate_pinyin_cards():
    """Resource 1: 拼音字母卡（全套）"""
    pdf = ChinesePDF()
    pdf.title_page('拼音字母卡', '全套 · 可打印裁剪使用')

    # Initials (声母)
    initials = [
        ('b', 'p', 'm', 'f'), ('d', 't', 'n', 'l'),
        ('g', 'k', 'h', ''), ('j', 'q', 'x', ''),
        ('zh', 'ch', 'sh', 'r'), ('z', 'c', 's', ''),
        ('y', 'w', '', '')
    ]
    pdf.section_title('一、声母（23个）')
    for row in initials:
        for cell in row:
            if cell:
                pdf.set_font('hei', '', 24)
                pdf.set_fill_color(255, 245, 238)
                pdf.cell(45, 30, cell, border=1, align='C', fill=True)
            else:
                pdf.cell(45, 30, '', border=1)
        pdf.ln()

    # Finals (韵母)
    pdf.ln(10)
    pdf.section_title('二、韵母（24个）')
    finals = [
        ('a', 'o', 'e', 'i', 'u', 'ü'),
        ('ai', 'ei', 'ui', 'ao', 'ou', 'iu'),
        ('ie', 'üe', 'er', '', '', ''),
        ('an', 'en', 'in', 'un', 'ün', ''),
        ('ang', 'eng', 'ing', 'ong', '', '')
    ]
    for row in finals:
        for cell in row:
            if cell:
                pdf.set_font('hei', '', 24)
                pdf.set_fill_color(240, 255, 244)
                pdf.cell(30, 28, cell, border=1, align='C', fill=True)
            else:
                pdf.cell(30, 28, '', border=1)
        pdf.ln()

    # Whole syllables (整体认读音节)
    pdf.ln(10)
    pdf.section_title('三、整体认读音节（16个）')
    syllables = ['zhi', 'chi', 'shi', 'ri', 'zi', 'ci', 'si', 'yi', 'wu', 'yu', 'ye', 'yue', 'yin', 'yun', 'yuan', 'ying']
    for i in range(0, len(syllables), 4):
        for j in range(4):
            if i + j < len(syllables):
                pdf.set_font('hei', '', 18)
                pdf.set_fill_color(255, 248, 225)
                pdf.cell(45, 25, syllables[i + j], border=1, align='C', fill=True)
            else:
                pdf.cell(45, 25, '', border=1)
        pdf.ln()

    pdf.output(os.path.join(RESOURCES_DIR, '拼音字母卡.pdf'))


def generate_number_tracing():
    """Resource 2: 数字描红练习纸"""
    pdf = ChinesePDF()
    pdf.title_page('数字描红练习纸', '0-9数字 · 含笔顺指导')

    for num in range(10):
        pdf.section_title(f'数字 {num}')
        # Large display
        pdf.set_font('hei', '', 80)
        pdf.set_text_color(200, 200, 200)
        pdf.cell(0, 35, str(num), new_x="LMARGIN", new_y="NEXT", align='C')

        # Tracing practice rows (dotted line effect achieved with light color)
        pdf.set_font('hei', '', 36)
        for shade in [220, 200, 180, 0]:
            if shade > 0:
                pdf.set_text_color(shade, shade, shade)
            else:
                pdf.set_text_color(255, 255, 255)  # blank for self-writing
            row = '    '.join([str(num)] * 6)
            pdf.cell(0, 20, row, new_x="LMARGIN", new_y="NEXT", align='C')

        pdf.ln(10)

    pdf.output(os.path.join(RESOURCES_DIR, '数字描红练习纸.pdf'))


def generate_arithmetic_workbook():
    """Resource 3: 10以内加减法练习册"""
    pdf = ChinesePDF()
    pdf.title_page('10以内加减法练习册', '由易到难 · 分级编排')

    levels = [
        ('第一级：5以内加法', [f'{a} + {b} = ___' for a in range(1, 6) for b in range(1, 6) if a + b <= 5]),
        ('第二级：5以内减法', [f'{a} - {b} = ___' for a in range(1, 6) for b in range(1, a + 1)]),
        ('第三级：10以内加法', [f'{a} + {b} = ___' for a in range(1, 10) for b in range(1, 10) if a + b <= 10]),
        ('第四级：10以内减法', [f'{a} - {b} = ___' for a in range(2, 11) for b in range(1, a)]),
        ('第五级：混合运算', [f'{a} + {b} = ___     {c} - {d} = ___' for a, b, c, d in
                            [(3, 2, 7, 4), (4, 5, 9, 3), (6, 1, 8, 5), (2, 7, 6, 2)] * 4])
    ]

    for title, problems in levels:
        pdf.section_title(title)
        for i in range(0, min(len(problems), 20), 5):
            row_problems = problems[i:i + 5]
            for p in row_problems:
                pdf.set_font('kai', '', 14)
                pdf.cell(35, 12, p, border=0, align='L')
            pdf.ln()
        pdf.ln(5)

    pdf.output(os.path.join(RESOURCES_DIR, '10以内加减法练习册.pdf'))


def generate_schulte_grid():
    """Resource 4: 舒尔特方格训练表"""
    pdf = ChinesePDF()
    pdf.title_page('舒尔特方格训练表', '3×3 到 5×5 · 专注力训练')

    levels = [3, 4, 5]
    for size in levels:
        pdf.section_title(f'{size}×{size} 舒尔特方格')
        for grid_num in range(6):  # 6 grids per size
            pdf.set_fill_color(255, 250, 240)
            cell_size = 18
            start_x = pdf.get_x() + 30
            start_y = pdf.get_y()

            # Generate random numbers for the grid
            import random
            nums = list(range(1, size * size + 1))
            random.shuffle(nums)

            pdf.set_font('hei', '', 14)
            for i in range(size):
                for j in range(size):
                    x = start_x + j * cell_size
                    y = start_y + i * cell_size
                    pdf.set_xy(x, y)
                    pdf.cell(cell_size, cell_size, str(nums[i * size + j]), border=1, align='C', fill=True)
            pdf.ln(size * cell_size + 5)

            if grid_num % 2 == 1:
                pdf.add_page() if grid_num < 5 else None
        if size < 5:
            pdf.add_page()

    pdf.output(os.path.join(RESOURCES_DIR, '舒尔特方格训练表.pdf'))


def generate_hanzi_tracing():
    """Resource 5: 常用汉字描红本"""
    pdf = ChinesePDF()
    pdf.title_page('常用汉字描红本', '100个高频汉字 · 含笔画顺序')

    # Top 50 most common Chinese characters for early literacy
    chars = [
        ('一', '横'), ('二', '横、横'), ('三', '横、横、横'),
        ('十', '横、竖'), ('人', '撇、捺'), ('大', '横、撇、捺'),
        ('天', '横、横、撇、捺'), ('日', '竖、横折、横、横'),
        ('月', '撇、横折钩、横、横'), ('水', '竖钩、横撇、撇、捺'),
        ('火', '点、撇、撇、捺'), ('山', '竖、竖折、竖'),
        ('石', '横、撇、竖、横折、横'), ('田', '竖、横折、横、竖、横'),
        ('木', '横、竖、撇、捺'), ('花', '横、竖、竖、撇、竖、撇、竖弯钩'),
        ('小', '竖钩、点、点'), ('上', '竖、横、横'),
        ('下', '横、竖、点'), ('口', '竖、横折、横'),
        ('手', '撇、横、横、竖钩'), ('足', '竖、横折、横、竖、横、撇、捺'),
        ('耳', '横、竖、竖、横、横、横'), ('目', '竖、横折、横、横、横'),
        ('头', '点、点、横、撇、点'), ('马', '横折、竖折折钩、横'),
        ('牛', '撇、横、横、竖'), ('羊', '点、撇、横、横、横、竖'),
        ('鸟', '撇、横折钩、点、竖折折钩、横'), ('鱼', '撇、横撇、竖、横折、横、竖、横、横'),
        ('虫', '竖、横折、横、竖、横、点'), ('云', '横、横、撇折、点'),
        ('雨', '横、竖、横折钩、竖、点、点、点、点'), ('风', '撇、横折钩、撇、点'),
        ('白', '撇、竖、横折、横、横'), ('红', '撇折、撇折、提、横、竖、横'),
        ('好', '撇点、撇、横、横撇、竖钩、横'), ('我', '撇、横、竖钩、提、斜钩、撇、点'),
        ('你', '撇、竖、撇、横撇、竖钩、撇、点'), ('他', '撇、竖、横折钩、竖、竖弯钩'),
        ('们', '撇、竖、点、竖、横折钩'), ('学', '点、点、撇、点、横撇、横撇、竖钩、横'),
        ('生', '撇、横、横、竖、横'), ('老', '横、竖、横、撇、撇、竖弯钩'),
        ('师', '竖、撇、横、竖、横折钩、竖'), ('中', '竖、横折、横、竖'),
        ('国', '竖、横折、横、横、竖、横、点、横'), ('家', '点、点、横撇、横、撇、弯钩、撇、撇、撇、捺'),
        ('爱', '撇、点、点、撇、点、横撇、横、横、竖、横折、横'),
        ('爸', '撇、点、撇、捺、横折、竖、横、竖弯钩'), ('妈', '撇点、撇、横、横折、竖折折钩、横'),
    ]

    for char, strokes in chars:
        pdf.section_title(f'{char}')
        # Large display for tracing
        pdf.set_font('hei', '', 60)
        pdf.set_text_color(220, 220, 220)
        pdf.cell(30, 25, char, align='C')

        # Stroke order
        pdf.set_font('kai', '', 11)
        pdf.set_text_color(120, 120, 120)
        pdf.cell(140, 25, f'笔画：{strokes}', align='L')
        pdf.ln(10)

        # Practice grid
        cell_size = 22
        start_x = pdf.get_x() + 20
        start_y = pdf.get_y()
        for i in range(2):
            for j in range(5):
                x = start_x + j * cell_size
                y = start_y + i * cell_size
                pdf.set_draw_color(230, 230, 230)
                pdf.rect(x, y, cell_size, cell_size)
                # Lighter "trace" version in first 2 columns
                if j < 2:
                    pdf.set_font('hei', '', 18)
                    pdf.set_text_color(210, 200, 210)
                    pdf.set_xy(x + 2, y + 2)
                    pdf.cell(cell_size - 4, cell_size - 4, char, align='C')
        pdf.ln(2 * cell_size + 10)

    pdf.output(os.path.join(RESOURCES_DIR, '常用汉字描红本.pdf'))


def generate_english_tracing():
    """Resource 6: 英语字母描红卡"""
    pdf = ChinesePDF()
    pdf.title_page('英语字母描红卡', '26个字母大小写 · 含单词配图')

    alphabet = [
        ('A', 'a', 'Apple', '苹果'), ('B', 'b', 'Ball', '球'),
        ('C', 'c', 'Cat', '猫'), ('D', 'd', 'Dog', '狗'),
        ('E', 'e', 'Egg', '鸡蛋'), ('F', 'f', 'Fish', '鱼'),
        ('G', 'g', 'Girl', '女孩'), ('H', 'h', 'Hat', '帽子'),
        ('I', 'i', 'Ice', '冰'), ('J', 'j', 'Juice', '果汁'),
        ('K', 'k', 'Kite', '风筝'), ('L', 'l', 'Lion', '狮子'),
        ('M', 'm', 'Moon', '月亮'), ('N', 'n', 'Nose', '鼻子'),
        ('O', 'o', 'Orange', '橙子'), ('P', 'p', 'Pig', '猪'),
        ('Q', 'q', 'Queen', '女王'), ('R', 'r', 'Rain', '雨'),
        ('S', 's', 'Sun', '太阳'), ('T', 't', 'Tree', '树'),
        ('U', 'u', 'Umbrella', '雨伞'), ('V', 'v', 'Van', '货车'),
        ('W', 'w', 'Water', '水'), ('X', 'x', 'Box', '盒子'),
        ('Y', 'y', 'Yellow', '黄色'), ('Z', 'z', 'Zoo', '动物园')
    ]

    for upper, lower, word, word_cn in alphabet:
        pdf.section_title(f'{upper}{lower}  ·  {word} ({word_cn})')

        # Upper case
        pdf.set_font('hei', '', 50)
        pdf.set_text_color(220, 220, 220)
        pdf.cell(30, 20, upper, align='C')
        pdf.set_font('hei', '', 16)
        pdf.set_text_color(51, 51, 51)
        pdf.cell(30, 20, upper, align='C')
        pdf.cell(30, 20, upper, align='C')
        pdf.cell(30, 20, upper, align='C')
        pdf.cell(30, 20, '___', align='C')
        pdf.ln(8)

        # Lower case
        pdf.set_font('hei', '', 50)
        pdf.set_text_color(220, 220, 220)
        pdf.cell(30, 20, lower, align='C')
        pdf.set_font('hei', '', 16)
        pdf.set_text_color(51, 51, 51)
        pdf.cell(30, 20, lower, align='C')
        pdf.cell(30, 20, lower, align='C')
        pdf.cell(30, 20, lower, align='C')
        pdf.cell(30, 20, '___', align='C')
        pdf.ln(15)

    pdf.output(os.path.join(RESOURCES_DIR, '英语字母描红卡.pdf'))


def generate_routine_chart():
    """Resource 7: 儿童作息打卡表"""
    pdf = ChinesePDF()
    pdf.title_page('儿童作息打卡表', '可视化每日作息 · 含打卡贴纸')

    routines = [
        ('🌅 早上', [
            ('7:00', '起床、穿衣'),
            ('7:15', '洗漱、喝水'),
            ('7:30', '吃早餐'),
            ('7:50', '检查书包'),
            ('8:00', '出门上学'),
        ]),
        ('☀️ 上午', [
            ('8:30', '到校、早读'),
            ('9:00-11:30', '上课（认真听讲）'),
            ('11:30', '午餐'),
            ('12:00', '午休'),
        ]),
        ('🌤 下午', [
            ('14:00-16:00', '上课'),
            ('16:30', '放学回家'),
            ('17:00', '户外活动/运动'),
        ]),
        ('🌙 晚上', [
            ('18:00', '晚餐'),
            ('18:30', '亲子时间/游戏'),
            ('19:30', '阅读时间'),
            ('20:30', '洗漱'),
            ('21:00', '睡觉'),
        ])
    ]

    for period_title, items in routines:
        pdf.section_title(period_title)
        for time, task in items:
            pdf.set_fill_color(255, 250, 240)
            pdf.set_font('hei', '', 12)
            pdf.cell(40, 10, time, border=0, align='C')
            pdf.set_font('kai', '', 12)
            pdf.cell(80, 10, task, border=0, align='L')
            pdf.set_font('hei', '', 18)
            pdf.cell(20, 10, '☐', border=0, align='C')
            pdf.ln()
        pdf.ln(3)

    pdf.output(os.path.join(RESOURCES_DIR, '儿童作息打卡表.pdf'))


def generate_school_checklist():
    """Resource 8: 入学准备物品清单"""
    pdf = ChinesePDF()
    pdf.title_page('入学准备物品清单', '可打印勾选 · 不遗漏')

    categories = [
        ('🎒 学习用品', [
            '轻便双肩书包', '简单款文具盒', 'HB铅笔 5-6支（削好）',
            '4B橡皮', '15cm直尺', '卷笔刀（小巧型）',
            '姓名贴（所有物品贴名字）', '透明书皮', '水彩笔/蜡笔（12色）',
            '安全剪刀（圆头）', '固体胶棒', '文件袋 2-3个'
        ]),
        ('👔 服装用品', [
            '校服（按学校要求）', '运动鞋（方便活动）',
            '备用衣物一套（放学校）', '雨衣/雨伞', '汗巾'
        ]),
        ('🍱 餐饮用品', [
            '水杯（不漏水、易开合）', '餐盒/餐具（如需自带）',
            '餐垫/桌布'
        ]),
        ('📋 证件材料', [
            '户口本复印件', '疫苗接种证明', '入学通知书',
            '一寸照片若干', '体检报告'
        ])
    ]

    for cat_name, items in categories:
        pdf.section_title(cat_name)
        for item in items:
            pdf.set_font('hei', '', 16)
            pdf.set_text_color(100, 100, 100)
            pdf.cell(10, 10, '☐', align='C')
            pdf.set_font('kai', '', 13)
            pdf.set_text_color(51, 51, 51)
            pdf.cell(0, 10, item, align='L')
            pdf.ln()
        pdf.ln(3)

    pdf.output(os.path.join(RESOURCES_DIR, '入学准备物品清单.pdf'))


def generate_reading_log():
    """Resource 9: 亲子阅读打卡记录表"""
    pdf = ChinesePDF()
    pdf.title_page('亲子阅读打卡记录表', '月历式打卡 · 培养阅读习惯')

    # Monthly calendar
    pdf.section_title('阅读打卡月历')
    pdf.body_text('    月份：______    孩子姓名：______    目标：每天阅读 ______ 分钟', 14)
    pdf.ln(5)

    # Calendar header
    days_header = ['日', '一', '二', '三', '四', '五', '六']
    pdf.set_fill_color(255, 245, 238)
    for d in days_header:
        pdf.set_font('hei', '', 12)
        pdf.cell(24, 12, d, border=1, align='C', fill=True)
    pdf.ln()

    # 31 day grid (5 rows of 7)
    day = 1
    pdf.set_font('kai', '', 10)
    for week in range(5):
        row_height = 28
        start_y = pdf.get_y()
        for wd in range(7):
            if day <= 31:
                x = pdf.get_x()
                pdf.set_fill_color(255, 255, 255)
                pdf.cell(24, row_height, '', border=1, fill=True)
                pdf.set_xy(x + 2, start_y + 2)
                pdf.set_font('hei', '', 10)
                pdf.cell(8, 6, str(day), align='L')
                pdf.set_xy(x + 2, start_y + 10)
                pdf.set_font('kai', '', 8)
                pdf.set_text_color(180, 180, 180)
                pdf.cell(20, 6, '书名:', align='L')
                pdf.set_xy(x + 2, start_y + 18)
                pdf.cell(20, 6, '___分钟', align='L')
                day += 1
            else:
                pdf.cell(24, row_height, '', border=1)
        pdf.ln()

    # Weekly summary table
    pdf.add_page()
    pdf.section_title('每周阅读统计')
    pdf.set_font('hei', '', 12)
    headers = ['周次', '阅读天数', '总时长(分钟)', '最喜欢的一本书', '家长签字']
    col_widths = [20, 25, 30, 55, 40]
    for h, w in zip(headers, col_widths):
        pdf.cell(w, 10, h, border=1, align='C', fill=True)
    pdf.ln()

    for week in range(1, 5):
        pdf.set_font('kai', '', 11)
        pdf.set_fill_color(255, 255, 255)
        for w in col_widths:
            pdf.cell(w, 10, '', border=1, align='C', fill=True)
        # Week number
        pdf.set_xy(pdf.l_margin, pdf.get_y() - 10)
        pdf.cell(20, 10, f'第{week}周', align='C')
        pdf.ln()

    pdf.output(os.path.join(RESOURCES_DIR, '亲子阅读打卡记录表.pdf'))


if __name__ == '__main__':
    print('Generating PDF resources...')

    print('[1/9] 拼音字母卡...')
    generate_pinyin_cards()

    print('[2/9] 数字描红练习纸...')
    generate_number_tracing()

    print('[3/9] 10以内加减法练习册...')
    generate_arithmetic_workbook()

    print('[4/9] 舒尔特方格训练表...')
    generate_schulte_grid()

    print('[5/9] 常用汉字描红本...')
    generate_hanzi_tracing()

    print('[6/9] 英语字母描红卡...')
    generate_english_tracing()

    print('[7/9] 儿童作息打卡表...')
    generate_routine_chart()

    print('[8/9] 入学准备物品清单...')
    generate_school_checklist()

    print('[9/9] 亲子阅读打卡记录表...')
    generate_reading_log()

    print('\nAll PDFs generated in:', RESOURCES_DIR)
    for f in sorted(os.listdir(RESOURCES_DIR)):
        size_kb = os.path.getsize(os.path.join(RESOURCES_DIR, f)) / 1024
        print(f'  ✅ {f} ({size_kb:.1f} KB)')
