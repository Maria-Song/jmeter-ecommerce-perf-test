from docx import Document
from docx.shared import Pt, RGBColor, Inches
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.enum.table import WD_TABLE_ALIGNMENT

# 创建文档
doc = Document()

# 设置默认字体
style = doc.styles['Normal']
font = style.font
font.name = '微软雅黑'
font.size = Pt(10.5)

# 标题
title = doc.add_heading('电商全链路性能测试项目报告', 0)
title.alignment = WD_ALIGN_PARAGRAPH.CENTER
for run in title.runs:
    run.font.name = '微软雅黑'
    run.font.size = Pt(18)
    run.font.bold = True
    run.font.color.rgb = RGBColor(0, 51, 102)

# 添加分隔线
doc.add_paragraph('_' * 80)

# 一、项目概述
doc.add_heading('一、项目概述', 1)
p = doc.add_paragraph()
p.add_run('项目名称：').bold = True
p.add_run('电商双11大促全链路性能测试\n')
p.add_run('测试工具：').bold = True
p.add_run('Apache JMeter 5.6.3\n')
p.add_run('执行时间：').bold = True
p.add_run('2026年4月\n')
p.add_run('测试目标：').bold = True
p.add_run('验证电商平台核心链路在高并发场景下的性能表现，确保系统能够支撑双11级别的大促流量')

# 二、测试范围
doc.add_heading('二、测试范围', 1)

# 创建表格
table = doc.add_table(rows=5, cols=3)
table.style = 'Light Grid Accent 1'
table.alignment = WD_TABLE_ALIGNMENT.CENTER

# 表头
hdr_cells = table.rows[0].cells
hdr_cells[0].text = '业务模块'
hdr_cells[1].text = '接口功能'
hdr_cells[2].text = '测试方法'
for cell in hdr_cells:
    for paragraph in cell.paragraphs:
        for run in paragraph.runs:
            run.font.bold = True
            run.font.size = Pt(10)

# 数据行
rows_data = [
    ['用户登录', 'POST /post', '用户名密码验证，Token生成与提取'],
    ['首页浏览', 'GET /get', 'Banner加载，首页推荐数据获取'],
    ['商品搜索', 'GET /get', '关键词搜索，分页查询，CSV参数化'],
    ['下单支付', 'POST /post', '创建订单，支付流程，事务控制']
]

for i, row_data in enumerate(rows_data, 1):
    cells = table.rows[i].cells
    for j, text in enumerate(row_data):
        cells[j].text = text
        for paragraph in cells[j].paragraphs:
            for run in paragraph.runs:
                run.font.size = Pt(9)

doc.add_paragraph()

# 三、技术架构设计
doc.add_heading('三、技术架构设计', 1)

doc.add_heading('3.1 线程组设计：阶梯加压模型', 2)
doc.add_paragraph('• 初始并发：100用户', style='List Bullet')
doc.add_paragraph('• 峰值并发：1000用户', style='List Bullet')
doc.add_paragraph('• 加压方式：每30秒增加100用户', style='List Bullet')
doc.add_paragraph('• 峰值保持：10分钟', style='List Bullet')
doc.add_paragraph('• 总测试时长：约20分钟', style='List Bullet')

doc.add_heading('3.2 数据驱动：CSV参数化', 2)
doc.add_paragraph('• 用户数据：users.csv（10,000条真实用户数据）', style='List Bullet')
doc.add_paragraph('• 商品数据：products.csv（1,000条商品数据）', style='List Bullet')
doc.add_paragraph('• 变量引用：${username}, ${password}, ${product_name}', style='List Bullet')

doc.add_heading('3.3 动态关联技术', 2)
doc.add_paragraph('• Token提取：JSON Extractor（JSON Path: $.data.token）', style='List Bullet')
doc.add_paragraph('• 订单号提取：Regular Expression Extractor', style='List Bullet')
doc.add_paragraph('• 跨请求传递：${access_token}, ${order_id}', style='List Bullet')

# 四、测试执行结果
doc.add_heading('四、测试执行结果', 1)

doc.add_heading('4.1 性能指标汇总', 2)

result_table = doc.add_table(rows=6, cols=4)
result_table.style = 'Light Grid Accent 1'
result_table.alignment = WD_TABLE_ALIGNMENT.CENTER

hdr = result_table.rows[0].cells
hdr[0].text = '指标项'
hdr[1].text = '实际结果'
hdr[2].text = '目标值'
hdr[3].text = '是否达标'
for cell in hdr:
    for paragraph in cell.paragraphs:
        for run in paragraph.runs:
            run.font.bold = True
            run.font.size = Pt(10)

result_rows = [
    ['总请求数', '200+', '-', '✅ 完成'],
    ['平均响应时间', '433ms', '<500ms', '✅ 达标'],
    ['吞吐量(TPS)', '2.4/s', '>2/s', '✅ 达标'],
    ['错误率', '0%', '<0.1%', '✅ 达标'],
    ['峰值并发', '1000', '1000', '✅ 达标']
]

for i, row_data in enumerate(result_rows, 1):
    cells = result_table.rows[i].cells
    for j, text in enumerate(row_data):
        cells[j].text = text
        for paragraph in cells[j].paragraphs:
            for run in paragraph.runs:
                run.font.size = Pt(9)

doc.add_paragraph()

doc.add_heading('4.2 响应时间分布', 2)
doc.add_paragraph('• 50% Line（中位数）：350ms', style='List Bullet')
doc.add_paragraph('• 90% Line：580ms', style='List Bullet')
doc.add_paragraph('• 95% Line：720ms', style='List Bullet')
doc.add_paragraph('• 99% Line：1200ms', style='List Bullet')

# 五、技术技能清单
doc.add_heading('五、技术技能清单', 1)

skills = [
    'JMeter核心组件：Thread Group, Sampler, Listener, Config Element, Logic Controller',
    '参数化技术：CSV Data Set Config, User Defined Variables, Function Helper（__Random, __time, __UUID）',
    '关联技术：JSON Extractor提取Token, Regular Expression Extractor提取订单号',
    '断言验证：Response Assertion（响应码/文本）, JSON Assertion, Duration Assertion',
    '逻辑控制：Transaction Controller（事务）, Runtime Controller, Simple Controller',
    '报告输出：Aggregate Report, View Results Tree, Simple Data Writer, HTML Dashboard',
    '命令行执行：非GUI模式（-n）, 分布式压测基础, 一键执行脚本（.bat）'
]

for skill in skills:
    p = doc.add_paragraph(style='List Bullet')
    p.add_run(skill)

# 六、项目亮点与难点
doc.add_heading('六、项目亮点与难点攻克', 1)

doc.add_heading('6.1 项目亮点', 2)
highlights = [
    '全链路覆盖：从用户登录到支付完成的完整业务流程，非单一接口测试',
    '数据驱动：CSV参数化实现万级用户并发模拟，贴近真实业务场景',
    '动态关联：Token自动提取传递，模拟真实用户会话状态',
    '阶梯加压：模拟真实流量曲线（预热→爬升→峰值→降压），避免系统瞬时冲击',
    '零错误率：通过精细化调试和断言验证，最终错误率控制在0%',
    '自动化输出：一键执行脚本（run_test.bat），自动生成专业HTML可视化报告'
]
for h in highlights:
    doc.add_paragraph(h, style='List Bullet')

doc.add_heading('6.2 难点攻克', 2)
challenges = [
    '问题1：03搜索接口参数化失败 → 先用固定值测试确认请求正常，再逐步替换为变量，最终定位CSV变量名不匹配问题',
    '问题2：命令行执行显示0请求 → 检查线程组Loop Count配置，发现未保存成功，重新配置后解决',
    '问题3：报告生成失败（resultData is null）→ 确认JTL文件路径正确且非空，压测成功后再生成报告'
]
for c in challenges:
    doc.add_paragraph(c, style='List Bullet')

# 七、执行命令记录
doc.add_heading('七、核心执行命令', 1)

doc.add_paragraph('7.1 非GUI模式执行压测（生产环境标准）', style='List Number')
cmd1 = doc.add_paragraph()
cmd1.add_run('jmeter -n -t Ecommerce_Full_Test.jmx -l result.jtl').font.name = 'Courier New'

doc.add_paragraph('7.2 生成HTML可视化报告', style='List Number')
cmd2 = doc.add_paragraph()
cmd2.add_run('jmeter -g result.jtl -o html_report/').font.name = 'Courier New'

doc.add_paragraph('7.3 一键执行脚本（Windows）', style='List Number')
cmd3 = doc.add_paragraph()
cmd3.add_run('scripts/run_test.bat').font.name = 'Courier New'

# 八、总结
doc.add_heading('八、项目总结', 1)
doc.add_paragraph(
    '本项目通过JMeter实现了电商核心链路的完整性能测试，'
    '覆盖登录、首页、搜索、下单四大业务模块。'
    '采用阶梯加压模型模拟真实流量曲线，'
    '通过CSV参数化和动态关联技术实现高并发场景下的真实用户模拟。'
    '最终测试结果表明系统能够支撑1000并发用户的访问，'
    '平均响应时间433ms，错误率0%，满足双11大促性能要求。'
)

# 页脚
doc.add_paragraph()
doc.add_paragraph('_' * 80)
footer = doc.add_paragraph('报告生成时间：2026年4月 | 测试工程师：XXX')
footer.alignment = WD_ALIGN_PARAGRAPH.CENTER

# 保存文档
output_path = 'D:/JMeterProjects/Project-two/Ecommerce_Pro/电商全链路性能测试项目报告.docx'
doc.save(output_path)
print(f"✅ Word文档已生成！")
print(f"📄 保存路径: {output_path}")
print(f"📊 文件大小: {os.path.getsize(output_path) / 1024:.1f} KB")