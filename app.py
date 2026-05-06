import streamlit as st
import base64
import os

# ─── 页面配置 ───
st.set_page_config(
    page_title="思界教育 | 培养真正的判断力",
    page_icon="🧠",
    layout="wide",
    initial_sidebar_state="collapsed",
)

# ─── 公司信息 ───
COMPANY = {
    "name": "思界教育",
    "slogan": "培养真正的判断力",
    "subtitle": "不只是提高分数，更是训练思考",
    "location": "邯郸 · 恒大翡翠华庭 商业楼",
    "wechat": "mindspheresupport",
    "website": "mindsphere.art",
    "contact": {
        "微信": "mindspheresupport",
        "官网": "mindsphere.art",
        "诊断测试": "https://mindsphere.website",
        "智能客服": "https://mindsphere-bot.onrender.com",
    },
}

COURSES = [
    {
        "id": "reading-lab",
        "name": "思辨阅读能力实验室",
        "emoji": "📖",
        "age": "小学 3-4 年级",
        "price": "¥2,280",
        "hours": "12 次课 × 90 分钟",
        "size": "8-12 人小班",
        "schedule": "滚动开班",
        "tag": "思辨",
        "description": "从\"读故事\"到\"读出问题\"，培养早期批判性思维",
        "highlights": [
            "信息甄别：区分事实与观点",
            "结构拆解：预测、推理、总结",
            "多元视角：从不同人物角度看问题",
        ],
    },
    {
        "id": "pbl-citizen",
        "name": "世界小公民 PBL 计划",
        "emoji": "🌍",
        "age": "小学 4-6 年级",
        "price": "¥3,280",
        "hours": "4 周（每周 2 次 × 3 小时）",
        "size": "8-12 人混龄小班",
        "schedule": "暑假 6 月中旬起",
        "tag": "PBL",
        "description": "用全球视野解决真实问题，暑假沉浸式项目制学习",
        "highlights": [
            "解决全球塑料污染等真实议题",
            "扮演多国青年志愿者，多元视角对话",
            "英文项目展示，国际志愿者参与",
        ],
    },
    {
        "id": "exam-reading",
        "name": "中考英语阅读思维课",
        "emoji": "📝",
        "age": "初二~初三（英语 70-100 分）",
        "price": "¥2,280",
        "hours": "12 次课 × 90 分钟",
        "size": "8-12 人小班",
        "schedule": "滚动开班",
        "tag": "应试+思维",
        "description": "不是做题，是学会读——从思维层面突破阅读瓶颈",
        "highlights": [
            "题型识别 + 高频考点，3秒判断考什么",
            "关键信息定位，做题速度提升 30-40%",
            "陷阱识别 + 思维复盘，不再凭感觉选答案",
        ],
        "guarantee": "12 次后无明显提升可免费重学",
    },
    {
        "id": "critical-writing",
        "name": "批判性思维与写作",
        "emoji": "✍️",
        "age": "初中后期 ~ 高中",
        "price": "¥3,680",
        "hours": "6 周（12 次课 × 90 分钟）",
        "size": "8-12 人小班",
        "schedule": "滚动开班",
        "tag": "写作",
        "description": "AI时代最值钱的能力——从讲故事到论证，学会真正写作",
        "highlights": [
            "认识真正论点：从\"我觉得\"到\"因为...所以...\"",
            "构建论证链条：证据、数据、案例、逻辑推理",
            "多稿制写作：初稿→修改→润色，一对一个性化反馈",
        ],
    },
    {
        "id": "global-solver",
        "name": "全球视野复杂问题解决者",
        "emoji": "🧩",
        "age": "初三 ~ 高三",
        "price": "¥4,280",
        "hours": "12 周（每周 1-2 次 × 3 小时）",
        "size": "8-10 人精英小班",
        "schedule": "秋季班 9 月 / 春季班 2 月",
        "tag": "旗舰课",
        "description": "CEO级别的能力养成——系统思维、多视角、决策力",
        "highlights": [
            "5种系统化思维方式：系统思维、多视角、证据驱动、实践转化、反思迭代",
            "真实全球问题项目：调研、设计、执行、展示全流程",
            "行业专家反馈 + TED风格演讲 + 论文产出",
        ],
        "featured": True,
    },
    {
        "id": "ppt-workshop",
        "name": "PPT 工作坊",
        "emoji": "🎨",
        "age": "高一 ~ 大学二年级",
        "price": "¥1,450 ~ ¥1,800",
        "hours": "6 讲（共 18 小时）",
        "size": "16 人（分两班）",
        "schedule": "秋季班 10 月 / 春季班 3 月",
        "tag": "技能",
        "description": "大学精英生存指南——用金字塔原理和视觉设计做专业呈现",
        "highlights": [
            "金字塔原理：一个想法，几个支撑点",
            "专业领域定向：法学、艺术、科研、商业任选",
            "两稿制 + 舞台呈现 + 评委点评 + 录像留存",
        ],
        "bonus": "赠送 LaTeX Beamer 工坊 + 10 个专业模板",
    },
]

STUDY_TOURS = [
    {
        "name": "艺术文化沉浸线",
        "route": "法国 → 意大利 → 西班牙",
        "theme": "从文艺复兴到现代艺术",
        "price": "¥22,999 起",
        "days": "14 天",
        "highlights": ["卢浮宫绘画分析课", "佛罗伦萨美术学院素描工坊", "高迪建筑讨论", "参访艺术家工作室"],
    },
    {
        "name": "自然探索线",
        "route": "克罗地亚 → 斯洛文尼亚 → 奥地利",
        "theme": "地质、生态、环保",
        "price": "¥19,999 起",
        "days": "12 天",
    },
    {
        "name": "历史文明线",
        "route": "德国 → 奥地利 → 匈牙利",
        "theme": "中欧历史与政治演变",
        "price": "¥21,999 起",
        "days": "12 天",
    },
    {
        "name": "地中海文化线",
        "route": "葡萄牙 → 希腊 → 意大利",
        "theme": "古代文明与现代融合",
        "price": "¥23,999 起",
        "days": "13 天",
    },
    {
        "name": "设计与创意线",
        "route": "荷兰 → 比利时 → 北欧",
        "theme": "极简设计与创意产业",
        "price": "¥21,999 起",
        "days": "11 天",
    },
    {
        "name": "完全定制线",
        "route": "最多 8 个国家",
        "theme": "完全定制",
        "price": "¥39,999 起",
        "days": "最多 14 天",
        "featured": True,
    },
]

FAQ = [
    ("报了课成绩一定会上升吗？", "我们承诺的是\"思维方式的改变\"。孩子配合投入，成绩肯定会提升。我们关注的是长远的学习能力和判断力。"),
    ("为什么价格比传统补习高？", "每个班最多 12 人，保证每个孩子得到充分的关注和个性化反馈。我们教的是能力，不是答题技巧。"),
    ("孩子跟不上怎么办？", "每堂课后都有反馈跟踪，跟不上会及时调整教学节奏。课程成果未达标可免费重学。"),
    ("怎么判断适不适合我的孩子？", "建议先参加 PBL 家长沙龙（¥99），了解思界的理念和教学方法后再做决定。"),
]

# ─── 判断力测试题库 ───
DIAG_QUESTIONS = [
    {"id": 1, "dimension": "信息甄别",
     "question": "你的朋友说：\"这款手机销量第一，所以它是最好的手机。\" 以下哪个分析最准确？",
     "options": ["他说得对，销量高肯定好", "销量高只能说明买的人多，不等于最好，还需要看评价、性能等", "销量第一可能是价格便宜，不一定质量好", "销量和好坏没有关系，不用在意"],
     "correct": 1,
     "explain": "销量高只能说明市场表现好，但\"最好\"需要综合性能、用户口碑、性价比等多维度判断。这是典型的\"以偏概全\"逻辑谬误。"},
    {"id": 2, "dimension": "信息甄别",
     "question": "刷到一条新闻：\"震惊！某市所有中小学生近视率100%！\" 你应该怎么做？",
     "options": ["马上转发到家长群提醒大家", "先看发布来源是否权威，再查是否有官方数据支持", "100%肯定不对，直接忽略", "既然有人发肯定有依据，先信了"],
     "correct": 1,
     "explain": "\"100%\"这种绝对化表述本身就是警示信号。正确做法是先核实来源和官方数据，不轻信、不盲转。"},
    {"id": 3, "dimension": "逻辑推理",
     "question": "如果\"所有A都是B\"，\"有些B是C\"，那么以下哪个结论一定正确？",
     "options": ["所有A都是C", "有些A是C", "有些C是A", "以上都不一定正确"],
     "correct": 3,
     "explain": "A⊆B 且 B∩C≠∅，不能推出 A 和 C 有任何确定关系。这是逻辑学中的经典三段论陷阱。"},
    {"id": 4, "dimension": "逻辑推理",
     "question": "小明说：\"我上次没复习考了60分，这次复习了考了80分，所以复习提高了20分。\" 这段话有什么问题？",
     "options": ["完全正确，复习确实有用", "没有考虑试卷难度是否一样", "20分不算提高", "他没说复习了多久"],
     "correct": 1,
     "explain": "两次考试的难度可能不同，不能简单归因于复习。这是\"混淆变量\"的逻辑错误。"},
    {"id": 5, "dimension": "多元视角",
     "question": "关于\"学校应不应该禁止手机\"，以下哪个做法最能体现多元视角？",
     "options": ["听校长的意见，他是管理者", "听家长的意见，他们最关心孩子", "分别采访学生、老师、家长、教育专家，整理各方观点后再分析", "看国外是怎么做的，直接照搬"],
     "correct": 2,
     "explain": "好的判断需要综合多方利益相关者的视角，每个群体有不同的考量。"},
    {"id": 6, "dimension": "多元视角",
     "question": "两个同学吵架：A说\"B偷了我的笔\"，B说\"我根本没拿\"。你会怎么判断？",
     "options": ["相信A，因为他平时很诚实", "相信B，因为没有证据", "问清楚笔的特征、丢失时间、有没有目击者再判断", "让他们自己解决，不掺和"],
     "correct": 2,
     "explain": "好的判断不是\"站队\"，而是收集信息、还原事实。在信息不足时应主动寻找更多证据。"},
    {"id": 7, "dimension": "论证判断",
     "question": "以下哪个论证最有说服力？",
     "options": ["\"很多同学都在上补习班，所以你也应该上\"", "\"根据教育部2023年调查，参加课外阅读项目的学生逻辑推理能力平均高出23%，所以建议加强阅读训练\"", "\"不上补习班就会落后，这是常识\"", "\"我邻居家的孩子上了补习班成绩变好了\""],
     "correct": 1,
     "explain": "好的论证需要可靠的数据来源和因果关系。选项B提供了具体数据和研究来源。"},
    {"id": 8, "dimension": "论证判断",
     "question": "\"如果我们允许学生在课堂上用手机查资料，那他们就会整天玩手机，课堂纪律就全乱了。\" 这段推理有什么问题？",
     "options": ["合理的逻辑推演", "滑坡谬误——把一个小可能夸大成灾难性后果", "事实陈述", "经验之谈"],
     "correct": 1,
     "explain": "这是典型的\"滑坡谬误\"：从\"允许查资料\"直接跳到\"课堂全乱\"，跳过了大量中间可能性。"},
]

DIAG_DIMENSIONS = {
    "信息甄别": {"icon": "🔍", "desc": "区分事实与观点、识别信息真伪的能力"},
    "逻辑推理": {"icon": "🧮", "desc": "发现逻辑漏洞、进行严谨推理的能力"},
    "多元视角": {"icon": "👥", "desc": "从多角度看问题、理解不同立场的能力"},
    "论证判断": {"icon": "⚖️", "desc": "评估论证质量、识别谬误的能力"},
}

DIAG_RECOMMENDATIONS = [
    {"min_score": 0, "max_score": 3, "level": "萌芽期", "emoji": "🌱",
     "title": "判断力刚刚萌芽",
     "desc": "孩子目前比较依赖直觉和外界信息，需要系统训练批判性思维的基础能力。",
     "courses": ["思辨阅读能力实验室", "世界小公民 PBL 计划"]},
    {"min_score": 4, "max_score": 5, "level": "成长期", "emoji": "🌿",
     "title": "有一定判断意识，但不稳定",
     "desc": "孩子能意识到问题，但容易被逻辑陷阱迷惑，需要针对性强化训练。",
     "courses": ["中考英语阅读思维课", "批判性思维与写作"]},
    {"min_score": 6, "max_score": 7, "level": "进阶期", "emoji": "🌳",
     "title": "具备不错的判断力基础",
     "desc": "孩子有较好的思辨意识，但在复杂问题和多元视角上还有提升空间。",
     "courses": ["批判性思维与写作", "全球视野复杂问题解决者"]},
    {"min_score": 8, "max_score": 8, "level": "优秀", "emoji": "🏆",
     "title": "判断力非常出色！",
     "desc": "孩子的批判性思维已经超过同龄人水平，适合挑战更高阶的思维训练。",
     "courses": ["全球视野复杂问题解决者", "PPT 工作坊"]},
]

# ─── CSS 样式 ───
st.markdown("""
<style>
    @import url('https://fonts.googleapis.com/css2?family=Noto+Sans+SC:wght@300;400;500;700;900&display=swap');

    * { font-family: 'Noto Sans SC', sans-serif; }

    .main > div { padding: 0 1rem; }

    /* Hero Section */
    .hero {
        text-align: center;
        padding: 4rem 1rem 3rem;
        background: linear-gradient(135deg, #0a1628 0%, #1a2a4a 50%, #0d2137 100%);
        border-radius: 24px;
        margin-bottom: 2.5rem;
        position: relative;
        overflow: hidden;
    }
    .hero::before {
        content: '';
        position: absolute;
        top: -50%;
        left: -50%;
        width: 200%;
        height: 200%;
        background: radial-gradient(circle at 30% 50%, rgba(59,130,246,0.08) 0%, transparent 50%),
                    radial-gradient(circle at 70% 50%, rgba(147,51,234,0.06) 0%, transparent 50%);
        animation: pulse 8s ease-in-out infinite;
    }
    @keyframes pulse {
        0%, 100% { transform: scale(1); opacity: 0.5; }
        50% { transform: scale(1.1); opacity: 1; }
    }
    .hero h1 {
        font-size: 3.2rem;
        font-weight: 900;
        background: linear-gradient(135deg, #60a5fa, #a78bfa, #60a5fa);
        background-size: 200% 200%;
        -webkit-background-clip: text;
        -webkit-text-fill-color: transparent;
        animation: gradient 4s ease infinite;
        margin-bottom: 0.5rem;
        position: relative;
    }
    @keyframes gradient {
        0%, 100% { background-position: 0% 50%; }
        50% { background-position: 100% 50%; }
    }
    .hero .subtitle {
        font-size: 1.3rem;
        color: rgba(255,255,255,0.7);
        font-weight: 300;
        margin-bottom: 1rem;
        position: relative;
    }
    .hero .location {
        color: rgba(255,255,255,0.5);
        font-size: 0.9rem;
        position: relative;
    }

    /* Section Titles */
    .section-title {
        font-size: 2rem;
        font-weight: 700;
        margin: 2.5rem 0 1.5rem;
        padding-bottom: 0.5rem;
        border-bottom: 3px solid #3b82f6;
        display: inline-block;
    }
    .section-subtitle {
        color: #6b7280;
        font-size: 1rem;
        margin-top: -1rem;
        margin-bottom: 2rem;
    }

    /* Philosophy Cards */
    .philosophy-grid {
        display: grid;
        grid-template-columns: repeat(auto-fit, minmax(240px, 1fr));
        gap: 1.5rem;
        margin: 2rem 0;
    }
    .phil-card {
        background: linear-gradient(135deg, #f8fafc, #eef2ff);
        border: 1px solid #e2e8f0;
        border-radius: 16px;
        padding: 1.8rem;
        transition: transform 0.2s;
    }
    .phil-card:hover { transform: translateY(-3px); }
    .phil-card .icon { font-size: 2rem; margin-bottom: 0.5rem; }
    .phil-card h3 { font-size: 1.1rem; font-weight: 700; margin-bottom: 0.3rem; }
    .phil-card p { color: #6b7280; font-size: 0.9rem; line-height: 1.5; }

    /* Course Cards */
    .course-card {
        border: 1px solid #e5e7eb;
        border-radius: 20px;
        padding: 1.8rem;
        background: white;
        box-shadow: 0 1px 3px rgba(0,0,0,0.04);
        transition: all 0.25s ease;
        height: 100%;
        position: relative;
    }
    .course-card:hover {
        box-shadow: 0 8px 30px rgba(0,0,0,0.08);
        transform: translateY(-4px);
        border-color: #93c5fd;
    }
    .course-card.featured {
        border: 2px solid #3b82f6;
        background: linear-gradient(135deg, #f0f7ff, #eef2ff);
    }
    .course-card .badge {
        display: inline-block;
        background: #dbeafe;
        color: #1d4ed8;
        font-size: 0.75rem;
        font-weight: 600;
        padding: 0.2rem 0.7rem;
        border-radius: 20px;
        margin-bottom: 0.5rem;
    }
    .course-card .badge.featured-badge {
        background: #3b82f6;
        color: white;
    }
    .course-card h3 {
        font-size: 1.3rem;
        font-weight: 700;
        margin-bottom: 0.3rem;
    }
    .course-card .meta {
        color: #6b7280;
        font-size: 0.85rem;
        margin: 0.3rem 0 0 0;
    }
    .course-card .meta + .meta {
        margin-top: 0.15rem;
    }
    .course-card .meta-line {
        display: flex;
        align-items: center;
        gap: 0.4rem;
        color: #6b7280;
        font-size: 0.85rem;
        margin: 0.2rem 0;
        line-height: 1.4;
    }
    .course-card .meta-line .icon {
        flex-shrink: 0;
        width: 1.2rem;
        text-align: center;
    }
    .course-card .schedule-section {
        margin-top: 0.8rem;
        padding: 0.6rem 0.8rem;
        background: #f8fafc;
        border-radius: 8px;
        color: #4b5563;
        font-size: 0.85rem;
        display: flex;
        align-items: center;
        gap: 0.4rem;
    }
    .course-card .price {
        font-size: 1.5rem;
        font-weight: 800;
        color: #1e40af;
        margin: 0.8rem 0;
    }
    .course-card .desc {
        color: #374151;
        font-size: 0.95rem;
        line-height: 1.5;
        margin-bottom: 0.8rem;
    }
    .course-card ul {
        list-style: none;
        padding: 0;
        margin: 0;
    }
    .course-card li {
        font-size: 0.85rem;
        color: #4b5563;
        padding: 0.25rem 0;
        padding-left: 1.2rem;
        position: relative;
    }
    .course-card li::before {
        content: '✦';
        position: absolute;
        left: 0;
        color: #3b82f6;
        font-size: 0.7rem;
    }
    .course-card .guarantee {
        margin-top: 0.8rem;
        font-size: 0.8rem;
        color: #059669;
        font-weight: 500;
    }
    .course-card .bonus {
        margin-top: 0.5rem;
        font-size: 0.8rem;
        color: #7c3aed;
        font-weight: 500;
    }

    /* Tour Cards */
    .tour-card {
        border: 1px solid #e5e7eb;
        border-radius: 16px;
        padding: 1.5rem;
        background: white;
        transition: all 0.2s;
        height: 100%;
    }
    .tour-card:hover {
        border-color: #fbbf24;
        box-shadow: 0 4px 20px rgba(0,0,0,0.06);
    }
    .tour-card.featured {
        border: 2px solid #f59e0b;
        background: #fffbeb;
    }
    .tour-card h4 { font-size: 1.1rem; font-weight: 700; }
    .tour-card .route { color: #6b7280; font-size: 0.85rem; }
    .tour-card .theme { color: #374151; font-size: 0.9rem; margin: 0.3rem 0; }
    .tour-card .price { font-weight: 700; color: #d97706; }
    .tour-card li { font-size: 0.8rem; color: #4b5563; }

    /* Comparison Table */
    .comparison {
        background: #f8fafc;
        border-radius: 16px;
        padding: 1.5rem 2rem;
        margin: 1.5rem 0;
        border: 1px solid #e2e8f0;
    }
    .comparison table { width: 100%; border-collapse: collapse; }
    .comparison th {
        text-align: left;
        padding: 0.8rem 1rem;
        font-weight: 700;
        border-bottom: 2px solid #e2e8f0;
    }
    .comparison td {
        padding: 0.8rem 1rem;
        border-bottom: 1px solid #e2e8f0;
        vertical-align: top;
    }
    .comparison tr:last-child td { border-bottom: none; }
    .comparison .traditional { color: #ef4444; }
    .comparison .mindsphere { color: #3b82f6; }

    /* FAQ */
    .faq-item {
        border: 1px solid #e5e7eb;
        border-radius: 12px;
        padding: 1.2rem 1.5rem;
        margin-bottom: 0.8rem;
        background: white;
    }
    .faq-item .q { font-weight: 700; color: #1e293b; margin-bottom: 0.3rem; }
    .faq-item .a { color: #4b5563; font-size: 0.95rem; line-height: 1.6; }

    /* Contact Card */
    .contact-card {
        background: linear-gradient(135deg, #0a1628, #1a2a4a);
        border-radius: 20px;
        padding: 2.5rem;
        text-align: center;
        color: white;
        margin: 2rem 0;
    }
    .contact-card h2 { font-size: 1.8rem; font-weight: 700; margin-bottom: 0.5rem; }
    .contact-card p { color: rgba(255,255,255,0.7); }
    .contact-item {
        display: inline-block;
        background: rgba(255,255,255,0.1);
        border: 1px solid rgba(255,255,255,0.15);
        border-radius: 12px;
        padding: 0.8rem 1.5rem;
        margin: 0.4rem;
        font-size: 0.95rem;
    }
    .contact-item strong { color: #93c5fd; }

    /* Step Flow */
    .step-flow {
        display: flex;
        justify-content: center;
        flex-wrap: wrap;
        gap: 0;
        margin: 2rem 0;
    }
    .step {
        background: #f8fafc;
        border: 1px solid #e2e8f0;
        border-radius: 12px;
        padding: 1.2rem 2rem;
        text-align: center;
        flex: 1;
        min-width: 180px;
        position: relative;
    }
    .step .num {
        display: inline-flex;
        width: 32px;
        height: 32px;
        background: #3b82f6;
        color: white;
        border-radius: 50%;
        align-items: center;
        justify-content: center;
        font-weight: 700;
        font-size: 0.9rem;
        margin-bottom: 0.3rem;
    }
    .step h4 { font-size: 1rem; font-weight: 700; margin: 0.3rem 0; }
    .step p { color: #6b7280; font-size: 0.8rem; margin: 0; }

    /* Footer */
    .footer {
        text-align: center;
        color: #9ca3af;
        font-size: 0.8rem;
        padding: 2rem 0;
        border-top: 1px solid #e5e7eb;
        margin-top: 3rem;
    }

    /* Age filter pills */
    .pill-container {
        display: flex;
        flex-wrap: wrap;
        gap: 0.5rem;
        margin-bottom: 1.5rem;
    }

    /* Responsive fixes */
    @media (max-width: 768px) {
        .hero h1 { font-size: 2rem; }
        .hero { padding: 2rem 1rem; }
        .section-title { font-size: 1.5rem; }
    }
</style>
""", unsafe_allow_html=True)


# ─── 导航 ───
nav = st.sidebar.radio(
    "导航",
    ["🏠 首页", "🧪 判断力诊断", "📚 课程体系", "✈️ 欧洲游学", "❓ 常见问题", "📞 联系我们"],
    label_visibility="collapsed",
)

# ────────────────────────────────────────────
# 页面 1: 首页
# ────────────────────────────────────────────
if nav == "🏠 首页":
    st.markdown(f"""
    <div class="hero">
        <h1>{COMPANY['name']}</h1>
        <div class="subtitle">{COMPANY['slogan']} · {COMPANY['subtitle']}</div>
        <div class="location">📍 {COMPANY['location']}</div>
    </div>
    """, unsafe_allow_html=True)

    # ─── 核心理念 ───
    st.markdown('<div class="section-title">🧠 我们的理念</div>', unsafe_allow_html=True)
    st.markdown('<div class="section-subtitle">传统教"答案"，思界教"能力"</div>', unsafe_allow_html=True)

    col1, col2, col3, col4 = st.columns(4)
    with col1:
        st.markdown("""
        <div class="phil-card">
            <div class="icon">🎯</div>
            <h3>训练判断力</h3>
            <p>不是提高分数，而是学会独立思考和做决定的能力</p>
        </div>
        """, unsafe_allow_html=True)
    with col2:
        st.markdown("""
        <div class="phil-card">
            <div class="icon">🔍</div>
            <h3>思辨驱动</h3>
            <p>从"背答案"到"理解逻辑"，让思考成为本能</p>
        </div>
        """, unsafe_allow_html=True)
    with col3:
        st.markdown("""
        <div class="phil-card">
            <div class="icon">🌍</div>
            <h3>全球视野</h3>
            <p>用真实世界的问题做教材，培养国际公民意识</p>
        </div>
        """, unsafe_allow_html=True)
    with col4:
        st.markdown("""
        <div class="phil-card">
            <div class="icon">👥</div>
            <h3>小班深耕</h3>
            <p>每个班最多 12 人，关注每个孩子的思维成长</p>
        </div>
        """, unsafe_allow_html=True)

    # ─── 对比 ───
    st.markdown('<div class="section-title">⚖️ 思界 vs 传统教育</div>', unsafe_allow_html=True)
    st.markdown("""
    <div class="comparison">
    <table>
        <tr><th>维度</th><th class="traditional">传统教育</th><th class="mindsphere">思界教育</th></tr>
        <tr><td><strong>教学目标</strong></td><td class="traditional">提高分数</td><td class="mindsphere">训练判断力</td></tr>
        <tr><td><strong>学习方式</strong></td><td class="traditional">做题 → 背答案</td><td class="mindsphere">思考 → 理解逻辑</td></tr>
        <tr><td><strong>衡量标准</strong></td><td class="traditional">考试成绩</td><td class="mindsphere">独立思考能力</td></tr>
        <tr><td><strong>班级规模</strong></td><td class="traditional">30-50 人大班</td><td class="mindsphere">8-12 人小班</td></tr>
        <tr><td><strong>长期效果</strong></td><td class="traditional">高分但无思想</td><td class="mindsphere">能判断人生方向</td></tr>
    </table>
    </div>
    """, unsafe_allow_html=True)

    # ─── 课程概览 ───
    st.markdown('<div class="section-title">📚 课程体系一览</div>', unsafe_allow_html=True)
    st.markdown('<div class="section-subtitle">从小学到大学，覆盖思辨能力培养全阶段</div>', unsafe_allow_html=True)

    course_overview = [
        ("📖", "思辨阅读能力实验室", "小学3-4年级", "¥2,280"),
        ("🌍", "世界小公民 PBL 计划", "小学4-6年级", "¥3,280"),
        ("📝", "中考英语阅读思维课", "初二~初三", "¥2,280"),
        ("✍️", "批判性思维与写作", "初中后期~高中", "¥3,680"),
        ("🧩", "全球视野复杂问题解决者", "初三~高三", "¥4,280"),
        ("🎨", "PPT 工作坊", "高一~大二", "¥1,450~1,800"),
    ]
    for emoji, name, age, price in course_overview:
        cols = st.columns([1, 4, 3, 2])
        cols[0].markdown(f"<div style='font-size:1.5rem;text-align:center;padding:0.5rem'>{emoji}</div>", unsafe_allow_html=True)
        cols[1].markdown(f"<div style='padding:0.5rem'><strong>{name}</strong></div>", unsafe_allow_html=True)
        cols[2].markdown(f"<div style='padding:0.5rem;color:#6b7280'>{age}</div>", unsafe_allow_html=True)
        cols[3].markdown(f"<div style='padding:0.5rem;font-weight:700;color:#1e40af'>{price}</div>", unsafe_allow_html=True)
        if course_overview.index((emoji, name, age, price)) < len(course_overview) - 1:
            st.markdown("<hr style='margin:0;border-color:#f0f0f0'>", unsafe_allow_html=True)

    # ─── 三步行动 ───
    st.markdown('<div class="section-title">🚀 三步开始</div>', unsafe_allow_html=True)
    st.markdown("""
    <div class="step-flow">
        <div class="step">
            <div class="num">1</div>
            <h4>了解思界</h4>
            <p>参加 PBL 家长沙龙（¥99）</p>
        </div>
        <div class="step" style="border-left:none;border-right:none;border-radius:0;">
            <div class="num">2</div>
            <h4>选择课程</h4>
            <p>根据孩子年龄和学习目标</p>
        </div>
        <div class="step">
            <div class="num">3</div>
            <h4>投入与改变</h4>
            <p>没有速成，但一旦开始<br>孩子会发现"原来我可以这样想"</p>
        </div>
    </div>
    """, unsafe_allow_html=True)


# ────────────────────────────────────────────
# 页面 2: 课程体系
# ────────────────────────────────────────────
elif nav == "📚 课程体系":
    st.markdown(f'<div class="section-title">📚 课程体系</div>', unsafe_allow_html=True)
    st.markdown('<div class="section-subtitle">按年龄段选择最适合孩子的课程</div>', unsafe_allow_html=True)

    age_filter = st.selectbox(
        "按年龄段筛选",
        ["全部", "小学 3-4 年级", "小学 4-6 年级", "初二~初三", "初中后期~高中", "初三~高三", "高一~大二"],
    )

    filtered = [c for c in COURSES if age_filter == "全部" or age_filter in c["age"]]
    st.markdown('<div style="height:0.8rem;"></div>', unsafe_allow_html=True)

    for i in range(0, len(filtered), 2):
        cols = st.columns(2)
        for j in range(2):
            if i + j < len(filtered):
                c = filtered[i + j]
                featured_class = " featured" if c.get("featured") else ""
                badge_html = f'<span class="badge featured-badge">⭐ 旗舰课</span>' if c.get("featured") else f'<span class="badge">{c["tag"]}</span>'
                guarantee_html = f'<div class="guarantee">✅ {c["guarantee"]}</div>' if c.get("guarantee") else ""
                bonus_html = f'<div class="bonus">🎁 {c["bonus"]}</div>' if c.get("bonus") else ""
                highlights = "".join(f"<li>{h}</li>" for h in c["highlights"])

                with cols[j]:
                    card_html = (
                        '<div class="course-card' + featured_class + '">'
                        + '<div style="font-size:2rem;margin-bottom:0.3rem;">' + c["emoji"] + '</div>'
                        + badge_html
                        + '<h3>' + c["name"] + '</h3>'
                        + '<div class="meta-line"><span class="icon">👤</span>' + c["age"] + '</div>'
                        + '<div class="meta-line"><span class="icon">⏱</span>' + c["hours"] + '<span style="margin:0 0.3rem;color:#d1d5db;">·</span> 👥 ' + c["size"] + '</div>'
                        + '<div class="price">' + c["price"] + '</div>'
                        + '<div class="desc">' + c["description"] + '</div>'
                        + '<ul>' + highlights + '</ul>'
                        + guarantee_html
                        + bonus_html
                        + '<div class="schedule-section">📅 ' + c["schedule"] + '</div>'
                        + '</div>'
                    )
                    st.markdown(card_html, unsafe_allow_html=True)
        st.write("")

    # ─── 完整的年龄路径 ───
    st.markdown('<div class="section-title" style="margin-top:3rem;">🗺️ 学习成长路径</div>', unsafe_allow_html=True)
    st.markdown('<div class="section-subtitle">从小学到大学，一步一个台阶</div>', unsafe_allow_html=True)

    path_data = [
        ("📖", "思辨阅读能力实验室", "¥2,280", "小学 3-4 年级", ""),
        ("🌍", "世界小公民 PBL 计划", "¥3,280", "小学 4-6 年级", ""),
        ("📝", "中考英语阅读思维课", "¥2,280", "初二~初三", ""),
        ("✍️", "批判性思维与写作", "¥3,680", "初中后期~高中", ""),
        ("🧩", "全球视野复杂问题解决者", "¥4,280", "初三~高三", "⭐ 旗舰"),
        ("🎨", "PPT 工作坊", "¥1,450~1,800", "高一~大二", "🎁"),
    ]
    path_html = '<div style="display:flex;flex-wrap:wrap;align-items:center;justify-content:center;gap:0;margin:1.5rem 0;">'
    for i, (emoji, name, price, age, tag) in enumerate(path_data):
        bg = 'background:#f0f7ff;border-color:#3b82f6;' if tag else ''
        tag_h = ''
        if tag:
            tag_h = '<div style="color:#3b82f6;font-size:0.7rem;font-weight:600;margin-top:0.3rem;">' + tag + '</div>'
        card = '<div style="flex:1;min-width:100px;text-align:center;padding:1rem 0.5rem;background:white;border:1px solid #e5e7eb;border-radius:12px;' + bg + '">'
        card += '<div style="font-size:1.8rem;">' + emoji + '</div>'
        card += '<div style="font-weight:700;font-size:0.75rem;margin:0.3rem 0;line-height:1.2;">' + name + '</div>'
        card += '<div style="color:#6b7280;font-size:0.65rem;">' + age + '</div>'
        card += '<div style="color:#1e40af;font-weight:700;font-size:0.8rem;">' + price + '</div>'
        card += tag_h
        card += '</div>'
        path_html += card
        if i < len(path_data) - 1:
            path_html += '<div style="font-size:1.8rem;color:#d1d5db;padding:0 0.2rem;flex-shrink:0;">→</div>'
    path_html += '</div>'
    st.markdown(path_html, unsafe_allow_html=True)

    # ─── 家长资源 ───
    st.markdown('<div class="section-title" style="margin-top:3rem;">👨‍👩‍👧‍👦 家长资源</div>', unsafe_allow_html=True)
    p_col1, p_col2 = st.columns(2)
    with p_col1:
        st.markdown("""
        <div class="course-card">
            <div style="font-size:2rem;margin-bottom:0.3rem;">☕</div>
            <h3>PBL 家长沙龙</h3>
            <div class="price">¥99</div>
            <div class="desc">了解思界教育理念，体验 PBL 学习方法，判断是否适合您的孩子。</div>
            <div class="meta">👤 所有家长 · ⏱ 单次活动</div>
        </div>
        """, unsafe_allow_html=True)
    with p_col2:
        st.markdown("""
        <div class="course-card">
            <div style="font-size:2rem;margin-bottom:0.3rem;">💭</div>
            <h3>上万补课，思维反而空心</h3>
            <div class="desc">为什么大量补习可能让孩子失去独立思考的能力？思界教育理念深度解读。</div>
            <div class="meta">📄 免费阅读理念文章</div>
        </div>
        """, unsafe_allow_html=True)

    # ─── 免费测试 ───
    st.markdown("""
    <div style="background:linear-gradient(135deg,#eef2ff,#e0e7ff);border-radius:16px;padding:1.5rem 2rem;
                text-align:center;margin:2rem 0;border:1px solid #c7d2fe;">
        <div style="font-size:2rem;margin-bottom:0.3rem;">🧪</div>
        <h3 style="font-weight:700;color:#1e3a5f;">3 分钟诊断测试</h3>
        <p style="color:#4b5563;">免费测试孩子的判断力和思维方式，结果即时生成</p>
        <a href="https://mindsphere.website" target="_blank" style="display:inline-block;background:#3b82f6;
            color:white;padding:0.6rem 2rem;border-radius:10px;text-decoration:none;font-weight:600;margin-top:0.5rem;">
            开始测试 →
        </a>
    </div>
    """, unsafe_allow_html=True)


# ────────────────────────────────────────────
# 页面 3: 欧洲游学
# ────────────────────────────────────────────
elif nav == "✈️ 欧洲游学":
    st.markdown(f'<div class="section-title">✈️ 欧洲沉浸式文化游学</div>', unsafe_allow_html=True)
    st.markdown('<div class="section-subtitle">用真实世界做教材，10-16 岁 · 6-8 人小班</div>', unsafe_allow_html=True)

    st.markdown("""
    <div class="comparison">
    <table>
        <tr><th></th><th class="traditional">❌ 旅游团</th><th class="mindsphere">✅ 沉浸式学习</th></tr>
        <tr><td><strong>行程</strong></td><td class="traditional">每天赶 5 个景点</td><td class="mindsphere">在一个城市待 3 天，真正了解它</td></tr>
        <tr><td><strong>讲解</strong></td><td class="traditional">导游讲 15 分钟，拍完照走人</td><td class="mindsphere">不只是看，而是问"为什么"</td></tr>
        <tr><td><strong>体验</strong></td><td class="traditional">下车拍照，上车睡觉</td><td class="mindsphere">去博物馆做调研，和当地人对话</td></tr>
        <tr><td><strong>收获</strong></td><td class="traditional">"很累，还不错"</td><td class="mindsphere">理解文化，增长见识</td></tr>
    </table>
    </div>
    """, unsafe_allow_html=True)

    st.markdown('<div style="font-size:1.4rem;font-weight:700;margin:1.5rem 0 1rem;">🗺️ 六条主题路线</div>', unsafe_allow_html=True)

    for i in range(0, len(STUDY_TOURS), 3):
        cols = st.columns(3)
        for j in range(3):
            if i + j < len(STUDY_TOURS):
                t = STUDY_TOURS[i + j]
                featured = " featured" if t.get("featured") else ""
                highlights = ""
                if t.get("highlights"):
                    highlights = "<ul>" + "".join(f"<li>{h}</li>" for h in t["highlights"]) + "</ul>"
                with cols[j]:
                    st.markdown(f"""
                    <div class="tour-card{featured}">
                        <h4>✈️ {t["name"]}</h4>
                        <div class="route">📍 {t["route"]}</div>
                        <div class="theme">🏷️ {t["theme"]}</div>
                        <div style="margin:0.5rem 0;display:flex;justify-content:space-between;">
                            <span class="price">{t["price"]}</span>
                            <span style="color:#6b7280;font-size:0.85rem;">📅 {t["days"]}</span>
                        </div>
                        {highlights}
                    </div>
                    """, unsafe_allow_html=True)
        st.write("")

    with st.expander("📅 查看艺术线日程示例（14天）", expanded=False):
        st.markdown("""
        | 天数 | 城市 | 活动 |
        |------|------|------|
        | Day 1-2 | 🇫🇷 巴黎 | 城市漫步 + 卢浮宫研修课 |
        | Day 3-5 | 🇮🇹 佛罗伦萨 | 小镇民宿、素描课、艺术家工作室 |
        | Day 6-7 | 🇮🇹 罗马 | 古建筑研究课、与建筑师对话 |
        | Day 8-9 | 🇪🇸 巴塞罗那 | 高迪建筑讲座、设计建筑方案 |
        | Day 10-14 | 🇮🇹 米兰+威尼斯 | 当代艺术展 + 最终项目 |
        """)

    st.markdown("""
    <div style="background:#f8fafc;border-radius:16px;padding:1.5rem;margin:1.5rem 0;border:1px solid #e2e8f0;">
        <h4 style="font-weight:700;">核心承诺</h4>
        <div style="display:grid;grid-template-columns:repeat(auto-fit,minmax(180px,1fr));gap:1rem;margin-top:0.8rem;">
            <div>🔒 全程安全<br><span style="font-size:0.85rem;color:#6b7280;">每 6-8 学生配 1 导师+1 向导</span></div>
            <div>📖 真实学习<br><span style="font-size:0.85rem;color:#6b7280;">不只是旅游，有明确学习目标</span></div>
            <div>📝 成果记录<br><span style="font-size:0.85rem;color:#6b7280;">项目产出可作为升学素材</span></div>
        </div>
    </div>
    """, unsafe_allow_html=True)


# ────────────────────────────────────────────
# 页面 4: 常见问题
# ────────────────────────────────────────────
elif nav == "❓ 常见问题":
    st.markdown(f'<div class="section-title">❓ 常见问题</div>', unsafe_allow_html=True)
    st.markdown('<div class="section-subtitle">关于思界教育，您可能想知道的</div>', unsafe_allow_html=True)

    for q, a in FAQ:
        st.markdown(f"""
        <div class="faq-item">
            <div class="q">❓ {q}</div>
            <div class="a">{a}</div>
        </div>
        """, unsafe_allow_html=True)

    st.markdown("""
    <div style="background:#f8fafc;border-radius:16px;padding:2rem;text-align:center;margin:2rem 0;border:1px solid #e2e8f0;">
        <h4 style="font-weight:700;margin-bottom:0.5rem;">还有更多问题？</h4>
        <p style="color:#6b7280;">建议先参加 PBL 家长沙龙 (¥99)，了解思界理念后再决定</p>
    </div>
    """, unsafe_allow_html=True)


# ────────────────────────────────────────────
# 页面 5: 联系我们
# ────────────────────────────────────────────
elif nav == "📞 联系我们":
    st.markdown(f"""
    <div class="contact-card">
        <h2>📞 联系我们</h2>
        <p>邯郸 · 恒大翡翠华庭 商业楼</p>
        <div style="margin:1.5rem 0;">
            <div class="contact-item">💬 <strong>微信</strong> mindspheresupport</div>
            <div class="contact-item">🌐 <strong>官网</strong> mindsphere.art</div>
            <div class="contact-item">🧪 <strong>诊断测试</strong> mindsphere.website</div>
        </div>
        <p style="margin-top:1rem;font-size:0.9rem;opacity:0.6;">
            工作时间：周一至周五 9:00-18:00 · 欢迎预约参观
        </p>
    </div>
    """, unsafe_allow_html=True)

    st.markdown('<div class="section-title">📍 找到我们</div>', unsafe_allow_html=True)
    st.markdown("""
    <div style="background:#f8fafc;border-radius:16px;padding:1.5rem;border:1px solid #e2e8f0;">
        <h4 style="font-weight:700;">思界教育 · 邯郸校区</h4>
        <p style="color:#4b5563;">
        📍 邯郸 · 恒大翡翠华庭 商业楼<br>
        💬 微信：mindspheresupport<br>
        🌐 官网：<a href="https://mindsphere.art" target="_blank">mindsphere.art</a><br>
        🧪 诊断测试：<a href="https://mindsphere.website" target="_blank">mindsphere.website</a>
        </p>
    </div>
    """, unsafe_allow_html=True)

    # ─── 客服小思入口 ───
    st.markdown("""
    <div style="background:linear-gradient(135deg,#eef2ff,#e0e7ff);border-radius:16px;padding:1.5rem 2rem;
                text-align:center;margin:2rem 0;border:1px solid #c7d2fe;">
        <div style="font-size:2rem;margin-bottom:0.3rem;">🤖</div>
        <h3 style="font-weight:700;color:#1e3a5f;">还有问题？问智能客服小思</h3>
        <p style="color:#4b5563;">7×24小时在线，秒回你的所有问题</p>
        <a href="https://mindsphere-bot.onrender.com" target="_blank" style="display:inline-block;background:#3b82f6;
            color:white;padding:0.6rem 2rem;border-radius:10px;text-decoration:none;font-weight:600;margin-top:0.5rem;">
            开始咨询 →
        </a>
    </div>
    """, unsafe_allow_html=True)


# ────────────────────────────────────────────
# 页面 6: 判断力诊断
# ────────────────────────────────────────────
elif nav == "🧪 判断力诊断":
    if "diag_step" not in st.session_state:
        st.session_state.diag_step = "welcome"
    if "diag_answers" not in st.session_state:
        st.session_state.diag_answers = {}
    if "diag_current" not in st.session_state:
        st.session_state.diag_current = 0
    if "form_submitted" not in st.session_state:
        st.session_state.form_submitted = False

    if st.session_state.diag_step == "welcome":
        st.markdown("""
        <div class="test-hero">
            <h1>🧪 3分钟判断力诊断</h1>
            <p>成绩很好，但真的会判断吗？8道题测出孩子的思维水平</p>
            <div class="timer-badge">⏱ 约3分钟 · 8道选择题</div>
        </div>
        """, unsafe_allow_html=True)

        col1, col2, col3 = st.columns([1, 2, 1])
        with col2:
            st.markdown("""
            <div style="background:white;border:1px solid #e5e7eb;border-radius:20px;padding:2rem;margin-bottom:1.5rem;">
                <h4 style="font-weight:700;margin-bottom:1rem;">💡 你将测出什么？</h4>
                <div style="display:grid;gap:0.8rem;">
                    <div>🔍 <strong>信息甄别力</strong> — 区分事实与谣言</div>
                    <div>🧮 <strong>逻辑推理力</strong> — 发现逻辑漏洞</div>
                    <div>👥 <strong>多元视角</strong> — 多角度看问题</div>
                    <div>⚖️ <strong>论证判断力</strong> — 评估论证质量</div>
                </div>
                <div style="margin-top:1.2rem;padding-top:1rem;border-top:1px solid #f0f0f0;color:#6b7280;font-size:0.85rem;">
                    🎓 测试后自动推荐适合孩子的课程
                </div>
            </div>
            """, unsafe_allow_html=True)

            if st.button("🚀 开始测试", type="primary", use_container_width=True):
                st.session_state.diag_step = "testing"
                st.session_state.diag_answers = {}
                st.session_state.diag_current = 0
                st.rerun()

    elif st.session_state.diag_step == "testing":
        q_list = DIAG_QUESTIONS
        total = len(q_list)
        idx = st.session_state.diag_current

        dots = ""
        for i in range(total):
            if i < idx:
                dots += '<div class="progress-dot done"></div>'
            elif i == idx:
                dots += '<div class="progress-dot current"></div>'
            else:
                dots += '<div class="progress-dot"></div>'
        st.markdown(f'<div class="progress-bar">{dots}</div>', unsafe_allow_html=True)
        st.markdown(f'<div style="text-align:right;color:#9ca3af;font-size:0.85rem;margin-bottom:1rem;">{idx+1} / {total}</div>', unsafe_allow_html=True)

        if idx < total:
            q = q_list[idx]
            st.markdown(f"""
            <div class="question-card">
                <div style="display:flex;align-items:center;flex-wrap:wrap;gap:0.3rem;">
                    <span class="q-number">{idx+1}</span>
                    <span class="q-dimension">{DIAG_DIMENSIONS[q["dimension"]]["icon"]} {q["dimension"]}</span>
                </div>
                <div class="q-text">{q["question"]}</div>
            </div>
            """, unsafe_allow_html=True)

            letters = ["A", "B", "C", "D"]
            selected = st.session_state.diag_answers.get(idx)

            for oi, opt in enumerate(q["options"]):
                if st.button(
                    f'{letters[oi]}. {opt}',
                    key=f"q{idx}_opt{oi}",
                    type="secondary" if selected != oi else "primary",
                    use_container_width=True,
                ):
                    st.session_state.diag_answers[idx] = oi
                    st.rerun()

            col_l, col_r = st.columns([1, 1])
            with col_l:
                if idx > 0:
                    if st.button("◀ 上一题", use_container_width=True):
                        st.session_state.diag_current -= 1
                        st.rerun()
            with col_r:
                if idx in st.session_state.diag_answers:
                    btn_label = "✅ 下一题" if idx < total - 1 else "🏆 查看结果"
                    if st.button(btn_label, type="primary", use_container_width=True):
                        if idx < total - 1:
                            st.session_state.diag_current += 1
                        else:
                            st.session_state.diag_step = "result"
                        st.rerun()

    elif st.session_state.diag_step == "result":
        answers = st.session_state.diag_answers
        total = len(DIAG_QUESTIONS)
        correct_count = sum(1 for i, q in enumerate(DIAG_QUESTIONS) if answers.get(i) == q["correct"])

        rec = DIAG_RECOMMENDATIONS[-1]
        for r in DIAG_RECOMMENDATIONS:
            if r["min_score"] <= correct_count <= r["max_score"]:
                rec = r
                break

        dim_scores = {}
        for q in DIAG_QUESTIONS:
            d = q["dimension"]
            if d not in dim_scores:
                dim_scores[d] = {"correct": 0, "total": 0}
            dim_scores[d]["total"] += 1
            i = q["id"] - 1
            if answers.get(i) == q["correct"]:
                dim_scores[d]["correct"] += 1

        st.markdown(f"""
        <div class="result-card">
            <div class="big-emoji">{rec["emoji"]}</div>
            <div class="score">{correct_count}/8</div>
            <div class="score-label">答对题数</div>
            <div class="level">{rec["level"]}</div>
            <h3 style="margin-top:0.8rem;">{rec["title"]}</h3>
            <p style="color:#4b5563;max-width:500px;margin:0.5rem auto;">{rec["desc"]}</p>
        </div>
        """, unsafe_allow_html=True)

        st.markdown('<h4 style="font-weight:700;margin-bottom:0.8rem;">📊 各维度表现</h4>', unsafe_allow_html=True)
        dims_html = '<div style="background:white;border:1px solid #e5e7eb;border-radius:16px;padding:1rem 1.5rem;margin-bottom:1.5rem;">'
        colors = ["#3b82f6", "#8b5cf6", "#10b981", "#f59e0b"]
        for i, (dim, data) in enumerate(dim_scores.items()):
            pct = data["correct"] / data["total"] * 100
            dims_html += f'<div class="dimension-bar"><div class="d-icon">{DIAG_DIMENSIONS[dim]["icon"]}</div><div class="d-name">{dim}</div><div class="d-track"><div class="d-fill" style="width:{pct}%;background:{colors[i%4]};"></div></div><div class="d-score">{data["correct"]}/{data["total"]}</div></div>'
        dims_html += '</div>'
        st.markdown(dims_html, unsafe_allow_html=True)

        with st.expander("📝 查看错题解析", expanded=False):
            for i, q in enumerate(DIAG_QUESTIONS):
                user_ans = answers.get(i)
                is_correct = (user_ans == q["correct"])
                if not is_correct:
                    ua = chr(65+user_ans) if user_ans is not None else "未答"
                    ca = chr(65+q["correct"])
                    st.markdown(f"""
                    <div style="background:#fef2f2;border:1px solid #fecaca;border-radius:12px;padding:1rem;margin-bottom:0.8rem;">
                        <div style="font-weight:600;">Q{q["id"]}. {q["question"][:60]}...</div>
                        <div style="color:#dc2626;font-size:0.85rem;margin-top:0.3rem;">❌ 你的答案：{ua} | ✅ 正确答案：{ca}</div>
                        <div style="color:#4b5563;font-size:0.85rem;margin-top:0.3rem;padding:0.5rem;background:#fef2f2;border-radius:8px;">💡 {q["explain"]}</div>
                    </div>
                    """, unsafe_allow_html=True)

        rec_courses = "".join(f'<span style="background:white;border:1px solid #c7d2fe;border-radius:10px;padding:0.4rem 1rem;font-size:0.9rem;display:inline-block;">{c}</span>' for c in rec["courses"])
        st.markdown(f"""
        <div style="background:#f0f7ff;border:2px solid #c7d2fe;border-radius:20px;padding:1.5rem 2rem;margin:1.5rem 0;">
            <h4 style="font-weight:700;color:#1e3a5f;">🎯 推荐课程</h4>
            <p style="color:#4b5563;font-size:0.9rem;">基于测试结果，以下课程最适合您的孩子：</p>
            <div style="display:flex;flex-wrap:wrap;gap:0.5rem;margin-top:0.8rem;">{rec_courses}</div>
        </div>
        """, unsafe_allow_html=True)

        if not st.session_state.form_submitted:
            st.markdown("""
            <div class="form-card">
                <h3>📨 获取完整诊断报告</h3>
                <p>填写联系方式，我们将发送详细的思维分析报告 + 专属学习方案</p>
            </div>
            """, unsafe_allow_html=True)

            with st.form("lead_form", clear_on_submit=True):
                col1, col2 = st.columns(2)
                with col1:
                    name = st.text_input("👤 家长姓名", placeholder="例如：张妈妈")
                    child_age = st.text_input("📚 孩子年级", placeholder="例如：初二")
                with col2:
                    wechat = st.text_input("💬 微信号", placeholder="方便我们联系您")
                    phone = st.text_input("📱 手机号（选填）", placeholder="选填")
                submitted = st.form_submit_button("📩 获取诊断报告", type="primary", use_container_width=True)

                if submitted:
                    if name and wechat and child_age:
                        import json, datetime
                        record = {
                            "name": name, "wechat": wechat, "phone": phone,
                            "child_age": child_age, "score": correct_count,
                            "level": rec["level"],
                            "dimensions": {d: f'{v["correct"]}/{v["total"]}' for d,v in dim_scores.items()},
                            "recommended_courses": rec["courses"],
                            "timestamp": datetime.datetime.now().isoformat(),
                        }
                        # 使用相对路径，适配 Streamlit Cloud
                        data_dir = os.path.join(os.path.dirname(__file__), "data")
                        os.makedirs(data_dir, exist_ok=True)
                        leads_file = os.path.join(data_dir, "leads.json")
                        try:
                            with open(leads_file, "r", encoding="utf-8") as f:
                                leads = json.load(f)
                        except:
                            leads = []
                        leads.append(record)
                        with open(leads_file, "w", encoding="utf-8") as f:
                            json.dump(leads, f, ensure_ascii=False, indent=2)
                        st.session_state.form_submitted = True
                        st.balloons()
                        st.rerun()
                    else:
                        st.error("请至少填写姓名、微信号和孩子年级")

        if st.session_state.form_submitted:
            st.markdown("""
            <div style="background:#ecfdf5;border:2px solid #6ee7b7;border-radius:20px;padding:2rem;text-align:center;margin:1.5rem 0;">
                <div style="font-size:3rem;">✅</div>
                <h3 style="font-weight:700;color:#065f46;">诊断报告已生成！</h3>
                <p style="color:#4b5563;">我们会尽快通过微信联系您，发送完整分析报告</p>
                <p style="color:#6b7280;font-size:0.85rem;margin-top:0.5rem;">⏳ 预计回复时间：24小时内</p>
            </div>
            """, unsafe_allow_html=True)

        if st.button("🔄 重新测试", use_container_width=True):
            st.session_state.diag_step = "welcome"
            st.session_state.diag_answers = {}
            st.session_state.diag_current = 0
            st.session_state.form_submitted = False
            st.rerun()


# ──── 浮动联系我们按钮 + 动画效果 ────
st.markdown("""
<style>
    html { scroll-behavior: smooth; }
    .float-contact {
        position: fixed;
        bottom: 2rem;
        right: 2rem;
        z-index: 999;
        background: linear-gradient(135deg, #3b82f6, #6366f1);
        color: white;
        border: none;
        border-radius: 50px;
        padding: 0.8rem 1.5rem;
        font-size: 0.95rem;
        font-weight: 600;
        cursor: pointer;
        box-shadow: 0 4px 20px rgba(59,130,246,0.4);
        transition: all 0.3s ease;
        text-decoration: none;
        display: flex;
        align-items: center;
        gap: 0.5rem;
        font-family: 'Noto Sans SC', sans-serif;
        animation: bounceIn 1s ease 0.5s both;
    }
    .float-contact:hover {
        transform: translateY(-3px);
        box-shadow: 0 8px 30px rgba(59,130,246,0.5);
    }
    @keyframes bounceIn {
        0% { opacity: 0; transform: translateY(30px) scale(0.9); }
        50% { transform: translateY(-5px) scale(1.02); }
        100% { opacity: 1; transform: translateY(0) scale(1); }
    }
    @keyframes fadeUp {
        from { opacity: 0; transform: translateY(20px); }
        to { opacity: 1; transform: translateY(0); }
    }
    .course-card, .tour-card, .phil-card, .faq-item {
        animation: fadeUp 0.5s ease forwards;
    }

    /* ─── 判断力测试样式 ─── */
    .test-hero {
        text-align: center;
        padding: 3rem 1rem;
        background: linear-gradient(135deg, #0f1729, #1e3a5f, #0f1729);
        border-radius: 24px;
        margin-bottom: 2rem;
    }
    .test-hero h1 { font-size: 2.5rem; font-weight: 900; color: white; margin-bottom: 0.5rem; }
    .test-hero p { color: rgba(255,255,255,0.7); font-size: 1.1rem; }
    .test-hero .timer-badge {
        display: inline-block;
        background: rgba(255,255,255,0.1);
        border: 1px solid rgba(255,255,255,0.2);
        border-radius: 20px;
        padding: 0.3rem 1rem;
        color: rgba(255,255,255,0.8);
        font-size: 0.85rem;
        margin-top: 0.8rem;
    }
    .question-card {
        background: white;
        border: 1px solid #e5e7eb;
        border-radius: 20px;
        padding: 2rem;
        margin-bottom: 1.5rem;
        box-shadow: 0 2px 8px rgba(0,0,0,0.04);
    }
    .question-card .q-number {
        display: inline-flex;
        width: 36px;
        height: 36px;
        background: #3b82f6;
        color: white;
        border-radius: 50%;
        align-items: center;
        justify-content: center;
        font-weight: 700;
        font-size: 0.9rem;
        margin-right: 0.5rem;
        flex-shrink: 0;
    }
    .question-card .q-dimension {
        display: inline-block;
        background: #eef2ff;
        color: #4f46e5;
        font-size: 0.8rem;
        font-weight: 600;
        padding: 0.2rem 0.8rem;
        border-radius: 20px;
        margin-left: 0.5rem;
    }
    .question-card .q-text {
        font-size: 1.1rem;
        font-weight: 600;
        color: #1e293b;
        margin: 1rem 0 1.2rem;
        line-height: 1.6;
    }
    .progress-bar {
        display: flex;
        gap: 4px;
        margin-bottom: 1.5rem;
    }
    .progress-dot {
        flex: 1;
        height: 6px;
        background: #e5e7eb;
        border-radius: 3px;
        transition: all 0.3s;
    }
    .progress-dot.done { background: #3b82f6; }
    .progress-dot.current { background: #93c5fd; }
    .result-card {
        background: white;
        border: 1px solid #e5e7eb;
        border-radius: 24px;
        padding: 2.5rem;
        text-align: center;
        box-shadow: 0 4px 24px rgba(0,0,0,0.06);
        margin-bottom: 1.5rem;
    }
    .result-card .big-emoji { font-size: 4rem; }
    .result-card .score {
        font-size: 4rem;
        font-weight: 900;
        background: linear-gradient(135deg, #3b82f6, #6366f1);
        -webkit-background-clip: text;
        -webkit-text-fill-color: transparent;
        line-height: 1;
    }
    .result-card .score-label { color: #6b7280; font-size: 0.9rem; margin-top: 0.3rem; }
    .result-card .level {
        display: inline-block;
        background: #eef2ff;
        color: #4f46e5;
        font-weight: 700;
        padding: 0.3rem 1.2rem;
        border-radius: 20px;
        font-size: 0.95rem;
        margin: 0.5rem 0;
    }
    .dimension-bar {
        display: flex;
        align-items: center;
        padding: 0.8rem 0;
        border-bottom: 1px solid #f0f0f0;
    }
    .dimension-bar:last-child { border-bottom: none; }
    .dimension-bar .d-icon { font-size: 1.3rem; width: 2rem; }
    .dimension-bar .d-name { width: 5rem; font-weight: 600; font-size: 0.85rem; }
    .dimension-bar .d-track { flex: 1; height: 8px; background: #e5e7eb; border-radius: 4px; margin: 0 0.8rem; overflow: hidden; }
    .dimension-bar .d-fill { height: 100%; border-radius: 4px; transition: width 1s ease; }
    .dimension-bar .d-score { font-size: 0.85rem; font-weight: 700; width: 2rem; text-align: right; }
    .form-card {
        background: linear-gradient(135deg, #f0f7ff, #eef2ff);
        border: 2px solid #c7d2fe;
        border-radius: 20px;
        padding: 2rem;
        text-align: center;
    }
    .form-card h3 { font-weight: 700; color: #1e3a5f; margin-bottom: 0.5rem; }
    .form-card p { color: #4b5563; font-size: 0.95rem; margin-bottom: 1.2rem; }
    @media (max-width: 768px) {
        .float-contact {
            bottom: 1rem;
            right: 1rem;
            padding: 0.6rem 1rem;
            font-size: 0.8rem;
        }
    }
</style>
<a href="#contact" class="float-contact">
    💬 联系我们
</a>
""", unsafe_allow_html=True)