# -*- coding: utf-8 -*-
"""
小叽独立桌宠 v8.7.10（60fps）
纯 Python 标准库（tkinter + ctypes），仅 Windows，装了 Python 就能跑。

功能一览：
- 23 种姿势：站立/挥手/睡觉/跳跃/眨眼/走路/比心/摇摆/跳舞/看书/吃蛋糕/
  伸懒腰/惊讶/生气/晃腿/躺睡/思考/欢呼/喝茶/害羞/下落（两帧摆动）
- 待机生活：眨眼、摇摆、随机活动、自己散步、朝向并探向鼠标
- 好感度系统：摸头/投喂涨好感，等级称号，存档 chi_save.json
- 投喂：蛋糕/团子/热茶，不同反应
- 番茄钟：25 分钟专注（思考姿势陪学）+ 结束欢呼铃声；5 分钟休息
- 一起玩：猜拳 / 扔球 / 躲猫猫 / 接爱心 / 跳舞派对 / 今日运势
- 装扮：蝴蝶结/猫耳/小皇冠/眼镜，好感或星星解锁；星星货币 + 成就系统
- 心情系统：互动涨心情，心情影响她自己选的活动和台词（没有任何定时提醒）
- 坐在窗口上：贴在当前活动窗口顶边，窗口动她跟着走
- 接爱心小游戏：爱心从天上掉，移动她去接，计分
- 季节粒子：冬天雪花、春天花瓣、秋天落叶（可开关）
- 时段台词：早/午/晚/深夜不同的话；设置持久化（大小/跟随/粒子/好感）
操作：单击摸头 / 连点生气 / 双击跳 / 拖动松手掉落 / 滚轮缩放 / 右键菜单
- 托盘：左键打开精美面板（养成/一起玩/收集/设置全在里面），右键快捷菜单，双击显示/隐藏
- 置顶开关：小叽和面板可取消置顶；鼠标穿透开关：点击穿过小叽（用托盘/面板关闭）
- 入场/退场动画（v8.7，可开关）：启动时从屏幕右边缘走进来小跳挥手打招呼；
  退出时挥手告别、变小消失再真正退出（退场中再点一次退出可立即退出）
- 状态低提醒（v8.7，可开关）：饱腹/精力/清洁/心情/健康任一太低时她自己
  气泡提醒（带冷却不刷屏）；这是她自身状态，不是任何时钟/定时提醒
- v8.7.1 姿势跳动修复：气泡出现/消失不再把人物顶下去（窗口原点按气泡
  尺寸反向补偿，人物画布在屏幕上的位置恒定）；22 种姿势按实测包围盒
  统一脚底基准线+水平中心锚定，切换动作不上下窜
- v8.7.2 四项实机反馈：①记住用户放置的位置为锚点（持久化），散步/
  闲逛/扔球/躲猫猫结束后回锚点而不是写死的右下角，入场也落到锚点；
  ②托盘面板每次打开都在屏幕正中央；③走路真动画：按实际移动距离
  交替 walk 两帧+身体起伏+左右摆动，步频随速度，停下切回站姿；
  ④面板养成页按五维状态分类分组，按钮悬停约 0.5 秒显示具体效果
  （加哪一类、加多少、花费/消耗，数值与代码实际效果一致）；
  ⑤商店/养成状态等子窗口可滚轮滚动（悬停按钮上也能滚）、按内容
  自适应高度居中打开，下面不再显示不全
- v8.7.3 面板皮肤 + 真迈步：设置里 6 套皮肤（樱花粉/奶油黄/天空蓝/
  薄荷绿/夜空星空/原木暖棕）点选立即生效并保存，面板/子窗口/tooltip/
  气泡全跟着换，按钮带描边和悬停/按下态；走路改 4 帧迈步循环
  （张开-并步抬脚-交叉-并步抬脚，腿交替前后摆+抬脚），步频随速度，
  散步/入场/扔球/闲逛/跟随/躲猫猫回程统一一套
- v8.7.4 点击必有反馈：面板顶部常驻提示行（成功写数值变化、拦截写
  原因和下一步，×0 食物点提示直达商店）；背包×0/饱腹已满/忙碌等
  不再只靠桌宠气泡（面板开着时容易看不见），按钮灰显但仍可点出
  原因；气泡改为优先显示，不再排在旧台词后面
- v8.7.5 免费食物真修复：v8.7.2 加锚点时一行注释误把 default_save
  里的 "feeds"/"pats" 注释掉，新存档没有这两个键，feed() 里
  save["feeds"] += 1 在涨饱腹之前抛 KeyError、被 tk 回调吞掉，
  表现为免费食物点了没动作没数值（洗澡用 .get 所以正常）。恢复
  两键+load_save 补齐/清洗所有默认键+计数防御式写法；面板/托盘/
  菜单点击路径加异常兜底，出错在提示行写出来并记 error.log，
  绝不静默
- v8.7.6 提示行自动消失：成功提示约 4 秒、拦截/去商店提示约
  7 秒后恢复默认一行文案（面板不跳动）；新消息重置计时，鼠标
  悬停在提示行上暂停消失（留够点“去商店”的时间），点提示行
  去商店后恢复默认；商店/任务子窗口顶部提示同步消失；长提示
  文案精简到两行内，不再撑高面板
- v8.7.7 开机自启动开关：面板设置/托盘右键/右键小叽一键开关，
  写当前用户注册表 HKCU Run 值指向 pythonw 直跑脚本（不闪黑
  窗口、免管理员）；状态以系统实测为准不存存档，移动过文件夹
  路径旧了自动修正；旧版手动放启动文件夹的自启文件会检测、
  显示为已开启（旧方式），点开关清理时只删小叽的行/快捷方式，
  不误伤同一文件里别的程序
- v8.7.8 扔球报错修复：update_fetch(now, f) 里 f = self.fetch
  把帧因子参数 f 覆盖成状态 dict，随后 f["vx"] * f 变成
  float * dict 抛 TypeError；且 tick 在末尾才重排下一帧，
  异常后主循环停摆、扔球/躲猫猫一直灰显。改名帧因子参数；
  tick 加异常自愈（清忙碌状态+提示+记日志，finally 必重排，
  主循环永不停摆）；load_save 全字段类型清洗（技能/性格/
  背包/任务计数等嵌套字段），防同类算术类型错误
- v8.7.9 下落动画+缓降：拖到高处松手不再直挺挺加速砸下去——
  加速度减半、终端速度封顶（随落差略增，高处不拖沓），整体
  下落时长约旧版 1.4 倍；下落中切专用两帧姿势（双臂上举、
  长发被风托起、左右摆像小降落伞），偶尔气泡喊一声；落地
  压扁回弹+小尘土，高处落下还会“啪”地坐一下
- v8.7.10 下落再慢一点：用户实测 v8.7.9 后还要更飘——初速
  更小、松手先悬停/飘一下再缓缓加速，加速度与终端速度再降，
  整体比 v8.7.9 再慢约五成；下落两帧摆动也放慢与速度协调，
  小落差仍快速落地，台词与落地压扁不变（仍共 23 种姿势）
"""
import os, sys, math, time, random, json, shutil, datetime, queue, threading
if sys.platform != "win32":
    print("只能在 Windows 上运行"); sys.exit(1)
import ctypes
from ctypes import wintypes
import tkinter as tk
import tkinter.font as tkfont
try:
    import winsound
except Exception:
    winsound = None
try:
    ctypes.windll.shcore.SetProcessDpiAwareness(2)
except Exception:
    pass

KEY = "#ff00ff"
HERE = os.path.dirname(os.path.abspath(__file__))
SAVE_PATH = os.path.join(HERE, "chi_save.json")
POSES = ("idle", "wave", "sleep", "jump", "blink",
         "walk1", "walk2", "walk3", "walk4", "heart",
         "swayl", "swayr", "dance", "read", "eat", "stretch", "surprise",
         "pout", "sit", "lie", "think", "cheer", "tea", "shy",
         "fall1", "fall2")

# ---- v8.7.1 姿势锚点（修切换动作上下跳）----
# 每张精灵图都是 480x480，但人物在画布里的位置并不完全一致：实测
# （alpha>10 的非透明包围盒）底边在 471~474 之间漂、水平中心 sway
# 两张偏了约 4px。旧版一律按图片左上角 (15,0) 绘制，切换姿势时
# 人物就跟着包围盒漂移上下/左右窜（坐/躺/睡/看书的底边同样要落
# 在同一条地面线，不能悬空也不能沉下去）。
# POSE_BBOX: 姿势 -> (包围盒水平中心 cx, 包围盒底边行 bottom，均为
# 480 画布坐标、bottom 为含像素行；flip 图 cx 用 479-cx 镜像)。
POSE_BBOX = {
    "idle": (239.0, 472), "wave": (239.5, 472), "sleep": (239.5, 472),
    "jump": (239.5, 472), "blink": (239.5, 473),
    # v8.7.3 四帧迈步实测包围盒（alpha>10）：接触帧底边 474、并步帧 472
    "walk1": (239.0, 474), "walk2": (239.0, 472),
    "walk3": (239.0, 474), "walk4": (239.0, 472),
    "heart": (239.5, 473), "swayl": (235.5, 474),
    "swayr": (243.0, 473), "dance": (239.0, 472), "read": (239.5, 471),
    "eat": (239.0, 473), "stretch": (239.5, 473), "surprise": (239.5, 472),
    "pout": (239.5, 473), "sit": (239.5, 472), "lie": (239.5, 473),
    "think": (239.0, 472), "cheer": (239.5, 472), "tea": (239.5, 472),
    "shy": (239.0, 472),
    # v8.7.9 下落两帧实测包围盒（docs/make_fall_frames.py 生成）
    "fall1": (240.0, 472), "fall2": (238.5, 472),
}
SPRITE_CANVAS = 480
GROUND_BOTTOM = 474     # 统一地面线：包围盒底边（不含行）对齐到源图 474


def pose_bbox(pose, facing):
    """姿势包围盒 (cx, bottom)；朝左（flip 图）时 cx 镜像。"""
    cx, bottom = POSE_BBOX.get(pose, (239.5, 472))
    if facing < 0:
        cx = (SPRITE_CANVAS - 1) - cx
    return cx, bottom


def pose_draw_xy(pose, facing, img_h, pet_w, pet_h):
    """算姿势图在人物画布里的绘制左上角 (x, y)，纯函数方便测试。

    锚点 = 水平中心对齐画布中心 (15+pet_w/2)、包围盒底边对齐统一
    地面线（pet_h 按正常体型算，退场变小时 img_h 变小、地面线不变，
    她是向脚底缩下去而不是向图片底边缩）。跳跃/入场小跳的离地高度
    由窗口位置偏移（jy/hop）负责，不在这里，姿势本身不带离地量。
    """
    scale = img_h / SPRITE_CANVAS
    cx, bottom = pose_bbox(pose, facing)
    center_x = 15 + pet_w / 2
    ground_y = pet_h - (SPRITE_CANVAS - GROUND_BOTTOM) * (pet_h / SPRITE_CANVAS)
    return (center_x - (cx + 0.5) * scale,
            ground_y - (bottom + 1) * scale)


def window_origin(canvas_x, canvas_y, canvas_w, bubble_size):
    """算根窗口左上角，纯函数方便测试（v8.7.1 气泡顶移修复）。

    self.x/self.y 定义为人物画布左上角在屏幕上的位置。气泡 pack 进
    窗口后窗口变高（气泡在上、画布被顶下去一个气泡高）、气泡比画布
    宽时窗口变宽且画布居中右移；旧版每帧把根窗口钉在 (x, y)，所以
    一冒气泡人物就往下沉一截（在任务栏边上甚至沉到任务栏后面只剩
    头），气泡消失又弹回去——这正是“做动作往下移、做完又回去”的
    主因（动作大多伴随气泡）。这里按气泡尺寸反向补偿原点，让画布
    在屏幕上的位置与气泡有无/大小无关。bubble_size=None 表示无气泡。
    气泡 pack 带 pady=(0,1)，所以纵向多补偿 1px。
    """
    if not bubble_size:
        return canvas_x, canvas_y
    bw, bh = bubble_size
    root_w = max(canvas_w, bw)
    return (canvas_x - (root_w - canvas_w) / 2,
            canvas_y - (bh + 1))

# ================= v8.7.2 锚点 / 面板居中 / 走路动画（纯逻辑，可单测）=================
def clamp_anchor(x, y, w, h, bounds):
    """把锚点夹进 bounds=(x0,y0,x1,y1)（右/下为排他界）内，保证整只
    小叽可见。分辨率变小/换显示器后旧锚点在屏幕外时贴到最近的边，
    而不是飞出去找不回来。bounds 比小叽还小时贴左上角。"""
    x0, y0, x1, y1 = bounds
    cx = max(x0, min(float(x), max(x0, x1 - w)))
    cy = max(y0, min(float(y), max(y0, y1 - h)))
    return cx, cy

def default_anchor(sw, w, floor):
    """首次启动的默认位置：右下角（老用户习惯不变）。"""
    return max(0.0, sw - w - 70), float(floor)

def resolve_anchor(save, w, h, sw, sh, floor, bounds=None):
    """从存档读锚点 (home_x, home_y)：没存过/存档损坏（非数字）用默认
    右下角；存过就用存的，但夹回当前屏幕/虚拟桌面范围内。"""
    bounds = bounds or (0, 0, sw, sh)
    hx, hy = save.get("home_x"), save.get("home_y")
    if isinstance(hx, (int, float)) and isinstance(hy, (int, float)):
        return clamp_anchor(hx, hy, w, h, bounds)
    dx, dy = default_anchor(sw, w, floor)
    return clamp_anchor(dx, dy, w, h, bounds)

def walk_tour_points(anchor, w, sw, floor):
    """散步一圈的路线点，最后一站永远是锚点（用户放她的位置），
    不是写死的右下角——放左下角就回左下角。"""
    ax, ay = anchor
    return [(40, floor), (40, 60), (sw - w - 40, 60),
            (sw - w - 40, floor), (ax, ay)]

def centered_position(win_w, win_h, sw, sh, margin=8):
    """窗口在屏幕正中央的左上角，夹在屏幕内（面板比屏幕大时贴边）。
    纯函数：不同分辨率/面板尺寸都可测。"""
    x = (sw - win_w) // 2
    y = (sh - win_h) // 2
    x = max(margin, min(x, max(margin, sw - win_w - margin))) \
        if sw - win_w >= 2 * margin else max(0, x)
    y = max(margin, min(y, max(margin, sh - win_h - margin))) \
        if sh - win_h >= 2 * margin else max(0, y)
    return int(x), int(y)

def fit_window_height(req_h, sh):
    """子窗口高度：按内容所需高度自适应，夹在 [360, 屏高-80]。
    内容装得下就全显示（不截断），装不下到顶后靠滚轮滚动。"""
    return int(max(360, min(int(req_h), max(360, sh - 80))))

WALK_POSES = ("walk1", "walk2", "walk3", "walk4")

def walk_stride(height):
    """走路一帧对应的移动像素：体型越大步子越大。四帧一个完整步态
    周期（张开→并步抬脚→交叉→并步抬脚），一周期走约 4×stride。"""
    return max(12.0, min(26.0, height * 0.115))

def walk_frame(phase_dist, facing, height):
    """走路动画一帧：(姿势, 绘制dx, 绘制dy)，纯函数。

    phase_dist 是累计实际移动距离（像素）——步频天然跟移动速度匹配，
    走得快换帧快、慢走换帧慢，不再是固定时间切图平移。v8.7.3 起
    四帧迈步循环：walk1 双腿张开（左前右后）→ walk2 并步左脚抬起
    → walk3 双腿交叉（右前左后）→ walk4 并步右脚抬起，腿是真的
    交替前后摆+抬脚，不再只有身子起伏。身体起伏与步态同相：并步
    帧最高、接触帧落回地面线（dy 连续变化不跳）；dx 左右小摆动
    （重心转移），朝向由 flip 图负责。停下后调用方把 dx/dy 平滑
    衰减到 0 并切回站姿。"""
    stride = walk_stride(height)
    step = max(0.0, float(phase_dist)) / stride
    idx = int(step)
    pose = WALK_POSES[idx % 4]
    amp = max(2, min(5, round(height * 0.02)))
    # 两帧为半个周期：接触帧(step 偶数) dy=0，并步帧(step 奇数) dy=-amp
    dy = -round(math.sin(math.pi * (step % 2) / 2) * amp)
    sway = max(1, round(height * 0.007))
    dx = round(math.sin(math.pi * step) * sway)
    return pose, dx, dy

# ================= v8.7.10 下落再缓一点（纯逻辑，可单测）=================
# v8.7.9：加速度 0.8、终端速度随落差 22→42、初速 1.0；60fps
# 模拟 300px 约 0.87 秒、600px 约 1.23 秒、1300px 约 1.85 秒。
# 用户实测后原话“下落速度慢一点”。v8.7.10：初速降到 0.35，
# 松手先用约 0.24 秒把加速度从近乎悬停平滑放开（落差越大悬停
# 越明显，≤60px 不悬停），加速度再降到 0.40，终端速度随落差
# 14→28。60fps 模拟：60px 约 0.55 秒（小落差仍干脆）、300px
# 约 1.40 秒、600px 约 1.95 秒、1300px 约 2.82 秒，整体比
# v8.7.9 再慢约五成；落地速度 600px 约 576px/s、1300px 约
# 828px/s。两帧姿势/左右摆动周期 0.22→0.30 秒，慢降时更飘。
FALL_ACCEL = 0.40         # v8.7.9 为 0.8，再减半
FALL_INITIAL_VY = 0.35    # v8.7.9 为 1.0，松手先飘一下
FALL_HOVER_TIME = 0.24    # 加速度平滑放开时长（秒）
FALL_POSE_PERIOD = 0.30   # 两帧交替/摆动周期（v8.7.9 为 0.22）
FALL_POSES = ("fall1", "fall2")
FALL_LINES = ("哇——", "要掉下去啦~", "飘呀飘~", "接住我呀！")

def fall_terminal(dist):
    """终端速度（vy 单位，与旧版一致：实际 px/s ≈ vy*30）。
    随落差从 14 涨到 28 封顶（v8.7.9 为 22→42）。"""
    return min(28.0, max(14.0, 12.0 + max(0.0, float(dist)) * 0.012))

def fall_step(vy, frame_factor, dist, elapsed=None):
    """推进一帧下落，返回 (新 vy, 本帧 dy)。

    elapsed 为本次下落已持续秒数：前 FALL_HOVER_TIME 内加速度按
    二次曲线从 8% 平滑放开到 100%，形成先悬停/飘一下再缓降的
    手感；悬停强度随落差在 60→180px 间渐入，避免 60px 与 61px
    手感突变，小落差仍快速落地。elapsed=None 时不做悬停缩放
    （兼容纯逻辑调用），真实 tick 会传入 elapsed。"""
    accel_scale = 1.0
    if elapsed is not None:
        hover = FALL_HOVER_TIME * max(
            0.0, min(1.0, (float(dist) - 60.0) / 120.0))
        if hover > 0 and elapsed < hover:
            ratio = max(0.0, float(elapsed)) / hover
            accel_scale = 0.08 + 0.92 * ratio * ratio
    vy = min(fall_terminal(dist),
             float(vy) + FALL_ACCEL * accel_scale * frame_factor)
    return vy, vy * frame_factor

def fall_pose(elapsed):
    """下落姿势：两帧每 0.30 秒交替，像小降落伞慢慢左右摆。"""
    return FALL_POSES[int(max(0.0, elapsed) / FALL_POSE_PERIOD) % 2]

def fall_sway(elapsed, height):
    """下落左右摆动绘制偏移 dx（与姿势交替同相）。"""
    amp = max(2, min(6, round(height * 0.025)))
    return round(math.sin(max(0.0, elapsed) / FALL_POSE_PERIOD * math.pi) * amp)

def land_squash(elapsed):
    """落地压扁回弹进度：0~0.28 秒内 1→0（1=压得最扁），
    之后 0。绘制时按它选压扁图/回弹偏移。"""
    if elapsed < 0 or elapsed >= 0.28:
        return 0.0
    return math.sin(elapsed / 0.28 * math.pi)

PHRASES = {
    "morning": ["早上好呀！", "新的一天开始啦", "吃早饭了吗？", "今天也要加油哦"],
    "noon":    ["中午啦，吃饭了吗？", "午休一下吧", "下午继续冲！"],
    "evening": ["晚上好呀", "今天辛苦啦", "复试冲冲冲！", "osu 打得不错嘛"],
    "night":   ["夜深啦", "星星出来了", "我陪你", "安安静静的夜晚"],
    "any":     ["在看我吗？", "摸摸头~", "嘿嘿", "想吃团子了", "我陪你",
                "窗外天气怎么样？", "哼哼~", "今天玩点什么？"],
    "happy":   ["好开心呀！", "嘿嘿嘿~", "想跳舞！", "和你在一起真好", "啦啦啦~"],
    "low":     ["有点没精神……", "摸摸我嘛", "想躺一会儿", "陪我玩会儿吧"],
}
ACT_PHRASES = {"dance": "啦啦啦~", "read": "这本书好看", "eat": "好吃！",
               "stretch": "伸个懒腰~", "sit": "晃晃腿", "heart": "送你一颗心~",
               "wave": "你好呀！", "think": "嗯……让我想想", "cheer": "加油加油！",
               "tea": "呼——好茶", "shy": "别、别一直看我啦", "sleep": "Zzz..."}
FOODS = {"cake": ("eat", "草莓蛋糕！最喜欢了", 5),
         "dango": ("eat", "团子团子~", 3),
         "tea": ("tea", "热茶，暖暖的", 2)}
# 好感等级: (下限, 称号)
LEVELS = [(0, "初次见面"), (30, "有点熟悉"), (100, "好朋友"), (250, "亲密无间"),
          (500, "形影不离"), (1000, "命中注定")]


def level_of(aff):
    name = LEVELS[0][1]
    for need, title in LEVELS:
        if aff >= need:
            name = title
    return name


RPS = {"rock": ("石头", "✊"), "scissors": ("剪刀", "✌️"), "paper": ("布", "🖐️")}
RPS_BEATS = {"rock": "scissors", "scissors": "paper", "paper": "rock"}


def rps_result(player, hers):
    if player == hers:
        return "draw"
    return "win" if RPS_BEATS[player] == hers else "lose"


# 装扮: key -> (名字, 解锁好感等级下标, 星星价)
ACCESSORIES = {"bow": ("🎀 蝴蝶结", 0, 0), "glasses": ("👓 眼镜", 2, 10),
               "catears": ("🐱 猫耳", 3, 20), "crown": ("👑 小皇冠", 4, 40)}

# 成就: (id, 名字, 说明, 条件(save)->bool)
ACHIEVEMENTS = [
    ("first_feed", "第一次投喂", "投喂她一次", lambda s: s.get("feeds", 0) >= 1),
    ("pats100", "摸头达人", "累计摸头 100 次", lambda s: s.get("pats", 0) >= 100),
    ("combo25", "连摸高手", "连摸 combo 达到 25", lambda s: s.get("combo_best", 0) >= 25),
    ("rps10", "猜拳高手", "猜拳赢 10 次", lambda s: s.get("rps_w", 0) >= 10),
    ("fetch10", "捡球小能手", "扔球玩 10 次", lambda s: s.get("fetch_count", 0) >= 10),
    ("hide5", "躲猫猫猎手", "躲猫猫找到她 5 次", lambda s: s.get("hide_found", 0) >= 5),
    ("heart20", "爱心收藏家", "接爱心单局 20 分", lambda s: s.get("best_score", 0) >= 20),
    ("party5", "舞会常客", "跳舞派对 5 次", lambda s: s.get("parties", 0) >= 5),
    ("pomo5", "专注伙伴", "完成 5 个番茄钟", lambda s: s.get("pomodoros", 0) >= 5),
    ("aff3", "好朋友", "好感达到「好朋友」", lambda s: level_index(s.get("affection", 0)) >= 2),
    ("aff6", "命中注定", "好感达到「命中注定」", lambda s: level_index(s.get("affection", 0)) >= 5),
    ("stars50", "小富婆", "累计赚到 50 颗星星", lambda s: s.get("stars_earned", 0) >= 50),
    ("lv10", "少女初成", "养成等级达到 Lv.10", lambda s: level_from_xp(s.get("xp", 0))[0] >= 10),
    ("lv20", "闪耀之星", "养成等级达到 Lv.20", lambda s: level_from_xp(s.get("xp", 0))[0] >= 20),
    ("lv35", "传说小叽", "养成等级达到 Lv.35", lambda s: level_from_xp(s.get("xp", 0))[0] >= 35),
    ("bath10", "香香公主", "洗澡 10 次", lambda s: s.get("baths", 0) >= 10),
    ("study10", "小学霸", "学习 10 次", lambda s: s.get("studies", 0) >= 10),
    ("walk10", "散步达人", "散步 10 次", lambda s: s.get("walks", 0) >= 10),
    ("quest20", "任务达人", "领取 20 次任务奖励", lambda s: s.get("quests_claimed", 0) >= 20),
    ("coins1000", "小富翁", "累计赚到 1000 金币", lambda s: s.get("coins_earned", 0) >= 1000),
    ("diary7", "日记少女", "写满 7 篇日记", lambda s: len(s.get("diary", [])) >= 7),
    ("toys3", "玩具收藏家", "拥有 3 件玩具", lambda s: len(s.get("toys_owned", [])) >= 3),
    ("skill5", "一技之长", "任意技能达到 Lv.5",
     lambda s: any(v.get("lv", 1) >= 5 for v in s.get("skills", {}).values())),
]

FORTUNES = [
    ("★★★★★ 大吉！今天抽卡必出货，考试全会", 5),
    ("★★★★☆ 吉，适合打 osu 冲 pp", 4),
    ("★★★★☆ 吉，村民会刷出好附魔", 4),
    ("★★★☆☆ 中吉，平平淡淡也是福", 3),
    ("★★★☆☆ 中吉，适合摸鱼和摸我", 3),
    ("★★☆☆☆ 小吉，记得存档", 2),
    ("★☆☆☆☆ 末吉……不过有我陪你，没事的", 1),
    ("★★★★★ 大吉！今天适合告白……我是说对代码告白", 5),
]


# ================= 养成系统 v7 =================
# 食物: key -> (名字, 价格金币[0=常备免费], 饱腹, 心情, 健康加成, 好感, 姿势, 台词, 解锁阶段下标)
FOOD_ITEMS = {
    "cake":  ("🍰 草莓蛋糕", 0, 22, 8, 0, 5, "eat", "草莓蛋糕！最喜欢了", 0),
    "dango": ("🍡 团子", 0, 15, 5, 0, 3, "eat", "团子团子~", 0),
    "tea":   ("🍵 热茶", 0, 4, 5, 3, 2, "tea", "热茶，暖暖的", 0),
    "onigiri": ("🍙 饭团", 25, 34, 4, 2, 3, "eat", "饭团吃饱饱！", 0),
    "ramen": ("🍜 拉面", 45, 48, 8, 0, 4, "eat", "吸溜吸溜，拉面最棒了", 1),
    "sushi": ("🍣 寿司拼盘", 80, 42, 12, 4, 6, "eat", "寿司！好高级的味道", 2),
    "salad": ("🥗 蔬菜沙拉", 35, 20, 3, 10, 3, "eat", "清清爽爽，身体变轻啦", 1),
    "pudding": ("🍮 布丁", 40, 16, 14, 0, 5, "eat", "布丁duang duang的~", 1),
    "steak": ("🥩 牛排", 120, 65, 12, 2, 7, "eat", "牛排！力量涌上来了", 3),
    "feast": ("🍱 豪华便当", 180, 80, 18, 8, 10, "eat", "豪华便当！幸福满格", 4),
}
# 玩具: key -> (名字, 价格, 心情, 技能, 台词)
TOY_ITEMS = {
    "yarn": ("🧶 毛线球", 120, 10, "sport", "毛线球！追追追~"),
    "bubble": ("🫧 泡泡机", 180, 12, "dance", "泡泡飘呀飘，好梦幻"),
    "guitar": ("🎸 小吉他", 320, 14, "dance", "我弹给你听，啦啦啦~"),
    "kite": ("🪁 小风筝", 220, 12, "sport", "风筝飞起来啦！"),
    "book": ("📚 绘本", 150, 8, "scholar", "这本绘本好好看"),
}
SKILLS = {"dance": "💃 舞蹈", "cooking": "🍳 厨艺", "scholar": "📖 学识", "sport": "🏃 运动"}
# 成长阶段: (最低等级, 名字, 体型倍率)
STAGES = [(1, "幼年", 0.85), (5, "成长", 0.95), (10, "少女", 1.0),
          (20, "闪耀", 1.08), (35, "传说", 1.15)]
MAX_LEVEL = 50


def xp_need(level):
    """从 level 升到 level+1 需要的 XP（长期曲线）。"""
    return 70 + 35 * level + 2 * level * level


def level_from_xp(total_xp):
    """总 XP -> (等级, 当前级内XP, 本级所需XP)。"""
    lv, rest = 1, max(0, int(total_xp))
    while lv < MAX_LEVEL and rest >= xp_need(lv):
        rest -= xp_need(lv)
        lv += 1
    return lv, rest, (xp_need(lv) if lv < MAX_LEVEL else 0)


def stage_of(level):
    idx = 0
    for i, (need, _n, _m) in enumerate(STAGES):
        if level >= need:
            idx = i
    return idx, STAGES[idx][1], STAGES[idx][2]


def skill_need(lv):
    return int(100 * (lv ** 1.5))


def health_of(hunger, energy, cleanliness, mood):
    """健康由四项派生，保底 30，永远不会生重病。"""
    avg = hunger * 0.3 + energy * 0.3 + cleanliness * 0.2 + mood * 0.2
    return max(30.0, min(100.0, 30 + 0.7 * avg))


# 每日任务池: (id, 名字, 指标, 目标, 金币, XP)
DAILY_QUESTS = [
    ("q_pats", "摸摸头 10 次", "pats", 10, 30, 35),
    ("q_feed", "投喂 2 次", "feeds", 2, 30, 35),
    ("q_rps", "猜拳赢 2 次", "rps_win", 2, 35, 40),
    ("q_fetch", "扔球 3 次", "fetch", 3, 35, 40),
    ("q_bath", "洗个澡", "baths", 1, 25, 30),
    ("q_study", "学习 10 分钟", "studies", 1, 45, 55),
    ("q_party", "跳舞派对 1 次", "party", 1, 30, 35),
    ("q_walk", "散步 1 次", "walks", 1, 30, 35),
    ("q_game", "接爱心 1 局", "game", 1, 30, 35),
    ("q_toy", "玩玩具 2 次", "toy", 2, 25, 30),
    ("q_pomo", "完成 1 个番茄钟", "pomodoro", 1, 50, 60),
    ("q_hide", "躲猫猫找到她 1 次", "hide", 1, 35, 40),
]
WEEKLY_QUESTS = [
    ("w_pats", "本周摸头 80 次", "pats", 80, 300, 280),
    ("w_feed", "本周投喂 12 次", "feeds", 12, 300, 280),
    ("w_study", "本周学习 5 次", "studies", 5, 380, 350),
    ("w_fetch", "本周扔球 15 次", "fetch", 15, 320, 300),
    ("w_party", "本周跳舞派对 4 次", "party", 4, 300, 280),
    ("w_bath", "本周洗澡 5 次", "baths", 5, 260, 240),
]
QUEST_BY_ID = {q[0]: q for q in DAILY_QUESTS + WEEKLY_QUESTS}


def gen_daily_quests(date_str):
    rng = random.Random("chi-" + date_str)
    return [{"id": q[0], "claimed": False} for q in rng.sample(DAILY_QUESTS, 3)]


def gen_weekly_quest(week_str):
    rng = random.Random("chi-w-" + week_str)
    return {"id": rng.choice(WEEKLY_QUESTS)[0], "claimed": False}


def diary_text(date_str, counters, level):
    """根据当天计数生成一篇小叽日记。"""
    bits = []
    if counters.get("feeds"):
        bits.append(f"吃了{counters['feeds']}次好吃的")
    if counters.get("pats"):
        bits.append(f"被摸了{counters['pats']}次头")
    games = counters.get("fetch", 0) + counters.get("party", 0) + counters.get("game", 0)
    if games:
        bits.append(f"一起玩了{games}次游戏")
    if counters.get("studies"):
        bits.append("认真学习了")
    if counters.get("baths"):
        bits.append("洗了个香香的澡")
    if counters.get("walks"):
        bits.append("去散步看风景了")
    body = "，".join(bits) if bits else "安安静静地陪着你"
    mood_line = random.choice(["今天也很开心。", "和你在一起真好。", "明天也要一起玩哦。",
                               "心里暖暖的。", "这是幸福的一天。"])
    return f"{date_str} 晴\n今天{body}。我现在是 Lv.{level} 啦。{mood_line}——小叽"


def level_index(aff):
    idx = 0
    for i, (need, _t) in enumerate(LEVELS):
        if aff >= need:
            idx = i
    return idx


def mood_emoji(mood):
    return "😊" if mood >= 80 else "🙂" if mood >= 55 else "😐" if mood >= 35 else "🥺"


def default_save():
    return {"affection": 0, "height": 190, "follow": False,
            "particles": True, "sit_window": False, "topmost": True,
            "click_through": False, "entrance_animation": True,
            "low_stat_reminders": True, "skin": "sakura",
            "home_x": None, "home_y": None,   # v8.7.2 锚点（None=默认右下角）
            "feeds": 0, "pats": 0,
            "pomodoros": 0, "best_score": 0, "stars": 0, "stars_earned": 0,
            "rps_w": 0, "rps_l": 0, "rps_d": 0, "fetch_count": 0,
            "hide_found": 0, "parties": 0, "fortunes": 0, "combo_best": 0,
            "achievements": [], "accessory": None, "unlocked_acc": ["bow"],
            "mood": 70,
            # ---- 养成 v7 ----
            "xp": 0, "coins": 200, "coins_earned": 0,
            "hunger": 80, "energy": 85, "cleanliness": 90,
            "skills": {k: {"lv": 1, "xp": 0} for k in SKILLS},
            "inventory": {}, "toys_owned": [], "foods_tried": [],
            "traits": {"intimacy": 50, "lively": 50, "quiet": 50, "foodie": 50},
            "day": {}, "week": {}, "quests": [], "weekly_quest": {},
            "diary": [], "baths": 0, "studies": 0, "walks": 0,
            "quests_claimed": 0, "toys_used": 0, "events": 0}


def migrate_legacy_save(save_path=SAVE_PATH):
    """v8.7：自动迁移旧位置存档。旧版（v8.2 以前）存档在程序根目录，
    新版在 app/ 里；用户把新版解压覆盖到旧文件夹时，根目录的
    chi_save.json 就在 app 的上一级。app 里还没有存档而上一级有时，
    复制过来（不删旧的），免得用户手动搬、更不会丢进度。
    只在程序确实位于 app/ 子文件夹时才看上一级，避免源码平铺运行时误拿。
    返回是否迁移了。"""
    try:
        here = os.path.dirname(os.path.abspath(save_path))
        if os.path.basename(here) != "app":
            return False
        if os.path.exists(save_path):
            return False
        legacy = os.path.join(os.path.dirname(here), "chi_save.json")
        if not os.path.exists(legacy):
            return False
        shutil.copyfile(legacy, save_path)
        legacy_bak = legacy.replace(".json", ".bak.json")
        bak = save_path.replace(".json", ".bak.json")
        if os.path.exists(legacy_bak) and not os.path.exists(bak):
            shutil.copyfile(legacy_bak, bak)
        return True
    except Exception:
        return False


def _as_int(v, default=0, lo=None, hi=None):
    """存档数值清洗：bool/dict/list/str 等垃圾类型一律回默认，
    绝不让算术运算拿到 dict 抛 float*dict 这类 TypeError。"""
    if isinstance(v, bool) or not isinstance(v, (int, float)):
        return default
    try:
        n = int(v)
    except (TypeError, ValueError, OverflowError):
        return default
    if lo is not None:
        n = max(lo, n)
    if hi is not None:
        n = min(hi, n)
    return n


def _as_float(v, default=0.0, lo=None, hi=None):
    if isinstance(v, bool) or not isinstance(v, (int, float)):
        return default
    try:
        n = float(v)
    except (TypeError, ValueError, OverflowError):
        return default
    if n != n or n in (float("inf"), float("-inf")):
        return default
    if lo is not None:
        n = max(lo, n)
    if hi is not None:
        n = min(hi, n)
    return n


def clean_save(data):
    """v8.7.8：全字段类型清洗（纯函数，可单测）。
    v8.7.5 只清洗了少数计数键；技能/性格/背包/任务计数等嵌套
    字段若类型不对（手改存档、旧版本结构变化），算术运算会
    抛 float*dict / dict+int 这类错误。逐字段按期望类型清洗，
    正常存档数值原样保留、进度不丢。"""
    if not isinstance(data, dict):
        data = {}
    defaults = default_save()
    for k, v in defaults.items():
        data.setdefault(k, v)
    # 整数计数/货币（非负）
    for k in ("feeds", "pats", "affection", "coins", "coins_earned",
              "stars", "stars_earned", "xp", "baths", "studies",
              "walks", "events", "pomodoros", "best_score",
              "rps_w", "rps_l", "rps_d", "fetch_count", "hide_found",
              "parties", "fortunes", "combo_best", "quests_claimed",
              "toys_used"):
        data[k] = _as_int(data.get(k), defaults[k], lo=0)
    data["height"] = _as_int(data.get("height"), 190, lo=90, hi=380)
    # 五维/心情（0-100 浮点）
    for k in ("mood", "hunger", "energy", "cleanliness"):
        data[k] = _as_float(data.get(k), defaults[k], lo=0.0, hi=100.0)
    # 开关（只认真 bool，垃圾值回默认）
    for k in ("follow", "particles", "sit_window", "topmost",
              "click_through", "entrance_animation",
              "low_stat_reminders"):
        if not isinstance(data.get(k), bool):
            data[k] = defaults[k]
    # 锚点：数值或 None
    for k in ("home_x", "home_y"):
        v = data.get(k)
        data[k] = None if v is None else _as_float(v, None)
    if not isinstance(data.get("skin"), str):
        data["skin"] = defaults["skin"]
    if not isinstance(data.get("accessory"), str) \
            or data["accessory"] not in ACCESSORIES:
        data["accessory"] = None
    # 字符串列表
    for k in ("achievements", "unlocked_acc", "toys_owned",
              "foods_tried", "diary"):
        v = data.get(k)
        data[k] = [x for x in v if isinstance(x, str)] \
            if isinstance(v, list) else list(defaults[k])
    if "bow" not in data["unlocked_acc"]:
        data["unlocked_acc"].append("bow")
    data["diary"] = data["diary"][-30:]
    # 背包：物品 -> 非负整数库存
    inv = data.get("inventory")
    data["inventory"] = {
        k: _as_int(v, 0, lo=0) for k, v in inv.items()
        if isinstance(k, str)} if isinstance(inv, dict) else {}
    # 技能：{技能: {lv:1-10, xp:>=0}}；值写成裸数字时当等级
    skills = data.get("skills")
    clean_skills = {}
    for k in SKILLS:
        v = skills.get(k) if isinstance(skills, dict) else None
        if isinstance(v, dict):
            clean_skills[k] = {"lv": _as_int(v.get("lv"), 1, lo=1, hi=10),
                               "xp": _as_int(v.get("xp"), 0, lo=0)}
        elif isinstance(v, (int, float)) and not isinstance(v, bool):
            clean_skills[k] = {"lv": _as_int(v, 1, lo=1, hi=10), "xp": 0}
        else:
            clean_skills[k] = {"lv": 1, "xp": 0}
    data["skills"] = clean_skills
    # 性格：{维度: 0-100}
    traits = data.get("traits")
    data["traits"] = {
        k: _as_float(traits.get(k) if isinstance(traits, dict) else None,
                     50.0, lo=0.0, hi=100.0)
        for k in defaults["traits"]}
    # 每日/每周计数桶：date/key 是字符串，其余是非负整数计数
    for bucket_key, label_key in (("day", "date"), ("week", "key")):
        bucket = data.get(bucket_key)
        clean_bucket = {}
        if isinstance(bucket, dict):
            if isinstance(bucket.get(label_key), str):
                clean_bucket[label_key] = bucket[label_key]
            for k, v in bucket.items():
                if k != label_key and isinstance(k, str):
                    clean_bucket[k] = _as_int(v, 0, lo=0)
        data[bucket_key] = clean_bucket
    # 任务：只留结构合法的
    quests = data.get("quests")
    data["quests"] = [
        {"id": q["id"], "claimed": bool(q.get("claimed"))}
        for q in quests
        if isinstance(q, dict) and isinstance(q.get("id"), str)
        and q["id"] in QUEST_BY_ID] \
        if isinstance(quests, list) else []
    wq = data.get("weekly_quest")
    data["weekly_quest"] = (
        {"id": wq["id"], "claimed": bool(wq.get("claimed"))}
        if isinstance(wq, dict) and isinstance(wq.get("id"), str)
        and wq["id"] in QUEST_BY_ID else {})
    return data


def load_save():
    migrate_legacy_save(SAVE_PATH)
    data = default_save()
    raw = None
    for path in (SAVE_PATH, SAVE_PATH.replace(".json", ".bak.json")):
        try:
            with open(path, "r", encoding="utf-8") as f:
                raw = json.load(f)
            break
        except Exception:
            raw = None
    if isinstance(raw, dict) and raw:
        is_old = "xp" not in raw          # v6 及以前的存档迁移
        data.update(raw)
        if is_old:
            # 老玩家补偿：好感折算经验、星星折算金币，不从零开始
            data["xp"] = min(3000, _as_int(data.get("affection"), 0, lo=0) * 2)
            data["coins"] = 200 + _as_int(data.get("stars_earned"), 0, lo=0) * 2
        try:  # 自动备份，存档坏了能从 .bak 恢复
            shutil.copyfile(SAVE_PATH, SAVE_PATH.replace(".json", ".bak.json"))
        except Exception:
            pass
    # v8.7.5 补齐缺失键（feeds/pats 被注释误吞）+ v8.7.8 全字段
    # 类型清洗：任何字段类型不对都回默认/夹范围，进度不丢，
    # 算术运算永远拿到数值而不是 dict/list/str。
    return clean_save(data)


def valid_window_rect(rect, sw, sh):
    """拒绝最小化(-32000)/零尺寸/完全在屏幕外的窗口矩形。"""
    if not rect:
        return False
    left, top, right, bottom = rect
    if right - left <= 0 or bottom - top <= 0:
        return False
    if left < -10000 or top < -10000:      # 最小化窗口的哨兵坐标
        return False
    if right <= 0 or bottom <= 0 or left >= sw or top >= sh:  # 完全离屏
        return False
    return True


def seat_target(rect, cur_x, w, h, sw, sh):
    """算坐在窗口顶边的目标位置，永远夹在屏幕内（最大化窗口 top<=0 时贴屏幕顶端可见）。"""
    left, top, right, _bottom = rect
    tx = max(left, min(right - w, cur_x))
    ty = top - h + 6
    tx = max(0, min(tx, max(0, sw - w)))
    ty = max(0, min(ty, max(0, sh - h)))
    return tx, ty


# ================= v8.4 置顶 / 鼠标穿透（v8.6 修复）=================
GWL_EXSTYLE = -20
WS_EX_TRANSPARENT = 0x00000020   # 鼠标穿透：点击落到下层窗口
WS_EX_LAYERED = 0x00080000       # 分层窗口（透明色也靠它）
CLICK_THROUGH_BITS = WS_EX_TRANSPARENT | WS_EX_LAYERED
LWA_COLORKEY = 0x00000001
KEY_COLORREF = 0x00FF00FF  # KEY=#ff00ff 的 COLORREF(BGR 序)：品红 R=255 G=0 B=255

def click_through_exstyle(exstyle, enabled):
    """算开关鼠标穿透后的扩展样式（纯函数，方便测试）。
    开：加上 TRANSPARENT|LAYERED。关：只摘 TRANSPARENT——LAYERED 是
    tkinter 透明色（-transparentcolor）赖以工作的，摘掉她背景会变品红，
    所以保留；只摘 TRANSPARENT 就完全恢复点击。"""
    exstyle = int(exstyle) & 0xFFFFFFFF
    if enabled:
        return exstyle | CLICK_THROUGH_BITS
    return exstyle & ~WS_EX_TRANSPARENT

# ================= v8.7 入场 / 退场 / 状态低提醒（纯逻辑，可单测）=================
# 注意：入场/退场都不用窗口 alpha 淡入淡出——tkinter 的 -alpha 与
# -transparentcolor 品红键控在 Windows 上会互相冲（分层窗口属性二选一），
# 容易重现 v8.6 的品红底。走入/小跳/挥手/变小全靠位置与姿势，透明色不动。
ENTRANCE_DURATION = 2.2     # 秒：走入 0-1.0 → 小跳 1.0-1.4 → 挥手 1.4-2.2
EXIT_DURATION = 1.6         # 秒：挥手告别 0-0.8 → 变小消失 0.8-1.6
ENTRANCE_GREET_AT = 1.35    # 走到位置后才冒打招呼气泡（不在屏幕外说话）

def _clamp01(v):
    return max(0.0, min(1.0, float(v)))

def ease_out_cubic(p):
    """入场走入的缓动：起步快、到位慢，像自己走过来停下。"""
    p = _clamp01(p)
    return 1.0 - (1.0 - p) ** 3

def entrance_frame(elapsed):
    """入场动画在 elapsed 秒时的 (阶段, 姿势, 走入进度0-1, 跳跃高度px)。
    走入进度指从屏幕右边缘外到目标位置的插值比例（已缓动）。"""
    t = max(0.0, float(elapsed))
    if t < 1.0:                       # 从右边缘走进来，两帧走路交替
        return ("walk", WALK_POSES[int(t / 0.15) % 4],
                ease_out_cubic(t / 1.0), 0)
    if t < 1.4:                       # 到位小跳一下（抛物线）
        p = (t - 1.0) / 0.4
        return ("hop", "jump", 1.0, int(math.sin(p * math.pi) * 26))
    if t < ENTRANCE_DURATION:         # 挥手打招呼
        return ("wave", "wave", 1.0, 0)
    return ("done", "idle", 1.0, 0)

def exit_frame(elapsed):
    """退场动画在 elapsed 秒时的 (阶段, 姿势, 体型比例)。
    挥手告别后逐档变小（预生成缩放图），任何位置都能播，不用走到屏幕边。"""
    t = max(0.0, float(elapsed))
    if t < 0.8:
        return ("wave", "wave", 1.0)
    if t < EXIT_DURATION:
        p = (t - 0.8) / (EXIT_DURATION - 0.8)
        # 1.0 → 0.22 线性变小；绘制时按档位取预生成图，避免每帧重缩放
        return ("shrink", "wave" if p < 0.45 else "cheer", 1.0 - 0.78 * p)
    return ("done", "idle", 0.0)

EXIT_SCALES = (0.88, 0.76, 0.64, 0.52, 0.40, 0.30, 0.22)

def exit_scale_index(scale):
    """体型比例 → EXIT_SCALES 档位下标（取最接近且不大于当前比例的一档）。"""
    for i, s in enumerate(EXIT_SCALES):
        if scale >= s:
            return i
    return len(EXIT_SCALES) - 1

# 状态低提醒：key -> (名字, 提醒阈值, 恢复阈值, 姿势, 台词轮换)
# 健康由四项派生且保底 30，所以健康阈值定 45（avg<21 才触发），
# 否则 <30 永远不触发；恢复阈值比提醒阈值高一截（迟滞），
# 状态在阈值附近来回跳时不会反复重置冷却刷屏。
LOW_STAT_DEFS = {
    "hunger": ("饱腹", 30, 42, "pout", (
        "肚子咕咕叫啦……想吃点东西",
        "有点饿了，喂我吃团子嘛",
        "肚子空空的，面板里喂我一下嘛",
        "想吃草莓蛋糕……肚子在抗议啦",
    )),
    "energy": ("精力", 30, 42, "sleep", (
        "眼皮好重……想睡一会儿",
        "有点困啦，让我睡觉恢复一下嘛",
        "精力快见底了，想躺一会儿",
        "哈欠连天……面板里让我睡觉嘛",
    )),
    "cleanliness": ("清洁", 30, 42, "shy", (
        "身上灰灰的，想洗个香香的澡",
        "有点脏啦，帮我洗澡嘛",
        "头发都打结了……想洗澡",
        "灰尘小点都冒出来了，洗澡洗澡",
    )),
    "mood": ("心情", 30, 42, "pout", (
        "心情有点低落，陪我玩会儿嘛",
        "摸摸我嘛，有点不开心",
        "有点没精神，陪我玩个小游戏吧",
        "心里闷闷的，逗我开心一下嘛",
    )),
    "health": ("健康", 45, 54, "sit", (
        "有点没精神……把我照顾好一点嘛",
        "身体软绵绵的，吃饱睡好洗香香就会好啦",
        "状态不太好，陪我慢慢恢复嘛",
    )),
}
LOW_REMIND_COOLDOWN = 8 * 60        # 同一状态两次提醒至少间隔 8 分钟
LOW_REMIND_SEVERE_COOLDOWN = 4 * 60  # 严重低（<15 / 健康<38）间隔减半
LOW_REMIND_GLOBAL_GAP = 90          # 任意两次状态提醒至少间隔 90 秒
LOW_SEVERE = {"hunger": 15, "energy": 15, "cleanliness": 15,
              "mood": 15, "health": 38}

def low_stat_candidates(values):
    """低于提醒阈值的状态，按严重程度排序返回 [(比例, key, 值)]。
    比例=值/阈值，越小越严重——多状态同时低时优先提醒最严重的那个；
    健康阈值高，用比例比才不会把具体状态（饿/困/脏）挤掉。"""
    out = []
    for key, (_name, threshold, _recover, _pose, _lines) in LOW_STAT_DEFS.items():
        value = float(values.get(key, 100))
        if value < threshold:
            out.append((value / threshold, key, value))
    out.sort()
    return out

def pick_low_stat(values, last_reminded, last_any, now):
    """挑一个现在该提醒的状态 key，没有返回 None（纯函数）。
    last_reminded: {key: 上次提醒时间}；last_any: 上次任意状态提醒时间。
    全局间隔没到、或候选都在各自冷却里，都不提醒。"""
    if now - last_any < LOW_REMIND_GLOBAL_GAP:
        return None
    for _ratio, key, value in low_stat_candidates(values):
        cooldown = (LOW_REMIND_SEVERE_COOLDOWN
                    if value < LOW_SEVERE[key] else LOW_REMIND_COOLDOWN)
        if now - last_reminded.get(key, -1e18) >= cooldown:
            return key
    return None

def low_stat_recovered(values, last_reminded):
    """返回已恢复到恢复阈值以上、可以清掉冷却的状态 key 列表。
    清掉后下次再掉到阈值以下能立刻提醒，不用等旧冷却走完。"""
    out = []
    for key in list(last_reminded):
        _name, _threshold, recover, _pose, _lines = LOW_STAT_DEFS[key]
        if float(values.get(key, 100)) >= recover:
            out.append(key)
    return out

# ================= v8.7.2 状态分类 + 按钮悬停说明 =================
# 五维状态定义：key -> (标签, 状态条颜色, 分组标题深色)。
# 面板状态条和养成页分组标题共用这一份，颜色/图标永远一致。
STAT_DEFS = (
    ("hunger", "🍰 饱腹", "#ffa94d", "#e8590c"),
    ("energy", "⚡ 精力", "#ffd43b", "#e6a700"),
    ("cleanliness", "🫧 清洁", "#74c0fc", "#1971c2"),
    ("mood", "💗 心情", "#ff7aa2", "#d6336c"),
    ("health", "🌿 健康", "#69db7c", "#2b8a3e"),
)
STAT_LABEL = {k: label for k, label, _c, _d in STAT_DEFS}
STAT_COLOR = {k: color for k, _l, color, _d in STAT_DEFS}
STAT_TITLE_COLOR = {k: dark for k, _l, _c, dark in STAT_DEFS}

def care_groups():
    """面板养成页分组：[(状态key或growth, 标题, [action...])]。
    每个照顾动作恰好属于一组：喂食→饱腹、睡觉→精力、洗澡→清洁、
    散步+玩具→心情、学习→成长（消耗精力换学识）；健康由四项派生、
    没有专属按钮，页面上用说明文字讲清。"""
    return [
        ("hunger", "🍰 饱腹类 · 喂食", [f"feed:{k}" for k in FOOD_ITEMS]),
        ("energy", "⚡ 精力类 · 睡觉", ["sleep"]),
        ("cleanliness", "🫧 清洁类 · 洗澡", ["bath"]),
        ("mood", "💗 心情类 · 散步和玩具",
         ["walk"] + [f"toy:{k}" for k in TOY_ITEMS]),
        ("health", "🌿 健康类 · 由四项派生", []),
        ("growth", "📖 成长类 · 学习（消耗精力换学识）", ["study"]),
    ]

def action_tooltip(action, ctx=None):
    """按钮悬停说明：加哪一类、加多少、花费/消耗。纯函数。
    数值逐个对着实际效果函数核过（含 add_affection 附带的心情+2，
    所以如洗澡写心情+10=8+2）；食物的“健康加成”字段实际未生效
    （健康由四项派生），这里不虚报。ctx 可带 sleeping / inventory /
    toys_owned / unlocked_acc / affection / accessory 显示动态状态。"""
    ctx = ctx or {}
    if action.startswith("feed:"):
        key = action[5:]
        name, price, hunger, mood, _hp, aff, _pose, _line, stage = FOOD_ITEMS[key]
        parts = [f"饱腹+{hunger}", f"心情+{mood + 2}", "清洁-2",
                 f"好感+{aff}（厨艺Lv.3起+1、Lv.6起+2）", "厨艺+10", "经验+6"]
        if price == 0:
            parts.append("免费常备，随便喂")
        else:
            inv = ctx.get("inventory", {}).get(key, 0)
            parts.append(f"商店🪙{price}/个，喂食消耗背包1个（背包×{inv}）")
            if stage > 0:
                parts.append(f"「{STAGES[stage][1]}」阶段解锁购买")
        return f"{name}：" + "，".join(parts)
    if action.startswith("toy:"):
        key = action[4:]
        name, price, mood, skill, _line = TOY_ITEMS[key]
        owned = key in ctx.get("toys_owned", [])
        head = f"{name}：" if owned else f"{name}（未拥有，商店🪙{price}买一次永久玩）："
        return (head + f"心情+{mood + 2}，{SKILLS[skill]}+12，经验+8，好感+2")
    if action.startswith("acc:"):
        key = action[4:]
        name, need_lv, cost = ACCESSORIES[key]
        unlocked = key in ctx.get("unlocked_acc", ["bow"]) or \
            level_index(ctx.get("affection", 0)) >= need_lv
        wear = "摘下" if ctx.get("accessory") == key else "戴上"
        base = f"{name}：点一下{wear}，心情+5"
        return base if unlocked else \
            base + f"；未解锁：好感「{LEVELS[need_lv][1]}」或⭐{cost}解锁"
    if action.startswith("skin:"):
        key = action[5:]
        return f"面板皮肤「{THEME_NAMES.get(key, key)}」：点一下立即换上，面板/商店/气泡全跟着变，会保存"
    if action.startswith("rps:"):
        return ("猜拳：赢了心情+10、🪙+8、经验+8、好感+2、⭐+1；"
                "输了心情+7、🪙+2、经验+3、好感+1；平局心情+4、经验+4")
    if action.startswith("pomo:"):
        _p, minutes, kind = action.split(":")
        if kind == "focus":
            return (f"专注{minutes}分钟：完成时经验+50、🪙+40、学识+25、"
                    "好感+5、⭐+3、心情+12；她思考/看书陪你")
        return f"休息{minutes}分钟：结束时精力+10，她喝茶陪你"
    fixed = {
        "bath": "洗澡：清洁直接回满100，心情+10，经验+8，好感+2",
        "sleep": ("叫醒她：醒来后精力按-3/小时慢慢掉" if ctx.get("sleeping")
                  else "让她睡觉：睡觉时精力+30/小时恢复，点她一下或再点这里叫醒"),
        "study": ("学习10分钟：完成时学识+30、经验+45（吃学识等级加成）、"
                  "🪙+30、好感+3、心情+2；消耗精力-10、饱腹-5"),
        "walk": ("散步绕屏幕一圈：心情+14，运动+18，经验+15，好感+2；"
                 "消耗精力-8、清洁-6；散完回你放她的位置（锚点）"),
        "fetch": ("扔球：她追过去捡回来，心情+12，运动+16，经验+10，好感+2、"
                  "⭐+1，🪙+10（运动等级越高越多）；消耗精力-3、饱腹-2；捡完回锚点"),
        "hide": ("躲猫猫：她藏到屏幕边缘，点到她算找到——心情+14、🪙+15、"
                 "经验+12、好感+3、⭐+2，然后她走回锚点；60秒没找到她自己回来"),
        "heart_game": ("接爱心30秒：拖动她接掉下来的爱心，心情+12，运动+14，"
                       "🪙+接到的颗数，经验+8（接得越多越多），好感+3；消耗精力-5"),
        "party": ("跳舞派对30秒（舞蹈Lv.3起45秒）：心情+17，舞蹈+20，经验+12，"
                  "好感+3，🪙+10（舞蹈等级越高越多）；消耗精力-6"),
        "fortune": "今日运势：抽一签，心情+3，经验+2",
        "perform": "让她随机表演一个动作（跳舞/看书/喝茶/摇摆……看心情）",
        "shop": "商店：金币买食物（进背包）和玩具（买一次永久玩）",
        "quests": "每日/每周任务：完成后来领金币和经验，不做没损失、不催你",
        "diary": "她每天写的日记（陪她过完一天，第二天就有新的一篇）",
        "achievements": "成就图鉴：23个成就，解锁每个⭐+2、🪙+30、经验+30",
        "album": "收藏图鉴：装扮/食物/玩具/成就收集进度",
        "status": "养成状态：等级、五维、技能、性格、背包一览",
        "tray_status": "看托盘图标状态（创建失败时看 tray_debug.log）",
        "toggle_follow": "跟随鼠标：开着她会走过来跟着鼠标（关掉时停下的位置成为新锚点）",
        "toggle_sit": "坐在活动窗口上：贴着当前窗口顶边，窗口动她跟着走（关掉时坐的位置成为新锚点）",
        "toggle_particles": "季节粒子：雪花/花瓣/落叶/星星飘落效果开关",
        "toggle_visible": "显示/隐藏小叽（隐藏后用托盘图标或面板再显示）",
        "toggle_topmost": "置顶显示：关掉后她和面板可被其他窗口盖住",
        "toggle_click_through": "鼠标穿透：点击穿过她落到下层窗口；关要从托盘右键或面板设置",
        "toggle_entrance": "入场/退场动画：启动走进来、退出挥手变小消失（关掉直接出现/消失）",
        "toggle_low_reminders": "状态低时提醒我：饱腹/精力/清洁/心情<30或健康<45时她气泡提醒（带冷却）",
        "toggle_autostart": {
            "on": "开机自启动：已开启，下次开机她自己出来；点一下关闭",
            "stale": "开机自启动：已开启但路径是旧的，点一下更新到当前文件夹",
            "legacy": "开机自启动：旧版手动方式开着，点一下关闭并清理（再点用新方式开启）",
            "unsupported": "开机自启动：只支持 Windows",
        }.get(ctx.get("autostart_state"),
              "开机自启动：点一下开启，下次开机她自己出来（不用再手动放启动文件夹）"),
        "size_down": "变小一档（体型会保存）",
        "size_up": "变大一档（体型会保存）",
        "pomo_cancel": "取消正在进行的番茄钟（不给奖励）",
        "home": "回到她的位置：你上次把她放下的地方（锚点），散步/闲逛结束也回这里",
        "home_reset": "重置到右下角：锚点改回默认右下角，她也立刻过去",
        "quit": "让小叽回去睡觉（退出程序，先存档、播退场动画、移除托盘图标）",
    }
    return fixed.get(action, "")

def shop_tooltip(kind, key, ctx=None):
    """商店按钮悬停说明（买什么、花多少、买了有什么用）。"""
    ctx = ctx or {}
    if kind == "food":
        name, price, hunger, mood, _hp, aff, _pose, _line, stage = FOOD_ITEMS[key]
        inv = ctx.get("inventory", {}).get(key, 0)
        text = (f"买{name}：🪙{price}，进背包（现有×{inv}）；"
                f"喂时饱腹+{hunger}、心情+{mood + 2}、好感+{aff}")
        if stage > 0:
            text += f"；「{STAGES[stage][1]}」阶段解锁"
        return text
    name, price, mood, skill, _line = TOY_ITEMS[key]
    if key in ctx.get("toys_owned", []):
        return f"{name}：已拥有，在面板养成页心情类里玩（心情+{mood + 2}）"
    return (f"买{name}：🪙{price}，买一次永久玩；玩时心情+{mood + 2}、"
            f"{SKILLS[skill]}+12、经验+8")

# ================= v8.7.4 点击必有反馈 =================
# 根因（用户实机“点饱腹类没反应”）：免费食物逻辑本身会生效、×0
# 食物也有气泡，但反馈全在桌宠气泡里——面板居中打开时视线在面板
# 上，气泡在屏幕角落（还可能排在旧台词队列后面），面板数值变化
# 又不显眼，于是看起来像没反应。修法：面板顶部常驻提示行承接
# 每一次点击的结果（成功写数值、拦截写原因+下一步），气泡优先。
# v8.7.6：提示不再常驻占地方——成功约 4 秒、拦截/带动作（如去
# 商店）约 7 秒后恢复默认一行文案；新消息重置计时，悬停暂停。
NOTICE_DEFAULT = ("👆 点下面的按钮照顾她，结果会显示在这里", "info", None)
NOTICE_TTL_OK_MS = 4000        # 成功提示停留
NOTICE_TTL_WARN_MS = 7000      # 拦截/去商店提示停留（留够点击时间）

def notice_ttl_ms(kind, action):
    """提示行停留时长（纯函数）：拦截或带点击动作的给 7 秒，
    成功/普通给 4 秒；默认占位文案（info 且无动作、调用方不排
    计时）不在此列。"""
    return NOTICE_TTL_WARN_MS if (kind == "warn" or action) \
        else NOTICE_TTL_OK_MS

def feed_block(key, hunger, inventory, coins, stage_idx):
    """喂食拦截判定（纯函数）：能喂返回 None，不能喂返回
    (提示文案, 提示行点击动作或 None)。绝不静默。"""
    name, price, _h, _m, _hp, _aff, _pose, _line, stage = FOOD_ITEMS[key]
    if price > 0 and int((inventory or {}).get(key, 0)) <= 0:
        if stage_idx < stage:
            return (f"背包没有{name}（×0），「{STAGES[stage][1]}」阶段"
                    f"才能买（🪙{price}，你有🪙{coins}）——点这里去商店",
                    "shop")
        short = f"，还差🪙{price - coins}" if coins < price else ""
        return (f"背包没有{name}（×0）——点这里去商店买"
                f"（🪙{price}，你有🪙{coins}{short}）", "shop")
    if hunger >= 100:
        return (f"饱腹已经满啦（{int(hunger)}/100），{name}先留着，"
                "等她饿一点再喂", None)
    return None

def feed_success_text(key, hunger_before, hunger_after,
                      mood_before, mood_after, affection_gain, inv_left):
    """喂食成功提示（纯函数）：面板提示行写清数值前后变化。"""
    name = FOOD_ITEMS[key][0]
    text = (f"✅ 喂了{name}：饱腹 {int(hunger_before)}→{int(hunger_after)}"
            f"（+{int(round(hunger_after - hunger_before))}），"
            f"心情 {int(mood_before)}→{int(mood_after)}，"
            f"好感+{affection_gain}")
    if inv_left is not None:
        text += f"，背包还剩×{inv_left}"
    return text

def care_dim(action, ctx):
    """照顾按钮是否灰显（纯函数）：灰显=现在点多半被拦截，但仍可
    点击，点了会在提示行说明原因，不做成完全 disabled 的死按钮。
    ctx: hunger/cleanliness/inventory/toys_owned/studying/walking。"""
    ctx = ctx or {}
    if action.startswith("feed:"):
        key = action[5:]
        if ctx.get("hunger", 0) >= 100:
            return True
        return (FOOD_ITEMS[key][1] > 0
                and int(ctx.get("inventory", {}).get(key, 0)) <= 0)
    if action.startswith("toy:"):
        return action[4:] not in ctx.get("toys_owned", [])
    if action == "bath":
        return ctx.get("cleanliness", 0) >= 100
    if action == "study":
        return bool(ctx.get("studying"))
    if action in ("walk", "fetch", "hide"):
        return bool(ctx.get("walking"))
    return False

# ================= v8.7.3 面板皮肤（6 套主题）=================
# 每套主题必须齐全 THEME_KEYS 全部键（测试逐套校验）；THEME 是当前
# 生效主题的可变 dict，切换时原地 update，散落在各处的 THEME["x"]
# 引用不用改。按钮/页签/tooltip/气泡/子窗口/滚动条全走主题键，
# 不再有写死的白色。深色皮肤（夜空）文字用浅色、状态分组标题
# 用提亮版（stat_title），保证对比度可读。
_STAT_TITLE_LIGHT = {"hunger": "#e8590c", "energy": "#b8860b",
                     "cleanliness": "#1971c2", "mood": "#d6336c",
                     "health": "#2b8a3e", "growth": "#7048e8"}
_STAT_TITLE_DARK = {"hunger": "#ffa94d", "energy": "#ffd43b",
                    "cleanliness": "#74c0fc", "mood": "#ff8fab",
                    "health": "#69db7c", "growth": "#b197fc"}
THEMES = {
    "sakura": {   # 🌸 樱花粉（默认）
        "bg": "#fff5f8", "card": "#ffffff", "ink": "#7a4a5a",
        "title": "#d6336c", "accent": "#ec5f92", "accent_dark": "#d6336c",
        "accent_fg": "#ffffff", "track": "#ffe3ec",
        "btn": "#fff0f4", "btn_hover": "#ffd6e3", "btn_pressed": "#ffb3c6",
        "btn_border": "#ff8fab", "btn_fg": "#7a4a5a",
        "btn_hover_fg": "#a61e4d", "disabled_bg": "#f6e8ec",
        "disabled_fg": "#c4a3ad", "border": "#ffc2d1",
        "tab_bg": "#ffe3ec", "tab_fg": "#a61e4d",
        "tab_active_bg": "#ec5f92", "tab_active_fg": "#ffffff",
        "chip_bg": "#ffe3ec", "chip_fg": "#c2255c",
        "section_bg": "#fff0f4", "scroll_bg": "#ffb3c6",
        "scroll_trough": "#fff5f8", "scroll_active": "#ff8fab",
        "tooltip_bg": "#ffffff", "tooltip_fg": "#7a4a5a",
        "tooltip_border": "#ff8fab", "bubble_bg": "#ffffff",
        "bubble_fg": "#6b4a5a", "bubble_border": "#ffc2d1",
        "text_bg": "#fffdf5", "text_fg": "#6b4a5a",
        "stat_title": _STAT_TITLE_LIGHT, "font": "Microsoft YaHei"},
    "cream": {    # 🍮 奶油黄
        "bg": "#fffaf0", "card": "#ffffff", "ink": "#7a5c2e",
        "title": "#d97706", "accent": "#d97706", "accent_dark": "#b45309",
        "accent_fg": "#ffffff", "track": "#fef3c7",
        "btn": "#fff7e0", "btn_hover": "#fde68a", "btn_pressed": "#fcd34d",
        "btn_border": "#f59e0b", "btn_fg": "#7a5c2e",
        "btn_hover_fg": "#92400e", "disabled_bg": "#f5eedd",
        "disabled_fg": "#c9b896", "border": "#fcd34d",
        "tab_bg": "#fef3c7", "tab_fg": "#92400e",
        "tab_active_bg": "#d97706", "tab_active_fg": "#ffffff",
        "chip_bg": "#fef3c7", "chip_fg": "#b45309",
        "section_bg": "#fff7e0", "scroll_bg": "#fcd34d",
        "scroll_trough": "#fffaf0", "scroll_active": "#f59e0b",
        "tooltip_bg": "#ffffff", "tooltip_fg": "#7a5c2e",
        "tooltip_border": "#f59e0b", "bubble_bg": "#ffffff",
        "bubble_fg": "#6b5320", "bubble_border": "#fcd34d",
        "text_bg": "#fffdf5", "text_fg": "#6b5320",
        "stat_title": _STAT_TITLE_LIGHT, "font": "Microsoft YaHei"},
    "sky": {      # ☁️ 天空蓝
        "bg": "#f0f7ff", "card": "#ffffff", "ink": "#2c4a6b",
        "title": "#1971c2", "accent": "#2b8aef", "accent_dark": "#1971c2",
        "accent_fg": "#ffffff", "track": "#dbeafe",
        "btn": "#e7f2ff", "btn_hover": "#c5e0ff", "btn_pressed": "#a5cfff",
        "btn_border": "#74c0fc", "btn_fg": "#2c4a6b",
        "btn_hover_fg": "#1864ab", "disabled_bg": "#e3ebf5",
        "disabled_fg": "#9db4cc", "border": "#a5cfff",
        "tab_bg": "#dbeafe", "tab_fg": "#1864ab",
        "tab_active_bg": "#2b8aef", "tab_active_fg": "#ffffff",
        "chip_bg": "#dbeafe", "chip_fg": "#1971c2",
        "section_bg": "#e7f2ff", "scroll_bg": "#a5cfff",
        "scroll_trough": "#f0f7ff", "scroll_active": "#4dabf7",
        "tooltip_bg": "#ffffff", "tooltip_fg": "#2c4a6b",
        "tooltip_border": "#74c0fc", "bubble_bg": "#ffffff",
        "bubble_fg": "#2c4a6b", "bubble_border": "#a5cfff",
        "text_bg": "#f8fcff", "text_fg": "#2c4a6b",
        "stat_title": _STAT_TITLE_LIGHT, "font": "Microsoft YaHei"},
    "mint": {     # 🍃 薄荷绿
        "bg": "#f0fdf6", "card": "#ffffff", "ink": "#2b5c46",
        "title": "#0f9d63", "accent": "#10a86b", "accent_dark": "#087f4f",
        "accent_fg": "#ffffff", "track": "#d1fae5",
        "btn": "#e6f9ef", "btn_hover": "#b8f0d4", "btn_pressed": "#8fe3bb",
        "btn_border": "#34d399", "btn_fg": "#2b5c46",
        "btn_hover_fg": "#087f4f", "disabled_bg": "#e2f0e8",
        "disabled_fg": "#9dbfab", "border": "#8fe3bb",
        "tab_bg": "#d1fae5", "tab_fg": "#087f4f",
        "tab_active_bg": "#10a86b", "tab_active_fg": "#ffffff",
        "chip_bg": "#d1fae5", "chip_fg": "#0b8457",
        "section_bg": "#e6f9ef", "scroll_bg": "#8fe3bb",
        "scroll_trough": "#f0fdf6", "scroll_active": "#34d399",
        "tooltip_bg": "#ffffff", "tooltip_fg": "#2b5c46",
        "tooltip_border": "#34d399", "bubble_bg": "#ffffff",
        "bubble_fg": "#2b5c46", "bubble_border": "#8fe3bb",
        "text_bg": "#f8fffb", "text_fg": "#2b5c46",
        "stat_title": _STAT_TITLE_LIGHT, "font": "Microsoft YaHei"},
    "night": {    # 🌌 夜空星空（深色）
        "bg": "#1e2438", "card": "#2a3150", "ink": "#e6e9f5",
        "title": "#ffd43b", "accent": "#5c7cfa", "accent_dark": "#4263eb",
        "accent_fg": "#ffffff", "track": "#3b4470",
        "btn": "#333c63", "btn_hover": "#46538a", "btn_pressed": "#5768a8",
        "btn_border": "#748ffc", "btn_fg": "#e6e9f5",
        "btn_hover_fg": "#ffffff", "disabled_bg": "#2a3150",
        "disabled_fg": "#8a93b8", "border": "#5768a8",
        "tab_bg": "#2a3150", "tab_fg": "#c5cdf0",
        "tab_active_bg": "#5c7cfa", "tab_active_fg": "#ffffff",
        "chip_bg": "#3b4470", "chip_fg": "#ffd43b",
        "section_bg": "#262e4a", "scroll_bg": "#5768a8",
        "scroll_trough": "#1e2438", "scroll_active": "#748ffc",
        "tooltip_bg": "#2a3150", "tooltip_fg": "#e6e9f5",
        "tooltip_border": "#748ffc", "bubble_bg": "#2a3150",
        "bubble_fg": "#e6e9f5", "bubble_border": "#748ffc",
        "text_bg": "#232a45", "text_fg": "#e6e9f5",
        "stat_title": _STAT_TITLE_DARK, "font": "Microsoft YaHei"},
    "wood": {     # 🪵 原木暖棕
        "bg": "#faf3ea", "card": "#fffdf8", "ink": "#6b4a2f",
        "title": "#a0522d", "accent": "#b0722f", "accent_dark": "#8a4b1f",
        "accent_fg": "#ffffff", "track": "#f0e0cc",
        "btn": "#f7ecdc", "btn_hover": "#eed9ba", "btn_pressed": "#e2c491",
        "btn_border": "#c98a4b", "btn_fg": "#6b4a2f",
        "btn_hover_fg": "#7c3f21", "disabled_bg": "#efe6d8",
        "disabled_fg": "#bfab90", "border": "#e2c491",
        "tab_bg": "#f0e0cc", "tab_fg": "#7c3f21",
        "tab_active_bg": "#b0722f", "tab_active_fg": "#ffffff",
        "chip_bg": "#f0e0cc", "chip_fg": "#8a4b1f",
        "section_bg": "#f7ecdc", "scroll_bg": "#e2c491",
        "scroll_trough": "#faf3ea", "scroll_active": "#c98a4b",
        "tooltip_bg": "#fffdf8", "tooltip_fg": "#6b4a2f",
        "tooltip_border": "#c98a4b", "bubble_bg": "#fffdf8",
        "bubble_fg": "#6b4a2f", "bubble_border": "#e2c491",
        "text_bg": "#fffaf0", "text_fg": "#6b4a2f",
        "stat_title": _STAT_TITLE_LIGHT, "font": "Microsoft YaHei"},
}
THEME_ORDER = ("sakura", "cream", "sky", "mint", "night", "wood")
THEME_NAMES = {"sakura": "🌸 樱花粉", "cream": "🍮 奶油黄",
               "sky": "☁️ 天空蓝", "mint": "🍃 薄荷绿",
               "night": "🌌 夜空星空", "wood": "🪵 原木暖棕"}
THEME_KEYS = frozenset(THEMES["sakura"].keys())
DEFAULT_SKIN = "sakura"
THEME = dict(THEMES[DEFAULT_SKIN])

def resolve_skin(name):
    """存档里的皮肤名校验：不认识/缺失（旧存档）回默认樱花粉。"""
    return name if name in THEMES else DEFAULT_SKIN

def apply_skin(name):
    """把 THEME 原地切换成指定皮肤，返回生效的皮肤 key。"""
    key = resolve_skin(name)
    THEME.clear()
    THEME.update(THEMES[key])
    return key

def rounded_rect(c, x1, y1, x2, y2, r, **kw):
    """在 canvas 上画圆角矩形（smooth polygon）。"""
    pts = [x1 + r, y1, x2 - r, y1, x2, y1, x2, y1 + r, x2, y2 - r, x2, y2,
           x2 - r, y2, x1 + r, y2, x1, y2, x1, y2 - r, x1, y1 + r, x1, y1]
    return c.create_polygon(pts, smooth=True, **kw)

# ================= v8.7.7 开机自启动（纯逻辑 + winreg 适配）=================
# 机制：当前用户注册表 HKCU\...\CurrentVersion\Run 写一个值，
# 指向 "pythonw.exe" "…\app\chi_pet_standalone.py"。选它不选
# shell:startup 放 bat/lnk 的理由：免管理员、不用生成快捷方式文件、
# pythonw 直跑脚本不闪黑窗口（bat 会闪）、开关状态读注册表就能
# 核实、关闭删值即净。脚本找精灵图/存档全基于 __file__ 所在目录
# （HERE），不依赖工作目录，所以 Run 里不用设 cwd。路径含空格/
# 中文时两个路径都加引号，注册表 REG_SZ 存 Unicode 没问题。
# 开关状态以系统实际为准，不存存档字段假装：注册表值与当前命令
# 一致=on；有值但指向旧路径（移动过文件夹）=stale，显示已开启
# 并自动修正到当前路径；注册表没有、但 shell:startup 里有旧版
# 手动放的自启文件=legacy，同样显示已开启（点了是真关闭并清理，
# 再点用注册表方式开启），避免“显示关着其实开机自己出来”。
AUTOSTART_REG_KEY = r"Software\Microsoft\Windows\CurrentVersion\Run"
AUTOSTART_VALUE_NAME = "ChiDesktopPet"
# 旧版手动自启文件里认小叽的标记（全小写比对）
CHI_START_MARKERS = ("chi_pet_standalone", "start-chi", "chi-desktop-pet")

def autostart_command(executable=None, script=None, exists=os.path.exists):
    """拼自启动命令（纯函数）：优先 pythonw（不闪黑窗口）。

    当前进程是 python.exe 启动的（如手动 python 跑）就找同目录的
    pythonw.exe 换上；py.exe 启动器同理换 pyw.exe；找不到就用
    当前解释器原样（能跑，只是可能闪一下控制台）。
    """
    exe = executable or sys.executable or "pythonw.exe"
    # 用 ntpath 拆：Windows 路径的反斜杠在任何平台都认
    import ntpath
    folder, base = ntpath.split(exe)
    low = base.lower()
    if low in ("python.exe", "py.exe"):
        cand = ntpath.join(folder, "pythonw.exe" if low == "python.exe"
                           else "pyw.exe")
        if exists(cand):
            exe = cand
    script = script or os.path.abspath(__file__)
    return f'"{exe}" "{script}"'

def _norm_autostart_cmd(cmd):
    """命令规范化比对：大小写/斜杠方向/多余空格不算路径变化。"""
    return " ".join(str(cmd or "").replace("/", "\\").lower().split())

def autostart_state(value, command):
    """注册表值 -> 状态（纯函数）：off 没有值 / on 与当前命令一致 /
    stale 有值但指向别处（旧路径或旧启动方式，需要修正）。"""
    if not value or not str(value).strip():
        return "off"
    return "on" if _norm_autostart_cmd(value) == \
        _norm_autostart_cmd(command) else "stale"

def autostart_toggle_plan(state):
    """点一次开关该做什么（纯函数）：on/legacy->off 真关闭；
    off->on 开启；stale->fix 修正路径（不误关，用户再点才关）；
    unsupported/error->none 只提示不乱动。"""
    return {"on": "off", "legacy": "off", "off": "on",
            "stale": "fix"}.get(state, "none")

def _is_chi_start_text(text):
    low = str(text or "").lower()
    return any(m in low for m in CHI_START_MARKERS)

def clean_legacy_bat_bytes(data):
    """清理旧手动自启 bat/cmd 里启动小叽的行（纯函数，按字节处理
    不碰编码，他那个 bat 可能还顺带启动别的桌宠，绝不能整删）。

    返回 (动作, 新内容)：none 没小叽的行不动 / edit 删掉小叽行、
    其余原样保留 / delete 删完只剩空行注释之类，整个文件可删。
    """
    lines = data.splitlines(keepends=True)
    kept, removed = [], False
    for line in lines:
        if _is_chi_start_text(line.decode("utf-8", "ignore")) or \
                _is_chi_start_text(line.decode("gbk", "ignore")):
            removed = True
        else:
            kept.append(line)
    if not removed:
        return "none", data
    meaningful = []
    for line in kept:
        s = line.decode("utf-8", "ignore").strip().lower()
        if s and not s.startswith(("rem ", "rem\t", "::", "@echo",
                                   "echo", "chcp", "exit", "pause")):
            meaningful.append(s)
    if not meaningful:
        return "delete", b""
    return "edit", b"".join(kept)

def legacy_lnk_is_chi(filename, data):
    """启动文件夹里的 .lnk 是不是只启动小叽（纯函数）。

    文件名带 start-chi/chi-desktop-pet，或快捷方式内容（目标路径
    以 UTF-16 存）里有小叽标记，就认。但 chi-pets-autostart 这类
    可能一个快捷方式带起两个桌宠的，不删、只提醒（返回 warn），
    免得把另一个桌宠的自启也误杀。
    返回 "delete" / "warn" / "none"。
    """
    name = os.path.basename(str(filename)).lower()
    if "chi-pets" in name:
        return "warn"
    if "start-chi" in name or "chi-desktop-pet" in name:
        return "delete"
    if data:
        for enc in ("utf-16le", "utf-8", "gbk"):
            if _is_chi_start_text(data.decode(enc, "ignore")):
                return "delete"
    return "none"

def startup_folder(env=None):
    """当前用户 shell:startup 文件夹路径（纯函数）。"""
    appdata = (env or os.environ).get("APPDATA", "")
    if not appdata:
        return ""
    return os.path.join(appdata, "Microsoft", "Windows",
                        "Start Menu", "Programs", "Startup")

def scan_legacy_startup(folder=None):
    """扫启动文件夹里旧版手动自启文件，返回 [(路径, 动作)]，
    动作 delete/edit/warn（edit 的新内容清理时现算）。只扫不改。"""
    folder = startup_folder() if folder is None else folder
    out = []
    if not folder or not os.path.isdir(folder):
        return out
    try:
        names = sorted(os.listdir(folder))
    except OSError:
        return out
    for name in names:
        path = os.path.join(folder, name)
        low = name.lower()
        if not os.path.isfile(path):
            continue
        try:
            if low.endswith((".bat", ".cmd")):
                with open(path, "rb") as f:
                    action, _new = clean_legacy_bat_bytes(f.read())
                if action != "none":
                    out.append((path, action))
            elif low.endswith(".lnk"):
                with open(path, "rb") as f:
                    action = legacy_lnk_is_chi(name, f.read())
                if action != "none":
                    out.append((path, action))
        except OSError:
            continue
    return out

def cleanup_legacy_startup(folder=None):
    """清理旧手动自启（避免和注册表自启开机双开；单实例 mutex
    本来也会拦住第二个，但没必要让它白跑一趟）。

    bat/cmd 只删小叽的行、其余保留；只剩空壳就删文件；只指向
    小叽的 .lnk 删掉；可能带起两个桌宠的只提醒不删。
    返回说明字符串列表（给提示行用），没清理到返回空列表。
    """
    notes = []
    for path, action in scan_legacy_startup(folder):
        name = os.path.basename(path)
        try:
            if action == "warn":
                notes.append(f"启动文件夹里的 {name} 可能还带别的"
                             "程序，没动它")
            elif action == "edit":
                with open(path, "rb") as f:
                    _a, new = clean_legacy_bat_bytes(f.read())
                with open(path, "wb") as f:
                    f.write(new)
                notes.append(f"已从 {name} 里去掉小叽的旧自启行"
                             "（其余保留）")
            else:   # delete
                os.remove(path)
                notes.append(f"已清掉旧手动自启 {name}")
        except OSError as exc:
            notes.append(f"{name} 没清掉（{exc}），可手动删")
    return notes

class _WinRegAutostart:
    """HKCU Run 键读写（仅 Windows，winreg 标准库）。

    接口 read()->str|None / write(cmd) / delete()，测试可用假
    对象替换。只动自己那个值名，绝不碰别人的自启项。
    """
    def __init__(self, reg=None):
        if reg is None:
            import winreg
            reg = winreg
        self.reg = reg

    def read(self):
        reg = self.reg
        try:
            with reg.OpenKey(reg.HKEY_CURRENT_USER,
                             AUTOSTART_REG_KEY) as key:
                value, _kind = reg.QueryValueEx(key,
                                                AUTOSTART_VALUE_NAME)
                return value
        except FileNotFoundError:
            return None

    def write(self, command):
        reg = self.reg
        with reg.CreateKey(reg.HKEY_CURRENT_USER,
                           AUTOSTART_REG_KEY) as key:
            reg.SetValueEx(key, AUTOSTART_VALUE_NAME, 0,
                           reg.REG_SZ, command)

    def delete(self):
        reg = self.reg
        try:
            with reg.OpenKey(reg.HKEY_CURRENT_USER, AUTOSTART_REG_KEY,
                             0, reg.KEY_SET_VALUE) as key:
                reg.DeleteValue(key, AUTOSTART_VALUE_NAME)
        except FileNotFoundError:
            pass

def make_autostart_backend(platform=None):
    """Windows 返回注册表后端，非 Windows 返回 None（优雅降级：
    按钮显示不支持、点了提示，不报错）。"""
    if (platform or sys.platform) != "win32":
        return None
    try:
        return _WinRegAutostart()
    except Exception:
        return None

# ================= v8 系统托盘（纯 ctypes，零依赖）=================
# 菜单结构是纯数据，方便测试：(action, 标签) / (None, 标签, [子菜单]) / ("check:key", 标签) / ("-", "")
TRAY_MENU = [
    ("open_dashboard", "🌸 打开面板"),
    ("toggle_visible", "显示/隐藏小叽"),
    ("-", ""),
    ("status", "📊 状态面板"),
    ("shop", "🛒 商店"),
    ("quests", "🌸 每日任务"),
    ("diary", "📔 小叽的日记"),
    ("album", "📖 收藏图鉴"),
    ("-", ""),
    (None, "🎮 一起玩", [
        (None, "✊✌️🖐️ 猜拳", [("rps_rock", "✊ 出石头"),
                                  ("rps_scissors", "✌️ 出剪刀"),
                                  ("rps_paper", "🖐️ 出布")]),
        ("fetch", "🎾 扔球"),
        ("hide", "🙈 躲猫猫"),
        ("heart_game", "💗 接爱心"),
        ("party", "💃 跳舞派对"),
        ("fortune", "🔮 今日运势"),
    ]),
    (None, "🌱 养成", [
        ("feed_cake", "🍰 喂草莓蛋糕"),
        ("feed_dango", "🍡 喂团子"),
        ("feed_tea", "🍵 喂热茶"),
        ("bath", "🫧 洗澡"),
        ("sleep", "💤 睡觉/叫醒"),
        ("study", "📖 学习 10 分钟"),
        ("walk", "🚶 散步一圈"),
    ]),
    ("-", ""),
    ("check:follow", "跟随鼠标"),
    ("check:sit_window", "坐在活动窗口上"),
    ("check:particles", "季节粒子"),
    ("check:topmost", "置顶显示"),
    ("check:click_through", "鼠标穿透（用托盘关闭）"),
    ("check:entrance_animation", "入场/退场动画"),
    ("check:low_stat_reminders", "状态低时提醒我"),
    ("check:autostart", "🚀 开机自启动"),
    (None, "🎨 面板皮肤",
     [(f"skin:{k}", THEME_NAMES[k]) for k in THEME_ORDER]),
    ("-", ""),
    ("quit", "退出小叽"),
]

# 托盘左键面板页签与全部按钮 action（纯数据，方便测试校验每个按钮都有处理）
DASHBOARD_TABS = (("care", "🌱 养成"), ("play", "🎮 一起玩"),
                  ("collect", "🖼 收集"), ("settings", "⚙ 设置"))

def dashboard_actions():
    acts = ["bath", "sleep", "study", "walk",
            "fetch", "hide", "heart_game", "party", "fortune",
            "shop", "quests", "diary", "achievements", "album",
            "toggle_follow", "toggle_sit", "toggle_particles", "toggle_visible",
            "toggle_topmost", "toggle_click_through",
            "toggle_entrance", "toggle_low_reminders", "toggle_autostart",
            "size_down", "size_up", "pomo_cancel", "home", "home_reset",
            "perform", "quit",
            "status", "tray_status"]
    acts += [f"feed:{k}" for k in FOOD_ITEMS]
    acts += [f"toy:{k}" for k in TOY_ITEMS]
    acts += [f"acc:{k}" for k in ACCESSORIES]
    acts += [f"rps:{k}" for k in RPS]
    acts += ["pomo:25:focus", "pomo:50:focus", "pomo:5:rest"]
    acts += [f"skin:{k}" for k in THEME_ORDER]
    return acts

def tray_actions(menu=TRAY_MENU):
    """展开菜单里全部 action 名（测试/校验用）。"""
    out = []
    for item in menu:
        if item[0] and item[0] != "-":
            out.append(item[0])
        if len(item) > 2:
            out.extend(tray_actions(item[2]))
    return out

class TrayIcon:
    """Windows 系统托盘图标：message-only 窗口 + Shell_NotifyIconW。
    独立线程跑消息循环，命令经 queue 回主线程；失败写 tray_debug.log 并通知主线程。

    v8.1 修复：所有 Win32 函数都声明 argtypes/restype。64 位下不声明时
    ctypes 默认按 32 位 int 截断返回值，GetModuleHandleW/CreateWindowExW/
    LoadImageW 的句柄会被截断，CreateWindowExW 拿到垃圾 hInstance 直接
    失败 —— 这是 v8 托盘图标不出现的根因。"""
    WM_TRAY = 0x0400 + 20          # WM_USER + 20
    WM_LBUTTONUP = 0x0202
    WM_LBUTTONDBLCLK = 0x0203
    WM_RBUTTONUP = 0x0205
    WM_TIMER = 0x0113
    WM_DESTROY = 0x0002
    WM_CLOSE = 0x0010
    NIM_ADD, NIM_MODIFY, NIM_DELETE = 0, 1, 2

    def __init__(self, icon_path, cmd_queue, state, log_path=None):
        self.icon_path = os.path.abspath(icon_path)
        self.queue = cmd_queue
        self.state = state          # dict: tooltip / checks，由主线程更新
        self.log_path = log_path
        self.hwnd = None
        self.hicon = None
        self.thread = None
        self.status = "托盘启动中……"
        self._added = False
        self._retried = False
        self._last_tip = ""
        self._taskbar_created = 0
        self._wndproc = None        # 强引用防 GC
        self._wc = None
        self._class_name = f"ChiDesktopPetTray_{os.getpid()}"

    def _log(self, msg):
        line = f"[{time.strftime('%H:%M:%S')}] {msg}"
        try:
            if self.log_path:
                with open(self.log_path, "a", encoding="utf-8") as f:
                    f.write(line + chr(10))
        except Exception:
            pass

    # ---- Win32 结构 ----
    @staticmethod
    def _structures():
        class NOTIFYICONDATAW(ctypes.Structure):
            _fields_ = [("cbSize", wintypes.DWORD), ("hWnd", wintypes.HWND),
                        ("uID", wintypes.UINT), ("uFlags", wintypes.UINT),
                        ("uCallbackMessage", wintypes.UINT), ("hIcon", wintypes.HICON),
                        ("szTip", wintypes.WCHAR * 128),
                        ("dwState", wintypes.DWORD), ("dwStateMask", wintypes.DWORD),
                        ("szInfo", wintypes.WCHAR * 256),
                        ("uTimeoutOrVersion", wintypes.UINT),
                        ("szInfoTitle", wintypes.WCHAR * 64),
                        ("dwInfoFlags", wintypes.DWORD),
                        ("guidItem", ctypes.c_byte * 16),
                        ("hBalloonIcon", wintypes.HICON)]
        class WNDCLASSW(ctypes.Structure):
            _fields_ = [("style", wintypes.UINT), ("lpfnWndProc", ctypes.c_void_p),
                        ("cbClsExtra", ctypes.c_int), ("cbWndExtra", ctypes.c_int),
                        ("hInstance", wintypes.HINSTANCE), ("hIcon", wintypes.HICON),
                        ("hCursor", wintypes.HANDLE), ("hbrBackground", wintypes.HANDLE),
                        ("lpszMenuName", wintypes.LPCWSTR), ("lpszClassName", wintypes.LPCWSTR)]
        return NOTIFYICONDATAW, WNDCLASSW

    @staticmethod
    def _dlls():
        """带 use_last_error 的 DLL 句柄 + 全部函数签名（64 位句柄不截断）。"""
        user32 = ctypes.WinDLL("user32", use_last_error=True)
        shell32 = ctypes.WinDLL("shell32", use_last_error=True)
        kernel32 = ctypes.WinDLL("kernel32", use_last_error=True)
        VP, DW, UI, HW = ctypes.c_void_p, wintypes.DWORD, wintypes.UINT, wintypes.HWND
        user32.RegisterClassW.argtypes = [VP]; user32.RegisterClassW.restype = wintypes.ATOM
        user32.CreateWindowExW.argtypes = [DW, wintypes.LPCWSTR, wintypes.LPCWSTR, DW,
                                           ctypes.c_int, ctypes.c_int, ctypes.c_int,
                                           ctypes.c_int, HW, VP, wintypes.HINSTANCE, VP]
        user32.CreateWindowExW.restype = HW
        user32.DestroyWindow.argtypes = [HW]; user32.DestroyWindow.restype = wintypes.BOOL
        user32.DefWindowProcW.argtypes = [HW, UI, wintypes.WPARAM, wintypes.LPARAM]
        user32.DefWindowProcW.restype = ctypes.c_ssize_t
        user32.GetMessageW.argtypes = [VP, HW, UI, UI]; user32.GetMessageW.restype = ctypes.c_int
        user32.TranslateMessage.argtypes = [VP]; user32.TranslateMessage.restype = wintypes.BOOL
        user32.DispatchMessageW.argtypes = [VP]; user32.DispatchMessageW.restype = ctypes.c_ssize_t
        user32.PostMessageW.argtypes = [HW, UI, wintypes.WPARAM, wintypes.LPARAM]
        user32.PostMessageW.restype = wintypes.BOOL
        user32.PostQuitMessage.argtypes = [ctypes.c_int]; user32.PostQuitMessage.restype = None
        user32.RegisterWindowMessageW.argtypes = [wintypes.LPCWSTR]
        user32.RegisterWindowMessageW.restype = UI
        user32.LoadImageW.argtypes = [wintypes.HINSTANCE, wintypes.LPCWSTR, UI,
                                      ctypes.c_int, ctypes.c_int, UI]
        user32.LoadImageW.restype = VP
        user32.LoadIconW.argtypes = [wintypes.HINSTANCE, VP]; user32.LoadIconW.restype = VP
        user32.SetTimer.argtypes = [HW, ctypes.c_size_t, UI, VP]
        user32.SetTimer.restype = ctypes.c_size_t
        user32.CreatePopupMenu.argtypes = []; user32.CreatePopupMenu.restype = VP
        user32.AppendMenuW.argtypes = [VP, UI, ctypes.c_size_t, wintypes.LPCWSTR]
        user32.AppendMenuW.restype = wintypes.BOOL
        user32.GetCursorPos.argtypes = [VP]; user32.GetCursorPos.restype = wintypes.BOOL
        user32.SetForegroundWindow.argtypes = [HW]; user32.SetForegroundWindow.restype = wintypes.BOOL
        user32.TrackPopupMenu.argtypes = [VP, UI, ctypes.c_int, ctypes.c_int,
                                          ctypes.c_int, HW, VP]
        user32.TrackPopupMenu.restype = ctypes.c_int
        user32.DestroyMenu.argtypes = [VP]; user32.DestroyMenu.restype = wintypes.BOOL
        shell32.Shell_NotifyIconW.argtypes = [DW, VP]
        shell32.Shell_NotifyIconW.restype = wintypes.BOOL
        kernel32.GetModuleHandleW.argtypes = [wintypes.LPCWSTR]
        kernel32.GetModuleHandleW.restype = wintypes.HINSTANCE
        return user32, shell32, kernel32

    def start(self):
        try:
            self.thread = threading.Thread(target=self._run, daemon=True, name="chi-tray")
            self.thread.start()
            return True
        except Exception as e:
            self.status = f"托盘线程启动失败：{e}"
            self._log(self.status)
            return False

    def stop(self):
        try:
            if self.hwnd:
                user32, _, _ = self._dlls()
                user32.PostMessageW(self.hwnd, self.WM_CLOSE, 0, 0)
        except Exception:
            pass

    def _tip(self):
        tip = self.state.get("tooltip") or "小叽"
        # 去掉 BMP 外字符（emoji 代理对在 szTip 里可能截断/报错）
        return "".join(ch for ch in tip if ord(ch) <= 0xFFFF)[:127]

    def _notify(self, code):
        NOTIFYICONDATAW, _ = self._structures()
        nid = NOTIFYICONDATAW()
        nid.cbSize = ctypes.sizeof(NOTIFYICONDATAW)
        nid.hWnd = self.hwnd
        nid.uID = 1
        nid.uFlags = 0x01 | 0x02 | 0x04   # NIF_MESSAGE | NIF_ICON | NIF_TIP
        nid.uCallbackMessage = self.WM_TRAY
        nid.hIcon = self.hicon
        nid.szTip = self._tip()
        _, shell32, _ = self._dlls()
        ctypes.set_last_error(0)
        ok = shell32.Shell_NotifyIconW(code, ctypes.byref(nid))
        err = ctypes.get_last_error()
        self._log(f"Shell_NotifyIconW(code={code}) -> {bool(ok)} "
                  f"cbSize={nid.cbSize} hwnd={self.hwnd} hicon={self.hicon} err={err}")
        if ok:
            self._last_tip = nid.szTip
        return bool(ok)

    def _build_menu(self, user32, items, id_map):
        menu = user32.CreatePopupMenu()
        checks = self.state.get("checks", {})
        for item in items:
            action, label = item[0], item[1]
            if action == "-":
                user32.AppendMenuW(menu, 0x00000800, 0, None)   # MF_SEPARATOR
            elif len(item) > 2:
                sub = self._build_menu(user32, item[2], id_map)
                user32.AppendMenuW(menu, 0x00000010, sub, label)  # MF_POPUP
            else:
                mid = 1000 + len(id_map)
                id_map[mid] = action
                flags = 0x00000008 if (action.startswith("check:")
                                       and checks.get(action[6:])) else 0
                user32.AppendMenuW(menu, flags, mid, label)
        return menu

    def _show_menu(self):
        user32, _, _ = self._dlls()
        id_map = {}
        menu = self._build_menu(user32, TRAY_MENU, id_map)
        pt = wintypes.POINT()
        user32.GetCursorPos(ctypes.byref(pt))
        user32.SetForegroundWindow(self.hwnd)
        cmd = user32.TrackPopupMenu(menu, 0x0002 | 0x0100, pt.x, pt.y, 0,
                                    self.hwnd, None)  # RIGHTBUTTON|RETURNCMD
        user32.PostMessageW(self.hwnd, 0, 0, 0)       # WM_NULL，菜单正常关闭
        user32.DestroyMenu(menu)
        if cmd in id_map:
            self.queue.put(id_map[cmd])

    def _fail(self, reason):
        self.status = f"托盘图标创建失败：{reason}（看 tray_debug.log）"
        self._log("FAIL " + reason)
        self.queue.put("__tray_failed__")

    def _run(self):
        try:
            user32, shell32, kernel32 = self._dlls()
            _, WNDCLASSW = self._structures()
            WNDPROC = ctypes.WINFUNCTYPE(ctypes.c_ssize_t, wintypes.HWND,
                                         wintypes.UINT, wintypes.WPARAM, wintypes.LPARAM)
            tray = self

            def wndproc(hwnd, msg, wparam, lparam):
                try:
                    if msg == tray.WM_TRAY:
                        event = lparam & 0xFFFF
                        if event == tray.WM_RBUTTONUP:
                            tray._show_menu()
                        elif event == tray.WM_LBUTTONDBLCLK:
                            tray._last_dblclick = time.time()
                            tray.queue.put("toggle_visible")
                        elif event == tray.WM_LBUTTONUP:
                            # 单击左键直接开面板；双击的第二次抬起不重复开
                            if time.time() - getattr(tray, "_last_dblclick", 0) > 0.45:
                                tray.queue.put("open_dashboard")
                        return 0
                    if tray._taskbar_created and msg == tray._taskbar_created:
                        tray._added = tray._notify(tray.NIM_ADD)
                        return 0
                    if msg == tray.WM_TIMER:
                        if not tray._added and not tray._retried:
                            tray._retried = True     # Explorer 没就绪时 2 秒后重试一次
                            tray._added = tray._notify(tray.NIM_ADD)
                            if tray._added:
                                tray.status = "托盘图标正常（重试成功）"
                            else:
                                tray._fail("NIM_ADD 两次都失败")
                        elif tray._added and tray._tip() != tray._last_tip:
                            tray._notify(tray.NIM_MODIFY)
                        return 0
                    if msg == tray.WM_CLOSE:
                        if tray._added:
                            tray._notify(tray.NIM_DELETE)
                            tray._added = False
                        user32.DestroyWindow(hwnd)
                        return 0
                    if msg == tray.WM_DESTROY:
                        user32.PostQuitMessage(0)
                        return 0
                except Exception as e:
                    tray._log(f"wndproc 异常：{e!r}")
                return user32.DefWindowProcW(hwnd, msg, wparam, lparam)

            self._wndproc = WNDPROC(wndproc)   # 强引用防 GC
            hinst = kernel32.GetModuleHandleW(None)
            self._log(f"start icon={self.icon_path} exists={os.path.exists(self.icon_path)} "
                      f"hinst={hinst}")
            wc = WNDCLASSW()
            wc.lpfnWndProc = ctypes.cast(self._wndproc, ctypes.c_void_p)
            wc.hInstance = hinst
            wc.lpszClassName = self._class_name
            self._wc = wc                      # 强引用防 GC
            ctypes.set_last_error(0)
            atom = user32.RegisterClassW(ctypes.byref(wc))
            self._log(f"RegisterClassW -> atom={atom} err={ctypes.get_last_error()}")
            ctypes.set_last_error(0)
            self.hwnd = user32.CreateWindowExW(
                0, self._class_name, "ChiTray", 0, 0, 0, 0, 0,
                ctypes.c_void_p(-3), None, hinst, None)   # HWND_MESSAGE
            self._log(f"CreateWindowExW -> hwnd={self.hwnd} err={ctypes.get_last_error()}")
            if not self.hwnd:
                self._fail("CreateWindowExW 失败")
                return
            self._taskbar_created = user32.RegisterWindowMessageW("TaskbarCreated")
            # 图标：绝对路径 chi.ico，失败用系统默认（保证至少有图标）
            ctypes.set_last_error(0)
            self.hicon = user32.LoadImageW(None, self.icon_path, 1, 32, 32,
                                           0x00000010)  # IMAGE_ICON|LR_LOADFROMFILE
            self._log(f"LoadImageW(chi.ico) -> {self.hicon} err={ctypes.get_last_error()}")
            if not self.hicon:
                self.hicon = user32.LoadIconW(None, ctypes.c_void_p(32512))
                self._log(f"LoadIconW(IDI_APPLICATION) -> {self.hicon}")
            if not self.hicon:
                self._fail("图标加载失败")
                return
            self._added = self._notify(self.NIM_ADD)
            if self._added:
                self.status = "托盘图标正常"
            user32.SetTimer(self.hwnd, 1, 2000, None)   # tooltip 刷新 + NIM_ADD 重试
            msg = wintypes.MSG()
            while user32.GetMessageW(ctypes.byref(msg), None, 0, 0) > 0:
                user32.TranslateMessage(ctypes.byref(msg))
                user32.DispatchMessageW(ctypes.byref(msg))
            self._log("tray thread exit")
        except Exception as e:
            self._fail(f"异常 {e!r}")


class Pet:
    def __init__(self, root):
        self.root = root
        self.save = load_save()
        self.bases = {}
        for n in POSES:
            self.bases[(n, 1)] = tk.PhotoImage(file=os.path.join(HERE, f"chi_{n}.png"))
            self.bases[(n, -1)] = tk.PhotoImage(file=os.path.join(HERE, f"chi_{n}_flip.png"))

        self.height = int(self.save.get("height", 190))
        self.follow = bool(self.save.get("follow"))
        self.particles_on = bool(self.save.get("particles", True))
        self.sit_window = bool(self.save.get("sit_window"))
        self.topmost = bool(self.save.get("topmost", True))
        self.click_through = bool(self.save.get("click_through", False))
        self.entrance_animation = bool(self.save.get("entrance_animation", True))
        self.low_stat_reminders = bool(self.save.get("low_stat_reminders", True))
        self.skin = apply_skin(self.save.get("skin"))   # v8.7.3 面板皮肤
        self.facing = 1
        self.state = "idle"
        self.state_until = 0
        self.jump_t = None
        self.drag = None
        self.moved = False
        self.wander = None
        self.vy = 0
        self.falling = False
        self.fall_start = 0.0     # v8.7.9 下落开始时刻（姿势交替/台词）
        self.fall_dist = 0.0      # 本次落差（终端速度/落地反馈强度）
        self.fall_dx = 0          # 下落左右摆动绘制偏移
        self.land_t = None        # 落地时刻（压扁回弹）
        self._last_fall_line = 0.0
        self.lean_x = self.lean_y = 0.0
        self.clicks = []
        self.last_mouse = (0, 0)
        self.mouse_still = time.time()
        self.next_blink = time.time() + 2
        self.next_action = time.time() + random.uniform(5, 9)
        self.next_phrase = time.time() + random.uniform(30, 60)
        self.bubble_until = 0
        self.bubble_queue = []
        self.bubble_shown = False   # v8.7.1：气泡是否在窗口里（原点补偿用）
        self.bubble_size = (0, 0)   # 最近一次气泡画布尺寸 (w, h)
        self._bob = 0               # 最近一帧呼吸起伏（即时重定位窗口用）
        self._jy = 0                # 最近一帧跳跃偏移
        self.particles = []       # [x,y,vy,life,char,color]
        self.ambient = []         # 季节粒子 [x,y,vx,vy,char,color]
        self.pomodoro_end = None
        self.pomodoro_kind = None
        self.game = None          # {"score":int,"end":t,"hearts":[[x,y,vy],...]}
        self.win_rect = None
        self.seat_xy = None      # 坐窗口的目标点（从当前位置平滑滑过去）
        self.mood = float(self.save.get("mood", 70))
        self.accessory = self.save.get("accessory")
        self.fetch = None         # 扔球状态机
        self.hide = None          # 躲猫猫 {"end":t,"next_hint":t}
        self.party_end = 0
        self.party_next = 0
        self.pat_combo = 0
        self.last_pat = 0
        self._checking_ach = False
        # ---- 养成状态 ----
        self.hunger = float(self.save.get("hunger", 80))
        self.energy = float(self.save.get("energy", 85))
        self.cleanliness = float(self.save.get("cleanliness", 90))
        self.sleeping = False
        self.study_end = None
        self.walk_tour = None
        self.last_tick = time.time()
        self._last_tick_error = 0   # v8.7.8 tick 异常报告节流
        self.next_event = time.time() + random.uniform(1200, 2400)
        self.next_autosave = time.time() + 60
        # ---- v8.7 入场/退场/状态低提醒 ----
        self.entrance = None        # {"start","from_x","to_x","y","greeted"}
        self.exiting = False
        self.exit_start = 0
        self.exit_scale = 1.0
        self._exit_hearts = False
        self.exit_imgs = {}         # (pose, facing, 档位) -> 缩小图，退场时预生成
        self._quit_done = False
        self._greeting = ""
        self.last_low_reminded = {}  # key -> 上次提醒时间（冷却）
        self.last_low_any = 0
        self.low_line_idx = {}       # key -> 台词轮换下标
        self.next_low_check = time.time() + 18  # 启动后先打招呼，稍后再查状态
        self.windows = {}
        self.dashboard = None
        self.dashboard_w = 700
        self.dashboard_tab = "care"
        self.dashboard_refs = {}
        self.dashboard_after = None
        self.dashboard_thumb = None
        # ---- v8.7.2 锚点 / 走路动画 / 悬停说明 ----
        self.home_x = self.home_y = None   # 锚点，apply 后按存档解析
        self.walk_phase = 0.0      # 累计移动距离（步频跟速度匹配）
        self.walk_dx = self.walk_dy = 0
        self._last_xy = (0.0, 0.0)
        self._tooltip = None
        self._tooltip_after = None
        self._tooltip_target = None
        self._scroll_windows = {}   # title -> {win, inner, canvas, bar, w}
        # v8.7.4 面板提示行：每一次点击的结果都写在这里（跨页签/换
        # 皮肤/重建面板保留），action 非空时点提示行可直达（如商店）
        # v8.7.6：提示自动消失（成功 4 秒/拦截 7 秒，悬停暂停，
        # 到时恢复默认一行）；计时挂在 root 上，面板关闭/重建/换
        # 皮肤都不影响，序号防旧计时误清新消息
        self.dashboard_notice = NOTICE_DEFAULT
        self._notice_seq = 0
        self._notice_after = None        # root.after 计时器 id
        self._notice_deadline = 0.0      # monotonic 到期时刻
        self._notice_remaining_ms = 0    # 悬停暂停时剩多少
        self._notice_hover = False
        self._subwindow_notice_labels = []  # 商店/任务顶部提示标签
        # ---- v8.7.7 开机自启动：状态以注册表/启动文件夹实测为准，
        # 不存存档；路径旧了（移动过文件夹）启动时自动修正并在
        # 打招呼时提一句，旧手动自启文件只在点开关时清理说明
        self.autostart_backend = make_autostart_backend()
        self.autostart_state = "unsupported"
        self.autostart_on = False
        self._autostart_fixed = False
        self._refresh_autostart()
        if self.autostart_state == "stale":
            try:
                self.autostart_backend.write(autostart_command())
                self._autostart_fixed = True
                self._refresh_autostart()
            except Exception:
                pass    # 修不了就留 stale，点开关时还会再试并提示
        root.report_callback_exception = self._tk_callback_error
        self.ensure_day()

        root.overrideredirect(True)
        root.attributes("-topmost", self.topmost)
        root.attributes("-transparentcolor", KEY)
        root.configure(bg=KEY)
        self.bubble = tk.Canvas(root, bg=KEY, highlightthickness=0, bd=0,
                                width=10, height=10)
        self.canvas = tk.Canvas(root, bg=KEY, highlightthickness=0, bd=0)
        self.canvas.pack(side="bottom")
        self.apply()
        sw, sh = root.winfo_screenwidth(), root.winfo_screenheight()
        self.floor = sh - self.h - 70
        # v8.7.2 锚点：上次用户放她的位置（存档），没有就默认右下角；
        # 分辨率变化导致锚点在屏幕外时夹回虚拟桌面范围内
        self.home_x, self.home_y = resolve_anchor(
            self.save, self.w, self.h, sw, sh, self.floor,
            bounds=self._screen_bounds())
        self.x, self.y = self.home_x, self.home_y
        self._last_xy = (self.x, self.y)
        self._place_window()

        # v8.6：root/气泡/canvas 全绑——以前只有 canvas，点在气泡区/边缘是死区，
        # 关穿透后很难选中拖动
        for w in (root, self.bubble, self.canvas):
            w.bind("<ButtonPress-1>", self.press)
            w.bind("<B1-Motion>", self.on_drag)
            w.bind("<ButtonRelease-1>", self.release)
            w.bind("<Double-Button-1>", self.do_jump)
            w.bind("<MouseWheel>", lambda e: self.resize(self.height + (20 if e.delta > 0 else -20)))
            w.bind("<Button-3>", self.show_menu)
        # 全局滚轮路由：面板/商店/状态等窗口悬停在按钮上也能滚
        # （bind_all 的 all 标签对所有控件生效，靠 toplevel 分发；
        # 各窗口不再各自 bind_all 互相覆盖）
        root.bind_all("<MouseWheel>", self._global_wheel)
        root.bind_all("<Button-4>", self._global_wheel)
        root.bind_all("<Button-5>", self._global_wheel)

        if self.click_through:      # 存档里开着穿透：启动就生效
            root.update_idletasks()
            if not self._apply_click_through(True):
                self.click_through = False
        greet = {"morning": "早上好呀！", "noon": "中午好呀！",
                 "evening": "晚上好呀！", "night": "这么晚还没睡呀"}[self.daypart()]
        self._greeting = (f"{greet}我是小叽，Lv.{self.level()}"
                          f"「{stage_of(self.level())[1]}」"
                          + ("（鼠标穿透中，用托盘关闭）"
                             if self.click_through else "")
                          + ("（开机自启动路径已更新到当前文件夹）"
                             if self._autostart_fixed else ""))
        if self.entrance_animation:
            # v8.7 入场：先藏到屏幕右边缘外，tick 里走进来→小跳→挥手，
            # 走到位置才冒打招呼气泡；托盘/面板照常可用，不阻塞。
            # 置顶/穿透设置不影响（只动位置和姿势，不动窗口属性）。
            now = time.time()
            # 从离锚点近的那侧边缘走进来（锚点在左下角就从左边进；
            # 副屏锚点从虚拟桌面边缘进，方向朝锚点）
            bx0, _by0, bx1, _by1 = self._screen_bounds()
            from_left = (self.home_x + self.w / 2
                         < (bx0 + bx1) / 2)
            from_x = bx0 - self.w - 20 if from_left else bx1 + 10
            self.entrance = {"start": now, "from_x": from_x,
                             "to_x": self.home_x, "y": self.home_y,
                             "greeted": False,
                             "facing": 1 if from_left else -1}
            self.x = from_x
            self.y = self.home_y
            self._last_xy = (self.x, self.y)
            self.facing = self.entrance["facing"]
            self.state = "walk1"
            self.state_until = 0
            self.wander = None
            self.next_action = now + ENTRANCE_DURATION + 6
            self.next_phrase = now + ENTRANCE_DURATION + 45
            self.next_low_check = now + ENTRANCE_DURATION + 16
            self._place_window()
            # 看门狗：万一 tick 卡住，入场也必须结束、她必须落在屏幕内
            root.after(int((ENTRANCE_DURATION + 1.5) * 1000),
                       self._finish_entrance)
        else:
            self.say(self._greeting)
            self.set_state("wave", 1.8)
        root.protocol("WM_DELETE_WINDOW", self.quit)
        # ---- v8 系统托盘 ----
        self.visible = True
        self.tray_queue = queue.Queue()
        self.tray_state = {"tooltip": "小叽", "checks": {}}
        self.tray = TrayIcon(os.path.join(HERE, "chi.ico"),
                             self.tray_queue, self.tray_state,
                             log_path=os.path.join(HERE, "tray_debug.log"))
        self.tray.start()
        self._sync_tray()
        self.tick()

    # ---------------- 基础 ----------------
    def daypart(self):
        h = time.localtime().tm_hour
        return "morning" if 5 <= h < 11 else "noon" if 11 <= h < 14 else \
               "evening" if 14 <= h < 23 else "night"

    def persist(self):
        self.save.update(height=self.height, follow=self.follow,
                         particles=self.particles_on, sit_window=self.sit_window,
                         topmost=self.topmost, click_through=self.click_through,
                         entrance_animation=self.entrance_animation,
                         low_stat_reminders=self.low_stat_reminders,
                         skin=getattr(self, "skin", DEFAULT_SKIN),
                         home_x=(None if getattr(self, "home_x", None) is None
                                 else int(round(self.home_x))),
                         home_y=(None if getattr(self, "home_y", None) is None
                                 else int(round(self.home_y))),
                         mood=int(self.mood), accessory=self.accessory,
                         hunger=int(self.hunger), energy=int(self.energy),
                         cleanliness=int(self.cleanliness))
        try:
            # 原子写：先写临时文件再替换，退场/被强杀时也不会写坏存档
            tmp = SAVE_PATH + ".tmp"
            with open(tmp, "w", encoding="utf-8") as f:
                json.dump(self.save, f, ensure_ascii=False, indent=1)
            os.replace(tmp, SAVE_PATH)
        except Exception:
            pass

    def scaled(self, base):
        bh = base.height()
        target = getattr(self, "eff_height", self.height)
        best, err = (1, max(1, round(bh / target))), 1e9
        for den in range(1, 21):
            num = max(1, round(target * den / bh))
            e = abs(num / den - target / bh)
            if e < err:
                best, err = (num, den), e
        num, den = best
        img = base
        if num > 1:
            img = img.zoom(num)
        if den > 1:
            img = img.subsample(den)
        return img

    def _scaled_xy(self, base, fx, fy):
        """非等比缩放（落地压扁用）：x/y 各自有理数 zoom/subsample。"""
        def ratio(target):
            best, err = (1, 1), 1e9
            for den in range(1, 21):
                num = max(1, round(target * den))
                e = abs(num / den - target)
                if e < err:
                    best, err = (num, den), e
            return best
        (nx, dx), (ny, dy) = ratio(fx), ratio(fy)
        img = base
        if nx > 1 or ny > 1:
            img = img.zoom(nx, ny)
        if dx > 1 or dy > 1:
            img = img.subsample(dx, dy)
        return img

    def apply(self):
        lv = level_from_xp(self.save.get("xp", 0))[0]
        self.eff_height = int(self.height * stage_of(lv)[2])   # 成长阶段影响体型
        self.imgs = {k: self.scaled(v) for k, v in self.bases.items()}
        # v8.7.9 落地压扁图：sit 姿势横向拉宽 6%、纵向压到 90%，
        # 地面线仍由 pose_draw_xy 对齐，压扁是向脚底压下去
        self.land_imgs = {}
        for facing in (1, -1):
            base = self.imgs[("sit", facing)]
            self.land_imgs[facing] = self._scaled_xy(base, 1.06, 0.90)
        i = self.imgs[("idle", 1)]
        self.w, self.h = i.width(), i.height()
        self.canvas.configure(width=self.w + 30, height=self.h + 14)
        self.floor = self.root.winfo_screenheight() - self.h - 70

    def resize(self, h):
        if self.exiting:
            return
        self.height = max(90, min(380, h))
        self.apply()
        if getattr(self, "home_x", None) is not None:
            self.home_x, self.home_y = clamp_anchor(
                self.home_x, self.home_y, self.w, self.h,
                self._screen_bounds())
        if self.entrance:   # 入场中缩放：目标位置跟着新体型夹回屏幕内
            self.entrance["to_x"] = self.home_x
            self.entrance["y"] = self.home_y
        self.persist()

    def set_state(self, s, sec=0):
        self.state = s
        self.state_until = time.time() + sec if sec else 0

    def say(self, text, sec=3.5):
        self.bubble_queue.append((text, sec))

    def say_priority(self, text, sec=3.5):
        """用户点击的直接反馈：插到气泡队列最前，当前气泡尽快让位，
        不排在闲聊/成就等旧台词后面（那也是“点了没反应”的帮凶）。"""
        self.bubble_queue.insert(0, (text, sec))
        if getattr(self, "bubble_shown", False):
            self.bubble_until = min(self.bubble_until or 0, time.time())

    def _notify(self, text, kind="ok", action=None, bubble_text=None,
                sec=4.0):
        """一次点击的统一反馈（v8.7.4）：面板提示行必写（面板开着
        时就在眼前），桌宠气泡优先显示。kind: ok/warn/info。
        v8.7.6：提示自动消失——成功约 4 秒、拦截/去商店约 7 秒
        后恢复默认一行文案；新消息重置计时（序号递增，旧计时到
        期也不会误清新消息）；鼠标悬停在提示行上时暂停。"""
        self._notice_seq = getattr(self, "_notice_seq", 0) + 1
        self.dashboard_notice = (text, kind, action)
        self._paint_dashboard_notice()
        self._paint_subwindow_notices()
        self._schedule_notice_expiry(
            self._notice_seq, notice_ttl_ms(kind, action))
        self.say_priority(bubble_text or text, sec)
        return kind == "ok"

    # ---- v8.7.6 提示行自动消失 ----
    def _cancel_notice_timer(self):
        after = getattr(self, "_notice_after", None)
        self._notice_after = None
        if after is not None:
            try:
                self.root.after_cancel(after)
            except Exception:
                pass

    def _schedule_notice_expiry(self, seq, ms):
        """给第 seq 条提示排消失计时。计时挂 root（不挂面板），
        面板关闭/重建/换皮肤/切页签都不影响；悬停中则先记剩余
        时间，等鼠标移开再排。"""
        self._cancel_notice_timer()
        self._notice_remaining_ms = max(0, int(ms))
        self._notice_deadline = time.monotonic() + ms / 1000.0
        if getattr(self, "_notice_hover", False):
            return          # 悬停暂停：移开时按剩余时间续排
        try:
            self._notice_after = self.root.after(
                max(1, int(ms)), lambda s=seq: self._expire_notice(s))
        except Exception:
            self._notice_after = None

    def _expire_notice(self, seq):
        """计时到期：序号对不上说明已有新消息，不误清；悬停中
        不消失（移开后按剩余时间续排）。"""
        if seq != getattr(self, "_notice_seq", 0):
            return
        self._notice_after = None
        if getattr(self, "_notice_hover", False):
            self._notice_remaining_ms = max(
                600, int((self._notice_deadline
                          - time.monotonic()) * 1000))
            return
        self._reset_notice()

    def _reset_notice(self):
        """提示恢复默认一行文案（不收起高度，面板不跳动）；
        商店/任务子窗口顶部提示同步撤掉。"""
        self._notice_seq = getattr(self, "_notice_seq", 0) + 1
        self._cancel_notice_timer()
        self._notice_remaining_ms = 0
        self.dashboard_notice = NOTICE_DEFAULT
        self._paint_dashboard_notice()
        self._paint_subwindow_notices()

    def _notice_hover_enter(self, _event=None):
        """鼠标悬停提示行：暂停消失（他可能正要去点“去商店”）。"""
        self._notice_hover = True
        if getattr(self, "_notice_after", None) is not None:
            self._notice_remaining_ms = max(
                600, int((self._notice_deadline
                          - time.monotonic()) * 1000))
            self._cancel_notice_timer()

    def _notice_hover_leave(self, _event=None):
        """鼠标移开提示行：按暂停时剩余时间继续计时。"""
        self._notice_hover = False
        text, kind, _action = getattr(
            self, "dashboard_notice", NOTICE_DEFAULT)
        if kind == "info" and text == NOTICE_DEFAULT[0]:
            return                      # 已是默认文案，不用计时
        remaining = getattr(self, "_notice_remaining_ms", 0)
        if remaining > 0:
            self._schedule_notice_expiry(
                getattr(self, "_notice_seq", 0), remaining)

    def _report_click_error(self, where, exc):
        """v8.7.5 点击异常兜底：出错绝不静默——提示行写出来、
        气泡冒一句、error.log 记一行，方便截图/发日志定位。"""
        text = (f"⚠️ 刚才点击出错了（{type(exc).__name__}: {exc}），"
                "已拦住、程序没崩；把这句截图发给我就能修")
        try:
            with open(os.path.join(HERE, "error.log"), "a",
                      encoding="utf-8") as f:
                f.write(f"{datetime.datetime.now():%Y-%m-%d %H:%M:%S} "
                        f"[{where}] {type(exc).__name__}: {exc}\n")
        except Exception:
            pass
        try:
            self._notify(text, kind="warn", sec=6)
        except Exception:
            pass
        return False

    def _tk_callback_error(self, exc, val, tb):
        """tk 回调异常总闸（菜单/商店按钮/右键菜单等）：默认只打
        stderr，用户看不见=点了没反应。改走提示行+error.log。"""
        self._report_click_error("tk-callback", val)

    def _paint_dashboard_notice(self):
        refs = getattr(self, "dashboard_refs", {}) or {}
        btn = refs.get("notice")
        if btn is None:
            return
        text, kind, action = getattr(
            self, "dashboard_notice", ("", "info", None))
        try:
            if kind == "warn":
                bg, fg = THEME["accent_dark"], THEME["accent_fg"]
            elif kind == "ok":
                bg, fg = THEME["chip_bg"], THEME["chip_fg"]
            else:
                bg, fg = THEME["btn"], THEME["btn_fg"]
            btn.configure(text=text, bg=bg, fg=fg,
                          activebackground=bg, activeforeground=fg,
                          highlightbackground=THEME["btn_border"],
                          highlightcolor=THEME["btn_border"],
                          cursor="hand2" if action else "arrow")
        except Exception:
            pass

    def _paint_subwindow_notices(self):
        """商店/任务子窗口顶部提示与面板提示行同步（v8.7.6）：
        新消息更新文案，提示到期/重置后撤掉标签，不常驻占地方。
        已销毁窗口的标签顺手清出登记表。"""
        labels = getattr(self, "_subwindow_notice_labels", None)
        if not labels:
            return
        text, kind, _action = getattr(
            self, "dashboard_notice", NOTICE_DEFAULT)
        alive = []
        for lab in labels:
            try:
                if not lab.winfo_exists():
                    continue
                if kind == "info":
                    lab.destroy()       # 恢复默认：子窗口提示撤掉
                    continue
                lab.configure(
                    text=text,
                    bg=THEME["accent_dark"] if kind == "warn"
                    else THEME["chip_bg"],
                    fg=THEME["accent_fg"] if kind == "warn"
                    else THEME["chip_fg"])
                alive.append(lab)
            except Exception:
                pass
        self._subwindow_notice_labels = alive

    def _notice_click(self):
        _text, _kind, action = getattr(
            self, "dashboard_notice", ("", "info", None))
        if action == "shop":
            # 先恢复默认再开商店：商店顶部不再挂着“去商店”提示
            self._notice_hover = False
            self._reset_notice()
            self.open_shop()

    def _place_window(self):
        """把根窗口放到让人物画布落在 (x+lean_x, y+lean_y+bob+jy) 的位置。
        气泡在窗口里时按气泡尺寸反向补偿（见 window_origin），气泡
        出现/消失/换大小的当帧就调用，人物一像素都不被顶动。"""
        ox, oy = window_origin(
            self.x + self.lean_x,
            self.y + self.lean_y + self._bob + self._jy,
            self.w + 30,
            self.bubble_size if self.bubble_shown else None)
        self.root.geometry(f"+{int(round(ox))}+{int(round(oy))}")

    def _show_bubble(self, now):
        if self.bubble_until and now > self.bubble_until:
            self.bubble.pack_forget()
            self.bubble_until = 0
            self.bubble_shown = False
            self._place_window()
        if not self.bubble_until and self.bubble_queue:
            text, sec = self.bubble_queue.pop(0)
            self._draw_bubble(text)
            self.bubble.pack(side="top", pady=(0, 1))
            self.bubble_shown = True
            self._place_window()
            self.bubble_until = now + sec

    def _draw_bubble(self, text):
        """圆角气泡 + 小尾巴，指向她头顶。"""
        fnt = tkfont.Font(family=THEME["font"], size=10)
        maxw = 220
        lines, cur = [], ""
        for ch in text:
            if fnt.measure(cur + ch) > maxw - 24 and cur:
                lines.append(cur); cur = ch
            else:
                cur += ch
        if cur:
            lines.append(cur)
        tw = max(fnt.measure(t) for t in lines) if lines else 10
        w, lh = tw + 26, fnt.metrics("linespace") + 2
        h = lh * len(lines) + 18
        c = self.bubble
        self.bubble_size = (w, h + 9)
        c.configure(width=w, height=h + 9)
        c.delete("all")
        self._bubble_text = text
        rounded_rect(c, 2, 2, w - 2, h, 11, fill=THEME["bubble_bg"],
                     outline=THEME["bubble_border"], width=1.5)
        c.create_polygon(w // 2 - 7, h - 2, w // 2 + 7, h - 2, w // 2, h + 8,
                         fill=THEME["bubble_bg"], outline="")
        c.create_line(w // 2 - 7, h - 1, w // 2, h + 8, w // 2 + 7, h - 1,
                      fill=THEME["bubble_border"], width=1.5)
        for i, t in enumerate(lines):
            c.create_text(w / 2, 10 + lh * i + lh / 2 - 1, text=t,
                          fill=THEME["bubble_fg"], font=fnt)

    def hearts(self, n=6):
        for _ in range(n):
            self.particles.append([self.w / 2 + random.randint(-30, 30), self.h * 0.35,
                                   random.uniform(-1.6, -0.9), random.uniform(1.2, 2.0),
                                   random.choice("♥♡✦"),
                                   random.choice(["#ff7aa2", "#ffb3c6", "#ffd166"])])
        self.particles = self.particles[-28:]

    def beep(self, freq=880, ms=180):
        if winsound:
            try:
                winsound.Beep(freq, ms)
            except Exception:
                pass

    def add_affection(self, n, reason=""):
        before = level_of(self.save["affection"])
        self.save["affection"] += n
        after = level_of(self.save["affection"])
        if after != before:
            self.say(f"好感度升级啦：{after}！")
            self.set_state("cheer", 2.4)
            self.hearts(12)
            self.beep(1046, 200)
        self.bump_mood(2)
        self.persist()
        self.check_achievements()

    def bump_mood(self, n):
        self.mood = max(0.0, min(100.0, self.mood + n))

    def add_stars(self, n, quiet=False):
        self.save["stars"] = self.save.get("stars", 0) + n
        self.save["stars_earned"] = self.save.get("stars_earned", 0) + n
        if not quiet:
            self.say(f"⭐ +{n}（共有 {self.save['stars']} 颗）", 2.5)
        self.persist()
        self.check_achievements()

    def check_achievements(self):
        if self._checking_ach:
            return
        self._checking_ach = True
        try:
            got = self.save.setdefault("achievements", [])
            for aid, name, _desc, cond in ACHIEVEMENTS:
                if aid not in got and cond(self.save):
                    got.append(aid)
                    self.say(f"🏆 成就解锁：{name}！⭐+2 🪙+30", 4.5)
                    self.hearts(10)
                    self.beep(1318, 220)
                    self.save["stars"] = self.save.get("stars", 0) + 2
                    self.save["stars_earned"] = self.save.get("stars_earned", 0) + 2
                    self.save["coins"] = self.save.get("coins", 0) + 30
                    self.save["coins_earned"] = self.save.get("coins_earned", 0) + 30
                    self.save["xp"] = self.save.get("xp", 0) + 30
            self.persist()
        finally:
            self._checking_ach = False

    def notes(self, n=5):
        for _ in range(n):
            self.particles.append([self.w / 2 + random.randint(-36, 36), self.h * 0.3,
                                   random.uniform(-1.8, -1.0), random.uniform(1.2, 2.0),
                                   random.choice("♪♫♬"),
                                   random.choice(["#7c5cff", "#ff7aa2", "#4dabf7"])])
        self.particles = self.particles[-32:]

    # ---------------- 交互 ----------------
    def press(self, e):
        if self.exiting:
            return
        if self.entrance:
            self._cancel_entrance()   # 入场中抓住她：停在原地，不跟动画打架
        self.drag = (e.x_root - self.x, e.y_root - self.y)
        self.press_xy = (e.x_root, e.y_root)
        self.moved = False
        self.falling = False    # 下落中抓住她：立刻打断，不跟手打架
        self.fall_dx = 0
        self.land_t = None

    def on_drag(self, e):
        if self.drag:
            if not self.moved and abs(e.x_root - self.press_xy[0]) + \
                    abs(e.y_root - self.press_xy[1]) < 4:
                return  # 4px 阈值内算点击不算拖动，手抖不误判
            self.x, self.y = e.x_root - self.drag[0], e.y_root - self.drag[1]
            self.moved = True
            if self.state != "surprise":
                self.set_state("surprise")

    def release(self, e):
        now = time.time()
        if self.hide and self.drag:
            self.drag = None
            self.found_hide()
            return
        if self.drag and not self.moved:
            if self.sleeping:
                self.sleeping = False
                self.set_state("stretch", 1.8)
                self.say("唔……你来啦，我醒啦", 3)
                self.drag = None
                return
            self.pat_combo = self.pat_combo + 1 if now - self.last_pat < 3 else 1
            self.last_pat = now
            self.save["combo_best"] = max(self.save.get("combo_best", 0), self.pat_combo)
            self.save["pats"] = int(self.save.get("pats") or 0) + 1
            self.bump_mood(2)
            self.track("pats")
            self.shift_trait("intimacy", 0.3)
            if self.save["pats"] % 10 == 0:
                self.gain_xp(3)
            if self.hunger < 20:
                self.say("肚子有点饿……想吃团子", 3)
            elif self.cleanliness < 25:
                self.say("身上有点灰灰的，想洗澡", 3)
            elif self.energy < 20:
                self.say("有点困啦，想睡觉", 3)
            self.clicks = [t for t in self.clicks if now - t < 1.5] + [now]
            if self.pat_combo in (10, 25, 50):
                self.set_state("cheer", 2.2)
                self.hearts(12)
                self.say(f"连摸 x{self.pat_combo}！好舒服~", 4)
                self.add_affection(2 + self.pat_combo // 10)
                if self.pat_combo >= 25:
                    self.add_stars(1, quiet=True)
                self.clicks = []
            elif len(self.clicks) >= 5:
                self.set_state("pout", 2.2)
                self.say("别戳啦！")
                self.clicks = []
            else:
                pose = random.choice(["heart", "shy", "cheer"])
                self.set_state(pose, 1.8)
                self.hearts()
                pool = PHRASES[self.daypart()] + PHRASES["any"]
                pool += PHRASES["happy"] if self.mood >= 70 else \
                    PHRASES["low"] if self.mood < 40 else []
                self.say(random.choice(pool))
                self.add_affection(1)
            self.check_achievements()
        elif self.moved and self.y < self.floor - 10 and not self.sit_window:
            self.falling = True
            self.vy = FALL_INITIAL_VY  # 初速更小，先悬停/飘一下（v8.7.10）
            self.fall_start = now
            self.fall_dist = self.floor - self.y
            self.land_t = None
            self.set_state("fall1" if self.fall_dist > 60 else "surprise")
            # 高处落下偶尔喊一声（概率+冷却，不每次都喊）
            if self.fall_dist > 260 and now - self._last_fall_line > 20 \
                    and random.random() < 0.55:
                self._last_fall_line = now
                self.say(random.choice(FALL_LINES), 1.6)
            # 落点（正下方地面）就是新锚点，散步回来回这里
            self._set_anchor(self.x, self.floor)
        elif self.moved:
            # v8.7.2：用户把她放下的位置成为锚点（持久化）
            self._set_anchor(self.x, self.y)
        self.drag = None

    def do_jump(self, e):
        self.jump_t = time.time()
        self.set_state("jump", 0.6)
        self.hearts(4)

    def toggle_follow(self):
        self.follow = not self.follow
        self.wander = None
        if not self.follow:
            self._set_anchor(self.x, self.y, persist=False)
        self.say("我跟着你走！" if self.follow else "那我待在这里啦")
        self.persist()

    def toggle_particles(self):
        self.particles_on = not self.particles_on
        self.ambient = []
        self.say("季节粒子开啦" if self.particles_on else "粒子关掉啦")
        self.persist()

    def toggle_sit(self):
        self.sit_window = not self.sit_window
        self.falling = False
        self.vy = 0
        self.seat_xy = (self.x, self.y)   # 从当前位置出发，不瞬移
        if not self.sit_window:
            # 从窗口上下来时坐的位置成为锚点
            self._set_anchor(self.x, self.y, persist=False)
        self.say("我坐到窗口上去啦" if self.sit_window else "下来啦")
        self.persist()

    # ---- v8.4 置顶 / 鼠标穿透 ----
    def _log_win(self, msg):
        try:
            with open(os.path.join(HERE, "tray_debug.log"), "a",
                      encoding="utf-8") as f:
                f.write(f"[{time.strftime('%Y-%m-%d %H:%M:%S')}] {msg}\n")
        except Exception:
            pass

    def _pet_hwnds(self, user32):
        """返回 (顶层框架 HWND, 子窗口 HWND)。
        v8.6 根因：v8.4/v8.5 把 WS_EX_LAYERED 也加到了子 canvas HWND 上，
        子窗口变成独立分层表面后，顶层窗口的 -transparentcolor 颜色键
        不再作用于它，品红底色就整块露出来了。所以穿透样式只能动
        顶层框架（GetParent 链顶端），子窗口只做清理。"""
        try:
            wid = int(self.root.winfo_id())
        except Exception:
            wid = 0
        if not wid:
            return 0, 0
        top, cur = wid, wid
        try:
            desktop = int(user32.GetDesktopWindow() or 0)
        except Exception:
            desktop = 0
        for _ in range(8):  # 沿父链爬到顶层（桌面之下）
            try:
                parent = user32.GetParent(cur)
                parent = int(parent) if parent else 0
            except Exception:
                parent = 0
            if not parent or parent == desktop:
                break
            top, cur = parent, parent
        return top, (wid if wid != top else 0)

    def _reapply_transparency(self, user32, top):
        """改完 exstyle 后重申透明色。SetWindowPos(FRAMECHANGED) 可能把
        tkinter 设的 layered 颜色键冲掉，必须补 SetLayeredWindowAttributes。"""
        try:
            self.root.attributes("-transparentcolor", KEY)
        except Exception:
            pass
        try:
            user32.SetLayeredWindowAttributes.argtypes = [
                ctypes.c_void_p, wintypes.DWORD, wintypes.BYTE, wintypes.DWORD]
            user32.SetLayeredWindowAttributes.restype = wintypes.BOOL
            ok = user32.SetLayeredWindowAttributes(
                top, KEY_COLORREF, 0, LWA_COLORKEY)
            err = ctypes.get_last_error() if hasattr(ctypes, "get_last_error") else 0
            self._log_win(f"重申透明色 SetLayeredWindowAttributes hwnd={top:#x} "
                          f"colorkey={KEY_COLORREF:#x} ok={bool(ok)} err={err}")
            return bool(ok)
        except Exception as e:
            self._log_win(f"重申透明色异常：{e!r}")
            return False

    def _apply_click_through(self, enabled):
        """只给顶层框架加/摘 WS_EX_TRANSPARENT；子窗口只清理旧版残留。
        成功返回 True。"""
        try:
            user32 = ctypes.WinDLL("user32", use_last_error=True)
            VP = ctypes.c_void_p
            user32.GetParent.argtypes = [VP]; user32.GetParent.restype = VP
            user32.GetDesktopWindow.argtypes = []
            user32.GetDesktopWindow.restype = VP
            get_long = getattr(user32, "GetWindowLongPtrW", None) or \
                user32.GetWindowLongW
            set_long = getattr(user32, "SetWindowLongPtrW", None) or \
                user32.SetWindowLongW
            get_long.argtypes = [VP, ctypes.c_int]
            get_long.restype = ctypes.c_ssize_t
            set_long.argtypes = [VP, ctypes.c_int, ctypes.c_ssize_t]
            set_long.restype = ctypes.c_ssize_t
            user32.SetWindowPos.argtypes = [VP, VP, ctypes.c_int, ctypes.c_int,
                                            ctypes.c_int, ctypes.c_int,
                                            ctypes.c_uint]
            user32.SetWindowPos.restype = wintypes.BOOL
            top, child = self._pet_hwnds(user32)
            if not top:
                self._log_win("鼠标穿透：拿不到窗口句柄")
                return False
            set_err = getattr(ctypes, "set_last_error", lambda _x: None)
            get_err = getattr(ctypes, "get_last_error", lambda: 0)

            def set_ex(hwnd, new_ex, tag):
                set_err(0)
                ex = get_long(hwnd, GWL_EXSTYLE)
                if ex == 0 and get_err():
                    self._log_win(f"鼠标穿透{tag} GetWindowLong 失败 "
                                  f"hwnd={hwnd:#x} err={get_err()}")
                    return None
                set_err(0)
                prev = set_long(hwnd, GWL_EXSTYLE, new_ex(ex & 0xFFFFFFFF))
                if prev == 0 and get_err():
                    self._log_win(f"鼠标穿透{tag} SetWindowLong 失败 "
                                  f"hwnd={hwnd:#x} err={get_err()}")
                    return None
                user32.SetWindowPos(hwnd, None, 0, 0, 0, 0,
                                    0x0002 | 0x0001 | 0x0004 | 0x0010 | 0x0020)
                self._log_win(f"鼠标穿透{tag} hwnd={hwnd:#x} exstyle "
                              f"{ex & 0xFFFFFFFF:#x} -> "
                              f"{new_ex(ex & 0xFFFFFFFF):#x}")
                return ex

            # 子窗口清理：摘掉旧版误加的 TRANSPARENT|LAYERED（品红根源）
            if child:
                set_ex(child, lambda ex: ex & ~CLICK_THROUGH_BITS, "子窗口清理")
            # 顶层：开=加 TRANSPARENT|LAYERED；关=只摘 TRANSPARENT 保 LAYERED
            if set_ex(top, lambda ex: click_through_exstyle(ex, enabled),
                      "顶层") is None:
                return False
            # 无论开关都重申颜色键，防品红
            self._reapply_transparency(user32, top)
            if not enabled:
                try:
                    self.root.lift()
                    self.root.focus_force()
                except Exception:
                    pass
            return True
        except Exception as e:
            self._log_win(f"鼠标穿透异常：{e!r}")
            return False

    def toggle_click_through(self):
        want = not self.click_through
        if self._apply_click_through(want):
            self.click_through = want
            self.say("鼠标穿透开啦，点我会穿过去哦（用托盘或面板关闭）" if want
                     else "鼠标穿透关啦，又能摸我了", 4)
        else:
            self.say("鼠标穿透设置失败，看 tray_debug.log", 4)
        self.persist()
        self._sync_tray()

    def toggle_topmost(self):
        self.topmost = not self.topmost
        self._apply_topmost()
        self.say("置顶啦，我一直陪着你" if self.topmost
                 else "不置顶啦，我躲到窗口后面去", 3.5)
        self.persist()
        self._sync_tray()

    def _apply_topmost(self):
        wins = [self.root]
        if self.dashboard is not None:
            wins.append(self.dashboard)
        wins.extend(self.windows.values())
        for win in wins:
            try:
                if win.winfo_exists():
                    win.attributes("-topmost", self.topmost)
                    if self.topmost:
                        win.lift()
            except Exception:
                pass

    def _screen_bounds(self):
        """虚拟桌面范围（多显示器时含副屏，左/上可为负）；拿不到就用主屏。"""
        try:
            vx, vy = self.root.winfo_vrootx(), self.root.winfo_vrooty()
            vw, vh = self.root.winfo_vrootwidth(), self.root.winfo_vrootheight()
            if vw > 0 and vh > 0:
                return (vx, vy, vx + vw, vy + vh)
        except Exception:
            pass
        sw = self.root.winfo_screenwidth()
        sh = self.root.winfo_screenheight()
        return (0, 0, sw, sh)

    def _anchor(self):
        """当前锚点（夹回屏幕内）；没解析过就按存档/默认算。"""
        if getattr(self, "home_x", None) is None:
            sw = self.root.winfo_screenwidth()
            sh = self.root.winfo_screenheight()
            self.home_x, self.home_y = resolve_anchor(
                self.save, self.w, self.h, sw, sh, self.floor,
                bounds=self._screen_bounds())
        self.home_x, self.home_y = clamp_anchor(
            self.home_x, self.home_y, self.w, self.h, self._screen_bounds())
        return self.home_x, self.home_y

    def _set_anchor(self, x, y, persist=True):
        """把 (x,y) 设为锚点：夹回屏幕、同步散步终点、按需存档。"""
        self.home_x, self.home_y = clamp_anchor(
            x, y, self.w, self.h, self._screen_bounds())
        if getattr(self, "walk_tour", None):
            self.walk_tour["pts"][-1] = (self.home_x, self.home_y)
        wd = getattr(self, "wander", None)
        if isinstance(wd, dict) and wd.get("phase") == "return":
            wd["tx"], wd["ty"] = self.home_x, self.home_y
        if getattr(self, "fetch", None):
            self.fetch["home_x"], self.fetch["home_y"] = \
                self.home_x, self.home_y
        if persist:
            self.persist()
        return self.home_x, self.home_y

    def home(self):
        """回到锚点（用户上次放她的位置），不是写死的右下角。"""
        self.entrance = None
        self.sit_window = False
        self.walk_tour = None
        self.wander = None
        self.x, self.y = self._anchor()
        self._last_xy = (self.x, self.y)
        self.falling = False
        self.set_state("wave", 1.4)
        self.say("回到我的位置啦", 2.5)
        self.persist()

    def home_reset(self):
        """锚点重置回默认右下角，她也立刻过去。"""
        self.entrance = None
        self.sit_window = False
        self.walk_tour = None
        self.wander = None
        sw = self.root.winfo_screenwidth()
        dx, dy = default_anchor(sw, self.w, self.floor)
        self._set_anchor(dx, dy, persist=False)
        self.x, self.y = self.home_x, self.home_y
        self._last_xy = (self.x, self.y)
        self.falling = False
        self.set_state("wave", 1.4)
        self.say("回到右下角啦，以后散步也回这里", 3)
        self.persist()

    # ---- v8.7 入场 / 退场 / 状态低提醒 ----
    def toggle_entrance(self):
        self.entrance_animation = not self.entrance_animation
        if not self.entrance_animation and self.entrance:
            self._finish_entrance()   # 关掉时正在入场：直接落位，不卡半路
        self.say("入场/退场动画开啦" if self.entrance_animation
                 else "入场/退场动画关啦，我直接出现/消失")
        self.persist()
        self._sync_tray()

    def toggle_low_reminders(self):
        self.low_stat_reminders = not self.low_stat_reminders
        if self.low_stat_reminders:
            self.last_low_any = 0
            self.next_low_check = time.time() + 3
        self.say("状态低的时候我会提醒你啦" if self.low_stat_reminders
                 else "好啦，状态低我也不吭声了")
        self.persist()
        self._sync_tray()

    # ---- v8.7.7 开机自启动 ----
    def _refresh_autostart(self):
        """按系统实际状态刷新开关显示：注册表优先，注册表没有
        再看启动文件夹旧手动文件（legacy 也算开着）。"""
        backend = getattr(self, "autostart_backend", None)
        if backend is None:
            self.autostart_state = "unsupported"
            self.autostart_on = False
            return self.autostart_state
        try:
            state = autostart_state(backend.read(), autostart_command())
        except Exception:
            state = "error"
        if state == "off" and scan_legacy_startup():
            state = "legacy"
        self.autostart_state = state
        self.autostart_on = state in ("on", "stale", "legacy")
        return state

    def toggle_autostart(self):
        """点一次开机自启动开关：结果必走提示行，绝不静默。

        开启=写 HKCU Run 值并清理旧手动自启（防开机双开）；
        关闭=删注册表值并清理旧手动自启（真关干净）；
        路径旧了=先修正到当前文件夹（不误关，再点才关）。
        """
        backend = getattr(self, "autostart_backend", None)
        if backend is None:
            self._notify("🚀 开机自启动只支持 Windows，这台电脑"
                         "用不了", kind="warn",
                         bubble_text="开机自启动只支持 Windows")
            return
        state = self._refresh_autostart()
        plan = autostart_toggle_plan(state)
        try:
            if plan == "on":
                backend.write(autostart_command())
                notes = cleanup_legacy_startup()
                text = "🚀 开机自启动已开启，下次开机我自己出来啦"
                if notes:
                    text += "；" + "；".join(notes)
                self._notify(text, bubble_text="开机自启动开啦，"
                             "下次开机见")
            elif plan == "fix":
                backend.write(autostart_command())
                notes = cleanup_legacy_startup()
                text = ("🚀 开机自启动路径已更新到当前文件夹"
                        "（还是开着的，再点一次可关闭）")
                if notes:
                    text += "；" + "；".join(notes)
                self._notify(text, bubble_text="自启动路径更新好啦")
            elif plan == "off":
                backend.delete()
                notes = cleanup_legacy_startup()
                text = "🚀 开机自启动已关闭，下次开机我不会自己出来"
                if state == "legacy":
                    text += "（旧手动方式已清理，再点一次可用"
                    text += "新方式开启）"
                if notes:
                    text += "；" + "；".join(notes)
                self._notify(text, bubble_text="开机自启动关啦")
            else:
                self._notify("🚀 开机自启动状态读不出来，没敢乱动；"
                             "重启小叽再试，或截图告诉我",
                             kind="warn",
                             bubble_text="自启动状态读不出来")
        except Exception as exc:
            self._notify(f"🚀 开机自启动设置失败：{exc}；"
                         "没改成功，截图告诉我", kind="warn",
                         bubble_text="自启动设置失败啦")
        self._refresh_autostart()
        try:
            self._sync_tray()
        except Exception:
            pass

    def _finish_entrance(self):
        """入场结束（或看门狗兜底）：落到目标位置，补打招呼。幂等。"""
        ent, self.entrance = self.entrance, None
        if ent is None:
            return
        self.x, self.y = self._set_anchor(ent["to_x"], ent["y"],
                                          persist=False)
        self._last_xy = (self.x, self.y)
        sw = self.root.winfo_screenwidth()
        self.facing = -1 if self.x + self.w / 2 >= sw / 2 else 1
        self.set_state("wave", 1.6)
        if not ent["greeted"]:
            self.say(self._greeting)
        self.hearts(6)

    def _cancel_entrance(self):
        """入场中被用户抓住/操作：停在当前位置（夹回屏幕内），不 yank 回去。"""
        ent, self.entrance = self.entrance, None
        if ent is None:
            return
        self.x, self.y = self._set_anchor(self.x, self.y, persist=False)
        self._last_xy = (self.x, self.y)
        sw = self.root.winfo_screenwidth()
        self.facing = -1 if self.x + self.w / 2 >= sw / 2 else 1
        if not ent["greeted"]:
            self.say(self._greeting)

    def update_entrance(self, now):
        """推进一帧入场动画；进行中返回 True（tick 跳过其它移动逻辑）。"""
        ent = self.entrance
        if ent is None:
            return False
        elapsed = now - ent["start"]
        phase, pose, progress, hop = entrance_frame(elapsed)
        if phase == "done":
            self._finish_entrance()
            return False
        self.state = pose
        self.state_until = 0
        self.x = ent["from_x"] + (ent["to_x"] - ent["from_x"]) * progress
        self.y = ent["y"] - hop
        if phase == "walk":
            self.facing = ent.get("facing", -1)
        else:
            sw = self.root.winfo_screenwidth()
            self.facing = -1 if ent["to_x"] + self.w / 2 >= sw / 2 else 1
        if not ent["greeted"] and elapsed >= ENTRANCE_GREET_AT:
            ent["greeted"] = True
            self.say(self._greeting)
            self.hearts(6)
        return True

    def _start_exit(self):
        """开始退场动画：先存档、关面板、挥手告别，播完才真正退出。"""
        if self.entrance:
            self._finish_entrance()   # 入场中就退出：先落位再告别，不在屏外消失
        self.exiting = True
        self.exit_start = time.time()
        self.exit_scale = 1.0
        self._exit_hearts = False
        self.persist()                # 存档先保存，动画期间出事也不丢
        self.drag = None
        self.wander = None
        self.fetch = None
        self.hide = None
        self.game = None
        self.party_end = 0
        self.falling = False
        self._close_dashboard()
        for win in list(self.windows.values()):
            try:
                win.destroy()
            except Exception:
                pass
        self.windows = {}
        self._scroll_windows = {}
        # 预生成变小用的缩放图（wave/cheer × 当前朝向 × 7 档），
        # 退场每帧只换图不重缩放，60fps 不卡
        self.exit_imgs = {}
        old_eff = getattr(self, "eff_height", self.height)
        try:
            for pose in ("wave", "cheer"):
                for i, scale in enumerate(EXIT_SCALES):
                    self.eff_height = max(20, int(old_eff * scale))
                    self.exit_imgs[(pose, self.facing, i)] = \
                        self.scaled(self.bases[(pose, self.facing)])
        finally:
            self.eff_height = old_eff
        # 清掉排队气泡，告别话立刻说
        self.bubble_queue = []
        self.bubble_until = 0
        self.bubble_shown = False
        try:
            self.bubble.pack_forget()
            self._place_window()   # 气泡摘掉当帧就补偿，告别前不跳一下
        except Exception:
            pass
        self.say(random.choice(["拜拜啦，下次见！", "我回去睡觉啦，晚安~",
                                "下次再一起玩哦，拜拜！",
                                "我走啦，记得想我哦"]), EXIT_DURATION + 0.4)
        self.set_state("wave", EXIT_DURATION)
        self.hearts(8)
        # 看门狗：动画逻辑万一卡住，也保证干净退出、托盘图标移除
        try:
            self.root.after(int((EXIT_DURATION + 1.2) * 1000),
                            self._finish_quit)
        except Exception:
            pass

    def update_exit(self, now):
        """推进一帧退场动画；进行中返回 True，播完真正退出。"""
        if not self.exiting:
            return False
        phase, pose, scale = exit_frame(now - self.exit_start)
        if phase == "done":
            self._finish_quit()
            return False
        self.state = pose
        self.state_until = 0
        self.exit_scale = scale
        if phase == "shrink" and not self._exit_hearts:
            self._exit_hearts = True
            self.hearts(10)
        return True

    def _finish_quit(self):
        """真正退出：存档 → 移除托盘图标 → 销毁窗口。幂等，重复调用无害。"""
        if self._quit_done:
            return
        self._quit_done = True
        self.exiting = False
        self.persist()
        tray = getattr(self, "tray", None)
        if tray is not None:
            try:
                tray.stop()
            except Exception:
                pass
        try:
            self.root.destroy()
        except Exception:
            pass

    def _stat_values(self):
        return {"hunger": self.hunger, "energy": self.energy,
                "cleanliness": self.cleanliness, "mood": self.mood,
                "health": health_of(self.hunger, self.energy,
                                    self.cleanliness, self.mood)}

    def check_low_stats(self, now):
        """状态低提醒检查（tick 里每几秒调一次）。
        她自身五维状态太低时气泡提醒，带每状态冷却+全局间隔不刷屏；
        睡觉/游戏/学习/专注/隐藏/入场退场时不打扰，之后再查。"""
        if now < self.next_low_check:
            return
        if not self.low_stat_reminders:
            self.next_low_check = now + 30
            return
        busy = (self.exiting or self.entrance or self.sleeping or self.game
                or self.hide or self.fetch or self.party_end or self.drag
                or self.study_end
                or (self.pomodoro_end and self.pomodoro_kind == "focus")
                or not getattr(self, "visible", True))
        if busy:
            self.next_low_check = now + 20
            return
        if self.bubble_until > now or self.bubble_queue:
            self.next_low_check = now + 15   # 正在说话，等她说完再提醒
            return
        values = self._stat_values()
        for key in low_stat_recovered(values, self.last_low_reminded):
            del self.last_low_reminded[key]  # 恢复了：清冷却，下次低了立刻说
        key = pick_low_stat(values, self.last_low_reminded,
                            self.last_low_any, now)
        self.next_low_check = now + 30
        if key is None:
            return
        _name, _thr, _rec, pose, lines = LOW_STAT_DEFS[key]
        idx = self.low_line_idx.get(key, 0)
        self.low_line_idx[key] = idx + 1
        self.say(lines[idx % len(lines)], 4.5)
        if self.state in ("idle", "swayl", "swayr", "blink", "sit"):
            self.set_state(pose, 2.6)
        self.last_low_reminded[key] = now
        self.last_low_any = now
        self.next_phrase = max(self.next_phrase, now + 75)  # 别和闲聊台词叠

    def feed(self, food):
        name, price, hunger_gain, mood_gain, _health, aff, pose, line, _stage = FOOD_ITEMS[food]
        if getattr(self, "entrance", None):
            return self._notify("她正在走进来，等她站稳再喂哦",
                                kind="warn")
        if getattr(self, "hide", None):
            return self._notify("她正躲着呢，找到她再喂吧", kind="warn")
        if getattr(self, "game", None):
            return self._notify("接爱心游戏进行中，打完这一局再喂吧",
                                kind="warn")
        block = feed_block(food, self.hunger,
                           self.save.get("inventory", {}),
                           self.save.get("coins", 0),
                           stage_of(self.level())[0])
        if block is not None:
            text, action = block
            return self._notify(text, kind="warn", action=action)
        inv_left = None
        if price > 0:
            inv = self.save.setdefault("inventory", {})
            inv[food] -= 1
            inv_left = inv[food]
        self.sleeping = False
        self.save["feeds"] = int(self.save.get("feeds") or 0) + 1
        tried = self.save.setdefault("foods_tried", [])
        if food not in tried:
            tried.append(food)
        hunger_before, mood_before = self.hunger, self.mood
        self.hunger = min(100, self.hunger + hunger_gain)
        self.cleanliness = max(0, self.cleanliness - 2)
        self.set_state(pose, 3.0)
        self.hearts(8)
        self.bump_mood(mood_gain)
        cooking_bonus = 2 if self.skill_lv("cooking") >= 6 else \
            1 if self.skill_lv("cooking") >= 3 else 0
        self.track("feeds")
        self.shift_trait("foodie", 1.2)
        self.shift_trait("intimacy", 0.5)
        self.gain_skill("cooking", 10)
        self.gain_xp(6)
        self.add_affection(aff + cooking_bonus)   # 附带心情+2
        if self.save["feeds"] % 10 == 0:
            self.add_stars(2)
        self.check_achievements()
        return self._notify(
            feed_success_text(food, hunger_before, self.hunger,
                              mood_before, self.mood,
                              aff + cooking_bonus, inv_left),
            bubble_text=f"{line}（饱腹 {int(hunger_before)}→"
                        f"{int(self.hunger)}）")

    def show_status(self):
        s = self.save
        self.say(f"好感 {s['affection']}（{level_of(s['affection'])}）· "
                 f"⭐ {s.get('stars', 0)} · 心情 {mood_emoji(self.mood)} · "
                 f"摸头 {s['pats']} · 投喂 {s['feeds']} · "
                 f"猜拳 {s.get('rps_w',0)}胜{s.get('rps_l',0)}负 · "
                 f"成就 {len(s.get('achievements', []))}/{len(ACHIEVEMENTS)}", 6)

    # ---------------- 番茄钟 / 游戏 ----------------
    def start_pomodoro(self, minutes, kind):
        self.pomodoro_end = time.time() + minutes * 60
        self.pomodoro_kind = kind
        if kind == "focus":
            self.set_state("think", 4)
            return self._notify(f"🍅 开始专注 {minutes} 分钟，我陪你一起学")
        self.set_state("tea", 4)
        return self._notify(f"🍵 休息 {minutes} 分钟，喝口茶吧")

    def cancel_pomodoro(self):
        self.pomodoro_end = None
        return self._notify("番茄钟取消啦", kind="warn")

    def start_game(self):
        if self.game:
            left = max(0, int(self.game["end"] - time.time()))
            return self._notify(
                f"接爱心进行中（已接 {self.game['score']} 颗，"
                f"还剩 {left} 秒），打完再开新局", kind="warn")
        self.game = {"score": 0, "end": time.time() + 30, "hearts": [],
                     "next_spawn": 0}
        self.set_state("cheer", 1.5)
        return self._notify("💗 接爱心开始！拖动她去接掉下来的爱心，30 秒",
                            bubble_text="接爱心开始！拖动我去接掉下来的爱心，30 秒！")

    def end_game(self):
        g, self.game = self.game, None
        best = self.save.get("best_score", 0)
        if g["score"] > best:
            self.save["best_score"] = g["score"]
            self.say(f"新纪录！接到了 {g['score']} 颗爱心！", 5)
        else:
            self.say(f"接到了 {g['score']} 颗爱心（最高 {best}）", 5)
        self.set_state("cheer", 2.4)
        self.hearts(10)
        self.bump_mood(10)
        self.energy = max(0, self.energy - 5)
        self.track("game")
        self.shift_trait("lively", 1.0)
        self.add_coins(g["score"])
        self.gain_skill("sport", 14)
        self.gain_xp(8 + g["score"] // 2)
        self.add_affection(3)
        if g["score"] >= 5:
            self.add_stars(g["score"] // 5)
        self.persist()
        self.check_achievements()

    # ---------------- 一起玩 ----------------
    def play_rps(self, choice):
        hers = random.choice(list(RPS))
        res = rps_result(choice, hers)
        mine, her = RPS[choice], RPS[hers]
        if res == "win":
            self.save["rps_w"] = self.save.get("rps_w", 0) + 1
            self.set_state("pout", 2.0)
            self._notify(f"✊ 你{mine[1]} vs 我{her[1]}……你赢啦！⭐+1，心情+10、🪙+8", sec=4)
            self.bump_mood(8)
            self.track("rps_win")
            self.add_coins(8)
            self.gain_xp(8)
            self.add_affection(2)
            self.add_stars(1, quiet=True)
        elif res == "lose":
            self.save["rps_l"] = self.save.get("rps_l", 0) + 1
            self.set_state("cheer", 2.0)
            self._notify(f"✊ 你{mine[1]} vs 我{her[1]}，我赢啦！嘿嘿，心情+7、🪙+2", sec=4)
            self.bump_mood(5)
            self.add_coins(2)
            self.gain_xp(3)
            self.add_affection(1)
        else:
            self.save["rps_d"] = self.save.get("rps_d", 0) + 1
            self.set_state("shy", 1.8)
            self._notify(f"✊ 都是{mine[1]}，平局！再来？心情+4", sec=3.5)
            self.bump_mood(4)
            self.gain_xp(4)
        self.shift_trait("lively", 0.5)
        self.persist()
        self.check_achievements()

    def start_fetch(self):
        if self.fetch or self.hide:
            return self._notify(
                "已经在玩扔球啦，等她捡回来" if self.fetch
                else "她正躲着呢，找到她再扔球", kind="warn")
        self.sit_window = False
        sw = self.root.winfo_screenwidth()
        direction = 1 if self.x < sw / 2 else -1
        dist = random.randint(320, 620)
        tx = max(30, min(sw - 60, self.x + direction * dist))
        hx, hy = self._anchor()
        self.fetch = {"phase": "throw", "ball": [self.x + self.w / 2, self.y + self.h * 0.4],
                      "vx": (tx - self.x) / 26.0, "vy": -11.0,
                      "home_x": hx, "home_y": hy,
                      "pause_until": 0}
        self.set_state("wave", 1.0)
        return self._notify("🎾 球扔出去啦，她去捡了，捡完回锚点",
                            bubble_text="扔球啦！我去捡！", sec=2.5)

    def update_fetch(self, now, frame_factor=1.0):
        # v8.7.8：参数原名 f，函数里 f = self.fetch 把帧因子覆盖成
        # 状态 dict，随后 f["vx"] * f 变成 float * dict 抛 TypeError
        # （用户实机扔球报错）。状态改名 st，帧因子改名 frame_factor，
        # 两者永不重名。
        st = self.fetch
        ground = self.floor + self.h - 18
        if st["phase"] == "throw":
            st["ball"][0] += st["vx"] * frame_factor
            st["ball"][1] += st["vy"] * frame_factor
            st["vy"] += 0.85 * frame_factor
            if st["ball"][1] >= ground:
                st["ball"][1] = ground
                st["phase"] = "chase"
        elif st["phase"] in ("chase", "return"):
            target = st["ball"][0] - self.w / 2 if st["phase"] == "chase" else st["home_x"]
            target_y = self.floor if st["phase"] == "chase" else st.get("home_y", self.floor)
            dx = target - self.x
            if abs(dx) > 2:
                self.facing = 1 if dx > 0 else -1
            if abs(dx) < 8 and abs(target_y - self.y) < 10:
                if st["phase"] == "chase":
                    st["phase"] = "pickup"
                    st["pause_until"] = now + 0.7
                    self.set_state("heart", 0.7)
                    self.say("捡到啦！", 2)
                    self.hearts(4)
                else:
                    self.fetch = None
                    self.save["fetch_count"] = self.save.get("fetch_count", 0) + 1
                    self.set_state("cheer", 2.2)
                    self.say("给你！再扔一次嘛 ⭐+1", 3.5)
                    self.hearts(8)
                    self.bump_mood(10)
                    self.energy = max(0, self.energy - 3)
                    self.hunger = max(0, self.hunger - 2)
                    self.track("fetch")
                    self.shift_trait("lively", 1.0)
                    self.add_coins(10 + 2 * (self.skill_lv("sport") - 1))
                    self.gain_skill("sport", 16)
                    self.gain_xp(10)
                    self.add_affection(2)
                    self.add_stars(1, quiet=True)
                    self.check_achievements()
            else:
                self.x += max(-6.5 * frame_factor,
                              min(6.5 * frame_factor, dx))
                self.y += (target_y - self.y) * 0.3
                self.state = "walk1"   # 帧/起伏由 tick 走路动画统一推进
                self.state_until = 0
                if st["phase"] == "return":
                    st["ball"] = [self.x + self.w / 2 + self.facing * self.w * 0.3,
                                  self.y + self.h * 0.55]
        elif st["phase"] == "pickup" and now >= st["pause_until"]:
            st["phase"] = "return"

    def start_hide(self):
        if self.hide or self.fetch:
            return self._notify(
                "已经在躲猫猫啦，去找她吧" if self.hide
                else "她正捡球呢，回来再躲猫猫", kind="warn")
        self.sit_window = False
        self.follow = False
        sw, sh = self.root.winfo_screenwidth(), self.root.winfo_screenheight()
        side = random.choice(["left", "right", "left", "right", "top"])
        if side == "left":
            self.x, self.facing = -self.w * 0.62, 1
            self.y = random.randint(80, max(90, sh - self.h - 160))
        elif side == "right":
            self.x, self.facing = sw - self.w * 0.38, -1
            self.y = random.randint(80, max(90, sh - self.h - 160))
        else:
            self.x = random.randint(60, max(70, sw - self.w - 60))
            self.y = -self.h * 0.55
        self.hide = {"end": time.time() + 60, "next_hint": time.time() + 5}
        self.set_state("shy")
        self.bump_mood(5)
        return self._notify("🙈 躲猫猫开始！她藏到屏幕边缘了，点到她算找到",
                            bubble_text="躲猫猫开始！我藏好啦，来找我~", sec=4)

    def found_hide(self):
        self.hide = None
        # 从藏身的边缘走回锚点（不瞬移），到了再欢呼
        self.x, self.y = clamp_anchor(self.x, self.y, self.w, self.h,
                                      self._screen_bounds())
        self._last_xy = (self.x, self.y)
        hx, hy = self._anchor()
        self.wander = {"tx": hx, "ty": hy, "phase": "return",
                       "pause_until": 0, "arrive_state": "cheer"}
        self.state = "walk1"
        self.state_until = 0
        self.save["hide_found"] = self.save.get("hide_found", 0) + 1
        self.say("被找到啦！你好厉害 ⭐+2，我走回去啦", 4)
        self.hearts(12)
        self.bump_mood(12)
        self.track("hide")
        self.add_coins(15)
        self.gain_xp(12)
        self.add_affection(3)
        self.add_stars(2, quiet=True)
        self.check_achievements()

    def start_party(self):
        self.sleeping = False
        self.party_end = time.time() + 30 + (15 if self.skill_lv("dance") >= 3 else 0)
        self.party_next = 0
        self.save["parties"] = self.save.get("parties", 0) + 1
        self.bump_mood(15)
        self.energy = max(0, self.energy - 6)
        self.track("party")
        self.shift_trait("lively", 1.5)
        self.add_coins(10 + 3 * (self.skill_lv("dance") - 1))
        self.gain_skill("dance", 20)
        self.gain_xp(12)
        self.add_affection(3)
        self.check_achievements()
        return self._notify("💃 跳舞派对开始啦，心情+17，精力-6",
                            bubble_text="跳舞派对！♪♫", sec=3)

    def fortune(self):
        text, _stars = random.choice(FORTUNES)
        self.save["fortunes"] = self.save.get("fortunes", 0) + 1
        self.set_state("think", 1.6)
        self.bump_mood(3)
        self.gain_xp(2)
        self.persist()
        return self._notify(f"🔮 今日运势：{text}", sec=6)

    def wear_accessory(self, key):
        name, need_lv, cost = ACCESSORIES[key]
        unlocked = self.save.setdefault("unlocked_acc", ["bow"])
        if key not in unlocked:
            if level_index(self.save["affection"]) >= need_lv:
                unlocked.append(key)
                self.say(f"好感解锁了{name}！", 4)
            elif self.save.get("stars", 0) >= cost:
                self.save["stars"] -= cost
                unlocked.append(key)
                self.say(f"用 ⭐{cost} 解锁了{name}！", 4)
            else:
                return self._notify(
                    f"{name}还没解锁：好感「{LEVELS[need_lv][1]}」或"
                    f"⭐{cost}（你有⭐{self.save.get('stars', 0)}，"
                    f"还差⭐{cost - self.save.get('stars', 0)}）",
                    kind="warn")
        self.accessory = None if self.accessory == key else key
        self.set_state("shy" if self.accessory else "wave", 1.8)
        self.bump_mood(5)
        self.persist()
        return self._notify(
            f"✅ 戴上{name}啦，心情+5" if self.accessory
            else f"摘下{name}啦",
            bubble_text=f"戴上{name}啦，好看吗？" if self.accessory
            else "摘下来啦", sec=3)

    def draw_accessory(self, c, dx=0, dy=0):
        if not self.accessory:
            return
        # dx/dy 是姿势锚点校正量，装扮跟着人物一起移，不飘
        cx, w, h = 15 + self.w / 2 + dx, self.w, self.h
        if self.accessory == "bow":
            bx, by = cx + self.facing * w * 0.20, h * 0.10 + dy
            r = w * 0.11
            c.create_polygon(bx, by, bx - r * 1.5, by - r, bx - r * 1.5, by + r,
                             fill="#ff5c8a", outline="#d6336c")
            c.create_polygon(bx, by, bx + r * 1.5, by - r, bx + r * 1.5, by + r,
                             fill="#ff5c8a", outline="#d6336c")
            c.create_oval(bx - r * 0.45, by - r * 0.45, bx + r * 0.45, by + r * 0.45,
                          fill="#ff8fab", outline="#d6336c")
        elif self.accessory == "catears":
            for sgn in (-1, 1):
                ex, ey, r = cx + sgn * w * 0.21, h * 0.10 + dy, w * 0.13
                c.create_polygon(ex - r, ey + r * 0.6, ex + sgn * r * 0.2, ey - r * 1.3,
                                 ex + r, ey + r * 0.6, fill="#f5e6c8", outline="#c9a86a")
                c.create_polygon(ex - r * 0.45, ey + r * 0.35, ex + sgn * r * 0.15, ey - r * 0.7,
                                 ex + r * 0.45, ey + r * 0.35, fill="#ffb3c6", outline="")
        elif self.accessory == "crown":
            cw, cy = w * 0.34, h * 0.075 + dy
            pts = [cx - cw / 2, cy + h * 0.07, cx - cw / 2, cy,
                   cx - cw / 4, cy + h * 0.035, cx, cy - h * 0.03,
                   cx + cw / 4, cy + h * 0.035, cx + cw / 2, cy,
                   cx + cw / 2, cy + h * 0.07]
            c.create_polygon(*pts, fill="#ffd43b", outline="#e8a013")
            c.create_oval(cx - 4, cy + h * 0.03, cx + 4, cy + h * 0.03 + 8,
                          fill="#ff5c8a", outline="")
        elif self.accessory == "glasses":
            gy, r = h * 0.30 + dy, w * 0.115
            for sgn in (-1, 1):
                gx = cx + sgn * w * 0.145
                c.create_oval(gx - r, gy - r, gx + r, gy + r, outline="#495057", width=3)
            c.create_line(cx - w * 0.03, gy, cx + w * 0.03, gy, fill="#495057", width=3)

    # ================= 养成系统 =================
    def level(self):
        return level_from_xp(self.save.get("xp", 0))[0]

    def ensure_day(self):
        today = datetime.date.today().isoformat()
        day = self.save.get("day") or {}
        if day.get("date") != today:
            if day.get("date") and sum(v for v in day.values() if isinstance(v, int)) > 0:
                self.save.setdefault("diary", []).append(
                    diary_text(day["date"], day, self.level()))
                self.save["diary"] = self.save["diary"][-30:]
            self.save["day"] = {"date": today}
            self.save["quests"] = gen_daily_quests(today)
        changed = day.get("date") != today
        iso = datetime.date.today().isocalendar()
        week_key = f"{iso[0]}-W{iso[1]:02d}"
        week = self.save.get("week") or {}
        if week.get("key") != week_key:
            self.save["week"] = {"key": week_key}
            self.save["weekly_quest"] = gen_weekly_quest(week_key)
            changed = True
        if changed:
            self.persist()

    def track(self, metric, n=1):
        self.ensure_day()
        for bucket in (self.save["day"], self.save["week"]):
            bucket[metric] = _as_int(bucket.get(metric), 0, lo=0) + n

    def shift_trait(self, name, delta):
        t = self.save.setdefault("traits", {})
        if not isinstance(t, dict):
            t = self.save["traits"] = {}
        t[name] = max(0.0, min(100.0,
                               _as_float(t.get(name), 50.0) + delta))

    def gain_xp(self, n, reason=""):
        before_lv = self.level()
        before_stage = stage_of(before_lv)[0]
        self.save["xp"] = self.save.get("xp", 0) + int(n)
        after_lv = self.level()
        if after_lv > before_lv:
            _i, stage_name, _m = stage_of(after_lv)
            self.set_state("cheer", 3)
            self.hearts(16)
            self.beep(1046, 200); self.beep(1318, 260)
            if stage_of(after_lv)[0] > before_stage:
                self.say(f"🎉 成长啦！进入「{stage_name}」阶段，Lv.{after_lv}！", 6)
                self.apply()          # 体型随阶段变化
            else:
                self.say(f"升级啦！Lv.{after_lv}（{stage_name}）", 5)
            self.bump_mood(10)
        self.persist()
        self.check_achievements()

    def gain_skill(self, name, n):
        skills = self.save.setdefault("skills", {})
        if not isinstance(skills, dict):
            skills = self.save["skills"] = {}
        sk = skills.get(name)
        if not isinstance(sk, dict):
            sk = skills[name] = {"lv": 1, "xp": 0}
        sk["lv"] = _as_int(sk.get("lv"), 1, lo=1, hi=10)
        sk["xp"] = _as_int(sk.get("xp"), 0, lo=0)
        if sk["lv"] >= 10:
            return
        sk["xp"] += int(n)
        while sk["lv"] < 10 and sk["xp"] >= skill_need(sk["lv"]):
            sk["xp"] -= skill_need(sk["lv"])
            sk["lv"] += 1
            self.say(f"{SKILLS[name]} 升到 Lv.{sk['lv']}！", 4)
            self.hearts(8)
        self.persist()
        self.check_achievements()

    def skill_lv(self, name):
        skills = self.save.get("skills", {})
        sk = skills.get(name) if isinstance(skills, dict) else None
        return _as_int(sk.get("lv"), 1, lo=1, hi=10) \
            if isinstance(sk, dict) else 1

    def add_coins(self, n, quiet=True):
        self.save["coins"] = self.save.get("coins", 0) + int(n)
        if n > 0:
            self.save["coins_earned"] = self.save.get("coins_earned", 0) + int(n)
        if not quiet:
            self.say(f"🪙 +{n}（共有 {self.save['coins']}）", 2.5)
        self.persist()
        self.check_achievements()

    # ---- 照顾动作 ----
    def bath(self):
        if self.cleanliness >= 100:
            return self._notify("清洁已经满啦（100/100），不用再洗，"
                                "等她玩脏一点再洗吧", kind="warn")
        clean_before = int(self.cleanliness)
        self.save["baths"] = self.save.get("baths", 0) + 1
        self.cleanliness = 100
        self.bump_mood(8)
        self.set_state("shy", 2.0)
        for _ in range(14):
            self.particles.append([self.w / 2 + random.randint(-40, 40),
                                   self.h * random.uniform(0.2, 0.8),
                                   random.uniform(-1.2, -0.5), random.uniform(1.4, 2.4),
                                   random.choice("○◎🫧"), "#a5d8ff"])
        self.track("baths")
        self.gain_xp(8)
        self.add_affection(2)   # 附带心情+2，合计心情+10
        return self._notify(
            f"✅ 洗香香啦：清洁 {clean_before}→100，心情+10，好感+2",
            bubble_text="洗香香啦，泡泡好舒服~")

    def toggle_sleep(self):
        self.sleeping = not self.sleeping
        if self.sleeping:
            self.set_state("sleep")
            return self._notify(
                f"💤 她睡着啦：精力+30/小时（现在{int(self.energy)}），"
                "再点一次叫醒她",
                bubble_text="晚安……叫我点一下我就醒")
        self.set_state("stretch", 1.8)
        return self._notify(f"☀️ 醒啦！当前精力 {int(self.energy)}/100",
                            bubble_text="醒啦！精神满满", sec=3)

    def start_study(self):
        if self.study_end:
            left = max(0, int(self.study_end - time.time()))
            return self._notify(
                f"已经在学习啦，还剩 {left // 60} 分 {left % 60:02d} 秒，"
                "学完有学识+30、🪙+30", kind="warn", sec=3)
        self.sleeping = False
        self.study_end = time.time() + 600
        self.set_state("think", 4)
        return self._notify("📖 学习 10 分钟开始啦，学完学识+30、🪙+30",
                            bubble_text="学习 10 分钟开始，我认真读书陪你")

    def check_study(self, now):
        if self.study_end and now >= self.study_end:
            self.study_end = None
            self.save["studies"] = self.save.get("studies", 0) + 1
            bonus = 1 + 0.08 * (self.skill_lv("scholar") - 1)
            self.energy = max(0, self.energy - 10)
            self.hunger = max(0, self.hunger - 5)
            self.set_state("cheer", 3)
            self.say("学习完成！学识涨啦 🪙+30", 5)
            self.hearts(10)
            self.beep(1174, 240)
            self.track("studies")
            self.shift_trait("quiet", 1.5)
            self.add_coins(30)
            self.gain_skill("scholar", 30)
            self.gain_xp(int(45 * bonus))
            self.add_affection(3)

    def start_walk_tour(self):
        if self.walk_tour or self.fetch or self.hide:
            return self._notify(
                "已经在散步啦，等她绕完一圈回来" if self.walk_tour
                else "她正捡球呢，回来再散步" if self.fetch
                else "她正躲着呢，找到她再散步", kind="warn")
        self.sit_window = False
        self.sleeping = False
        sw = self.root.winfo_screenwidth()
        # 最后一站是锚点：放左下角就回左下角，不再回写死的右下角
        pts = walk_tour_points(self._anchor(), self.w, sw, self.floor)
        self.walk_tour = {"pts": pts, "i": 0}
        return self._notify("🚶 散步去啦，绕屏幕一圈，散完回锚点（心情+14）",
                            bubble_text="散步去啦，绕屏幕一圈，散完回这里~",
                            sec=3.5)

    def update_walk_tour(self, now, f):
        wt = self.walk_tour
        tx, ty = wt["pts"][wt["i"]]
        dx, dy = tx - self.x, ty - self.y
        d = math.hypot(dx, dy)
        if d < 10:
            wt["i"] += 1
            if wt["i"] >= len(wt["pts"]):
                self.walk_tour = None
                self.x, self.y = self._anchor()   # 精确落回锚点
                self.save["walks"] = self.save.get("walks", 0) + 1
                self.energy = max(0, self.energy - 8)
                self.cleanliness = max(0, self.cleanliness - 6)
                self.bump_mood(12)
                self.set_state("cheer", 2.4)
                self.say("散步回来啦，风景真好！", 4)
                self.track("walks")
                self.shift_trait("lively", 1.0)
                self.gain_skill("sport", 18)
                self.gain_xp(15)
                self.add_affection(2)
            return
        if abs(dx) > 2:
            self.facing = 1 if dx > 0 else -1
        step = 3.2 * f * (1 + 0.05 * (self.skill_lv("sport") - 1))
        self.x += dx / d * step
        self.y += dy / d * step
        self.state = "walk1"   # 帧/起伏由 tick 走路动画统一推进
        self.state_until = 0

    def use_toy(self, key):
        name, price, mood_gain, skill, line = TOY_ITEMS[key]
        if key not in self.save.get("toys_owned", []):
            coins = self.save.get("coins", 0)
            short = f"，还差🪙{price - coins}" if coins < price else ""
            return self._notify(
                f"还没买{name}——点这里去商店买"
                f"（🪙{price}，你有🪙{coins}{short}）",
                kind="warn", action="shop", sec=3.5)
        mood_before = self.mood
        self.save["toys_used"] = self.save.get("toys_used", 0) + 1
        self.sleeping = False
        self.bump_mood(mood_gain)
        if key == "guitar":
            self.set_state("dance", 5); self.notes(8)
        elif key == "bubble":
            self.set_state("cheer", 3)
            for _ in range(12):
                self.particles.append([self.w / 2 + random.randint(-50, 50),
                                       self.h * random.uniform(0.2, 0.7),
                                       random.uniform(-1.4, -0.6), random.uniform(1.5, 2.5),
                                       "○", "#a5d8ff"])
        elif key == "book":
            self.set_state("read", 6)
        else:
            self.set_state("jump", 0.6); self.jump_t = time.time(); self.hearts(6)
        self.track("toy")
        self.shift_trait("lively" if skill == "sport" else "quiet", 0.8)
        self.gain_skill(skill, 12)
        self.gain_xp(8)
        self.add_affection(2)   # 附带心情+2
        return self._notify(
            f"✅ 玩{name}：心情 {int(mood_before)}→{int(self.mood)}，"
            f"{SKILLS[skill]}+12，好感+2",
            bubble_text=line)

    def random_event(self, now):
        self.next_event = now + random.uniform(1200, 2400)
        if self.sleeping or self.game or self.hide or self.fetch:
            return
        self.save["events"] = self.save.get("events", 0) + 1
        ev = random.choice(["coin", "butterfly", "sneeze", "hum", "star"])
        if ev == "coin":
            n = random.randint(15, 40)
            self.set_state("surprise", 2)
            self.say(f"咦，地上有金币！🪙+{n}", 4)
            self.add_coins(n)
        elif ev == "butterfly":
            self.set_state("wave", 3)
            self.say("有蝴蝶！等等我~", 4)
            self.particles.append([self.w / 2 + 40, self.h * 0.2, -0.8, 3.0, "🦋", "#ff8fab"])
        elif ev == "sneeze":
            self.set_state("shy", 1.6)
            self.say("阿嚏！……嘿嘿", 3)
        elif ev == "hum":
            self.set_state("dance", 3)
            self.notes(6)
            self.say("哼哼~♪", 3)
        else:
            self.set_state("heart", 2)
            self.hearts(6)
            self.say("刚才好像看到流星了", 3.5)
        self.bump_mood(4)
        self.gain_xp(3)

    # ---- 商店 / 任务 ----
    def buy_item(self, kind, key):
        if kind == "food":
            name, price = FOOD_ITEMS[key][0], FOOD_ITEMS[key][1]
            stage_need = FOOD_ITEMS[key][8]
            if stage_of(self.level())[0] < stage_need:
                return self._notify(
                    f"{name}要「{STAGES[stage_need][1]}」阶段才能买"
                    f"（现在 Lv.{self.level()}）", kind="warn")
        else:
            name, price = TOY_ITEMS[key][0], TOY_ITEMS[key][1]
            if key in self.save.get("toys_owned", []):
                return self._notify(f"{name} 已经有啦，在面板心情类里玩",
                                    kind="warn", sec=3)
        if self.save.get("coins", 0) < price:
            coins = self.save.get("coins", 0)
            return self._notify(
                f"金币不够：{name}要🪙{price}，你有🪙{coins}，"
                f"还差🪙{price - coins}", kind="warn")
        self.save["coins"] -= price
        if kind == "food":
            inv = self.save.setdefault("inventory", {})
            inv[key] = inv.get(key, 0) + 1
            detail = f"背包×{inv[key]}，回面板饱腹类就能喂"
        else:
            self.save.setdefault("toys_owned", []).append(key)
            detail = "在面板心情类里玩"
        self.hearts(6)
        self.persist()
        self.check_achievements()
        return self._notify(
            f"✅ 买到{name}啦（-🪙{price}，还剩🪙{self.save['coins']}），"
            f"{detail}", bubble_text=f"买到{name}啦！", sec=3.5)

    def claim_quest(self, quest, bucket):
        qid, name, metric, target, coins, xp = QUEST_BY_ID[quest["id"]]
        progress = bucket.get(metric, 0)
        if quest.get("claimed"):
            return self._notify(f"「{name}」奖励已经领过啦", kind="warn",
                                sec=3)
        if progress < target:
            return self._notify(
                f"「{name}」还没完成（{progress}/{target}），"
                f"还差 {target - progress}", kind="warn", sec=3.5)
        quest["claimed"] = True
        self.save["quests_claimed"] = self.save.get("quests_claimed", 0) + 1
        self.hearts(10)
        self.add_coins(coins)
        self.gain_xp(xp)
        self.persist()
        self.check_achievements()
        return self._notify(
            f"✅ 任务完成：{name}！🪙+{coins}（共有🪙{self.save.get('coins', 0)}）、"
            f"经验+{xp}", sec=5)

    # ---- 窗口（状态/商店/任务/日记/图鉴）----
    def _window(self, title, w=560, h=520, scroll=True):
        """子窗口：居中打开；默认可滚动（canvas+滚动条，滚轮走全局
        路由，悬停按钮/卡片上也能滚），内容建完后按实际高度自适应
        窗口高（装得下全显示、装不下滚轮滚），不再下面显示不全。
        返回内容容器（scroll 时是内层 frame，调用方照常 pack）。"""
        self._hide_tooltip()
        old = self.windows.get(title)
        if old is not None:
            try:
                old.destroy()
            except Exception:
                pass
        self._scroll_windows.pop(title, None)
        win = tk.Toplevel(self.root)
        win.title(title)
        sw, sh = self.root.winfo_screenwidth(), self.root.winfo_screenheight()
        w = max(360, min(w, sw - 40))
        h = fit_window_height(h, sh)
        x, y = centered_position(w, h, sw, sh)
        win.geometry(f"{w}x{h}+{x}+{y}")
        win.configure(bg=THEME["bg"])
        win.attributes("-topmost", self.topmost)
        try:
            win.iconbitmap(os.path.join(HERE, "chi.ico"))
        except Exception:
            pass
        self.windows[title] = win
        win.protocol("WM_DELETE_WINDOW",
                     lambda t=title, wn=win: self._close_subwindow(t, wn))
        if not scroll:
            return win
        outer = tk.Frame(win, bg=THEME["bg"])
        outer.pack(fill="both", expand=True)
        canvas = tk.Canvas(outer, bg=THEME["bg"], highlightthickness=0,
                           bd=0)
        bar = tk.Scrollbar(outer, orient="vertical", command=canvas.yview,
                           width=10, bd=0, relief="flat",
                           highlightthickness=0, bg=THEME["btn"],
                           troughcolor=THEME["bg"],
                           activebackground=THEME["btn_hover"])
        canvas.configure(yscrollcommand=bar.set)
        bar.pack(side="right", fill="y")
        canvas.pack(side="left", fill="both", expand=True)
        inner = tk.Frame(canvas, bg=THEME["bg"])
        inner_id = canvas.create_window((0, 0), window=inner, anchor="nw")
        inner.bind("<Configure>", lambda e: canvas.configure(
            scrollregion=canvas.bbox("all")))
        canvas.bind("<Configure>", lambda e: canvas.itemconfigure(
            inner_id, width=e.width))
        self._scroll_windows[title] = {"win": win, "inner": inner,
                                       "canvas": canvas, "bar": bar,
                                       "w": w}
        # 内容是调用方同步建的，after_idle 时已建完：按实际高度定窗高
        win.after_idle(lambda t=title: self._fit_subwindow(t))
        return inner

    def _close_subwindow(self, title, win):
        self._hide_tooltip()
        self._scroll_windows.pop(title, None)
        if self.windows.get(title) is win:
            self.windows.pop(title, None)
        try:
            win.destroy()
        except Exception:
            pass

    def _fit_subwindow(self, title):
        """按内容实际高度调整子窗口：装得下全显示并收起滚动条，
        装不下顶到屏高-80 并保留滚动条；调整后重新居中。"""
        meta = self._scroll_windows.get(title)
        if not meta:
            return
        win, inner, canvas, bar = (meta["win"], meta["inner"],
                                   meta["canvas"], meta["bar"])
        try:
            if not win.winfo_exists():
                return
            inner.update_idletasks()
            req_h = inner.winfo_reqheight()
            req_w = inner.winfo_reqwidth()
            sw = self.root.winfo_screenwidth()
            sh = self.root.winfo_screenheight()
            w = max(meta["w"], min(req_w + 12, sw - 40))
            h = fit_window_height(req_h, sh)
            if req_h <= h:
                bar.pack_forget()          # 全显示，不需要滚动条
            elif not bar.winfo_ismapped():
                bar.pack(side="right", fill="y")
            x, y = centered_position(w, h, sw, sh)
            win.geometry(f"{w}x{h}+{x}+{y}")
            canvas.configure(scrollregion=canvas.bbox("all"))
            canvas.yview_moveto(0.0)
        except Exception:
            pass

    def _global_wheel(self, event):
        """全局滚轮路由：按事件所在顶层窗口分发到面板/子窗口的滚动
        区域。bind_all 保证悬停在按钮/卡片/状态条上滚轮也生效；
        滚动前收起 tooltip 不残留。"""
        try:
            top = event.widget.winfo_toplevel()
        except Exception:
            return
        if getattr(event, "num", None) == 4:
            delta = -1
        elif getattr(event, "num", None) == 5:
            delta = 1
        else:
            delta = -1 if event.delta > 0 else 1
        # 悬停在 tooltip 上滚动：转给面板（tooltip 是它上面冒的）
        if self._tooltip is not None and top is self._tooltip:
            top = self.dashboard
        for meta in list(self._scroll_windows.values()):
            if meta["win"] is top:
                self._hide_tooltip()
                try:
                    meta["canvas"].yview_scroll(delta * 3, "units")
                except Exception:
                    pass
                return
        if self.dashboard is not None and top is self.dashboard:
            self._hide_tooltip()
            canvas = self.dashboard_refs.get("content_canvas")
            if canvas is not None:
                try:
                    canvas.yview_scroll(delta * 3, "units")
                except Exception:
                    pass

    def _header(self, win, text, size=15):
        tk.Label(win, text=text, bg=THEME["bg"], fg=THEME["title"],
                 font=(THEME["font"], size, "bold")).pack(pady=(12, 6))

    def _section(self, win, text):
        tk.Label(win, text=text, bg=THEME["bg"], fg=THEME["accent_dark"],
                 font=(THEME["font"], 11, "bold")).pack(pady=(10, 3))

    def _style_button(self, b, accent=False, dim=False):
        """v8.7.3 按钮皮肤：描边+悬停/按下/禁用态全走当前主题。
        悬停回调读实时 THEME，换皮肤后旧按钮也不会串色。
        v8.7.4 dim=灰显（×0/已满/未拥有）：只是视觉区分，按钮仍
        可点，点了在面板提示行说明原因，绝不做成点了没反应的死键。"""
        b._accent = accent
        b._dim = dim
        def paint(hover=False):
            if dim:
                b.configure(bg=THEME["btn"] if hover else THEME["disabled_bg"],
                            fg=THEME["btn_fg"] if hover else THEME["disabled_fg"],
                            activebackground=THEME["btn_pressed"],
                            activeforeground=THEME["btn_hover_fg"],
                            highlightbackground=THEME["border"],
                            highlightcolor=THEME["border"])
            elif accent:
                b.configure(bg=THEME["accent_dark"] if hover else THEME["accent"],
                            fg=THEME["accent_fg"],
                            activebackground=THEME["accent_dark"],
                            activeforeground=THEME["accent_fg"],
                            highlightbackground=THEME["accent_dark"],
                            highlightcolor=THEME["accent_dark"])
            else:
                b.configure(bg=THEME["btn_hover"] if hover else THEME["btn"],
                            fg=THEME["btn_hover_fg"] if hover else THEME["btn_fg"],
                            activebackground=THEME["btn_pressed"],
                            activeforeground=THEME["btn_hover_fg"],
                            highlightbackground=THEME["btn_border"],
                            highlightcolor=THEME["btn_border"])
            b.configure(disabledforeground=THEME["disabled_fg"])
        b._paint = paint
        paint()
        b.bind("<Enter>", lambda e: paint(True), add="+")
        b.bind("<Leave>", lambda e: paint(False), add="+")
        return b

    def _btn(self, parent, text, command, fill_x=True, tooltip=""):
        b = tk.Button(parent, text=text, command=command, relief="flat", bd=0,
                      highlightthickness=1, cursor="hand2",
                      font=(THEME["font"], 10), pady=5, padx=8, wraplength=480)
        self._style_button(b)
        self._attach_tooltip(b, tooltip)
        if fill_x:
            b.pack(fill="x", padx=28, pady=2)
        else:
            b.pack(pady=6)
        return b

    def _bar(self, parent, label, value, color, text=None):
        row = tk.Frame(parent, bg=THEME["bg"])
        row.pack(fill="x", padx=18, pady=2.5)
        tk.Label(row, text=label, bg=THEME["bg"], fg=THEME["ink"], width=10,
                 anchor="w", font=(THEME["font"], 10)).pack(side="left")
        c = tk.Canvas(row, width=330, height=16, bg=THEME["bg"], highlightthickness=0)
        c.pack(side="left")
        rounded_rect(c, 0, 1, 330, 15, 7, fill=THEME["track"], outline="")
        fw = 330 * max(0, min(100, value)) / 100
        if fw > 4:
            rounded_rect(c, 0, 1, max(14, fw), 15, 7, fill=color, outline="")
        tk.Label(row, text=text or f"{int(value)}", bg=THEME["bg"], fg=THEME["ink"],
                 font=(THEME["font"], 10)).pack(side="left", padx=7)

    def open_status(self):
        self.ensure_day()
        lv, into, need = level_from_xp(self.save.get("xp", 0))
        _i, stage_name, _m = stage_of(lv)
        win = self._window("小叽的养成状态", 560, 680)
        tk.Label(win, text=f"小叽 · Lv.{lv}「{stage_name}」",
                 bg=THEME["bg"], fg=THEME["title"], font=("Microsoft YaHei", 16, "bold")).pack(pady=8)
        self._bar(win, "经验", 100 * into / need if need else 100, "#ff8fab",
                  f"{into}/{need}" if need else "MAX")
        self._bar(win, "🍰 饱腹", self.hunger, "#ffa94d")
        self._bar(win, "⚡ 精力", self.energy, "#ffd43b")
        self._bar(win, "🫧 清洁", self.cleanliness, "#74c0fc")
        self._bar(win, "💗 心情", self.mood, "#ff7aa2")
        self._bar(win, "🌿 健康", health_of(self.hunger, self.energy,
                                             self.cleanliness, self.mood), "#69db7c")
        s = self.save
        tk.Label(win, text=f"🪙 金币 {s.get('coins',0)} · ⭐ 星星 {s.get('stars',0)} · "
                           f"♥ 好感 {s['affection']}（{level_of(s['affection'])}）",
                 bg=THEME["bg"], fg=THEME["ink"], font=("Microsoft YaHei", 11)).pack(pady=6)
        tk.Label(win, text="—— 技能 ——", bg=THEME["bg"], fg=THEME["title"],
                 font=("Microsoft YaHei", 11, "bold")).pack()
        for k, name in SKILLS.items():
            sk = s.get("skills", {}).get(k, {"lv": 1, "xp": 0})
            need_sk = skill_need(sk["lv"]) if sk["lv"] < 10 else 0
            self._bar(win, name, 100 * sk["xp"] / need_sk if need_sk else 100,
                      "#b197fc", f"Lv.{sk['lv']}" + (f" {sk['xp']}/{need_sk}" if need_sk else " MAX"))
        tk.Label(win, text="—— 性格 ——", bg=THEME["bg"], fg=THEME["title"],
                 font=("Microsoft YaHei", 11, "bold")).pack(pady=(6, 0))
        tr = s.get("traits", {})
        for k, name in (("intimacy", "亲密度"), ("lively", "活泼"), ("quiet", "文静"),
                        ("foodie", "吃货")):
            self._bar(win, name, tr.get(k, 50), "#ffc2d1")
        inv = s.get("inventory", {})
        inv_text = "、".join(f"{FOOD_ITEMS[k][0]}×{v}" for k, v in inv.items() if v) or "空"
        toys = "、".join(TOY_ITEMS[k][0] for k in s.get("toys_owned", [])) or "无"
        tk.Label(win, text=f"背包：{inv_text}\n玩具：{toys}",
                 bg=THEME["bg"], fg=THEME["ink"], font=("Microsoft YaHei", 10),
                 wraplength=500, justify="left").pack(pady=8)
        self._btn(win, "🔄 刷新", self.open_status, fill_x=False,
                  tooltip="重新打开状态页，刷新五维/技能/背包数值")

    def _subwindow_notice(self, win):
        """子窗口顶部承接最近一次点击反馈（买成功/金币不够等），
        不用回面板或盯气泡才知道结果。v8.7.6：标签登记在案，
        与面板提示行同步更新/自动消失（到期撤掉，不常驻）。"""
        text, kind, _action = getattr(self, "dashboard_notice",
                                      ("", "info", None))
        if not text or kind == "info":
            return
        lab = tk.Label(win, text=text,
                       bg=THEME["accent_dark"] if kind == "warn"
                       else THEME["chip_bg"],
                       fg=THEME["accent_fg"] if kind == "warn"
                       else THEME["chip_fg"],
                       font=(THEME["font"], 10, "bold"), wraplength=500,
                       justify="center", padx=10, pady=6)
        lab.pack(fill="x", padx=16, pady=(8, 0))
        labels = getattr(self, "_subwindow_notice_labels", None)
        if labels is None:
            labels = self._subwindow_notice_labels = []
        labels.append(lab)

    def open_shop(self):
        win = self._window("小叽商店", 560, 640)
        self._subwindow_notice(win)
        tk.Label(win, text=f"🪙 金币 {self.save.get('coins',0)}",
                 bg=THEME["bg"], fg=THEME["title"], font=("Microsoft YaHei", 14, "bold")).pack(pady=8)
        tk.Label(win, text="—— 食物（买进背包，右键喂食）——", bg=THEME["bg"],
                 fg=THEME["ink"], font=("Microsoft YaHei", 11, "bold")).pack()
        for key, item in FOOD_ITEMS.items():
            if item[1] == 0:
                continue
            locked = stage_of(self.level())[0] < item[8]
            label = f"{item[0]} 🪙{item[1]} 饱腹+{item[2]}" + \
                    (f"（{STAGES[item[8]][1]}阶段解锁）" if locked else
                     f" 背包×{self.save.get('inventory',{}).get(key,0)}")
            self._btn(win, label, lambda k=key: (self.buy_item("food", k), self.open_shop()),
                      tooltip=shop_tooltip("food", key, self._tooltip_ctx()))
        tk.Label(win, text="—— 玩具（买一次，永久玩）——", bg=THEME["bg"],
                 fg=THEME["ink"], font=("Microsoft YaHei", 11, "bold")).pack(pady=(8, 0))
        for key, item in TOY_ITEMS.items():
            owned = key in self.save.get("toys_owned", [])
            label = f"{item[0]} " + ("✓ 已拥有" if owned else f"🪙{item[1]}")
            self._btn(win, label, lambda k=key: (self.buy_item("toy", k), self.open_shop()),
                      tooltip=shop_tooltip("toy", key, self._tooltip_ctx()))

    def open_quests(self):
        self.ensure_day()
        win = self._window("每日任务", 560, 420)
        self._subwindow_notice(win)
        tk.Label(win, text="🌸 今日任务（打开菜单才看得到，不催你）",
                 bg=THEME["bg"], fg=THEME["title"], font=("Microsoft YaHei", 13, "bold")).pack(pady=8)
        for q in self.save.get("quests", []):
            qid, name, metric, target, coins, xp = QUEST_BY_ID[q["id"]]
            prog = min(target, self.save["day"].get(metric, 0))
            label = f"{'✓' if q.get('claimed') else '○'} {name}（{prog}/{target}）🪙{coins} XP{xp}"
            self._btn(win, label, lambda q=q: (self.claim_quest(q, self.save["day"]), self.open_quests()),
                      tooltip=f"「{name}」进度{prog}/{target}，完成点这里领🪙{coins}和经验{xp}")
        wq = self.save.get("weekly_quest") or {}
        if wq.get("id"):
            qid, name, metric, target, coins, xp = QUEST_BY_ID[wq["id"]]
            prog = min(target, self.save["week"].get(metric, 0))
            tk.Label(win, text="🌟 本周任务", bg=THEME["bg"], fg=THEME["title"],
                     font=("Microsoft YaHei", 12, "bold")).pack(pady=(10, 2))
            label = f"{'✓' if wq.get('claimed') else '○'} {name}（{prog}/{target}）🪙{coins} XP{xp}"
            self._btn(win, label, lambda: (self.claim_quest(wq, self.save["week"]), self.open_quests()),
                      tooltip=f"本周任务「{name}」进度{prog}/{target}，完成点这里领🪙{coins}和经验{xp}")

    def open_diary(self):
        win = self._window("小叽的日记", 560, 520, scroll=False)
        text = tk.Text(win, bg=THEME["text_bg"], fg=THEME["text_fg"], font=("Microsoft YaHei", 11),
                       wrap="word", padx=12, pady=10)
        text.pack(fill="both", expand=True)
        entries = self.save.get("diary", [])
        text.insert("end", "\n\n".join(reversed(entries)) if entries
                    else "还没有日记。陪她过完一天，明天就会有第一篇啦。")
        text.configure(state="disabled")

    def open_album(self):
        win = self._window("收藏图鉴", 540, 380)
        s = self.save
        rows = [("装扮", len(s.get("unlocked_acc", [])), len(ACCESSORIES)),
                ("食物尝过", len(s.get("foods_tried", [])), len(FOOD_ITEMS)),
                ("玩具", len(s.get("toys_owned", [])), len(TOY_ITEMS)),
                ("成就", len(s.get("achievements", [])), len(ACHIEVEMENTS))]
        total = sum(r[2] for r in rows)
        got = sum(r[1] for r in rows)
        tk.Label(win, text=f"📖 收集进度 {got}/{total}（{100*got//max(1,total)}%）",
                 bg=THEME["bg"], fg=THEME["title"], font=("Microsoft YaHei", 14, "bold")).pack(pady=10)
        for name, g, t in rows:
            self._bar(win, name, 100 * g / t, "#ff8fab", f"{g}/{t}")


    def open_achievements(self):
        win = self._window("成就", 560, 580, scroll=False)
        got = self.save.get("achievements", [])
        self._header(win, f"🏆 成就 {len(got)}/{len(ACHIEVEMENTS)}")
        text = tk.Text(win, bg=THEME["text_bg"], fg=THEME["text_fg"], font=(THEME["font"], 10),
                       wrap="word", padx=12, pady=10, relief="flat")
        text.pack(fill="both", expand=True, padx=12, pady=(0, 12))
        lines = [("🏆 " if aid in got else "🔒 ") + f"{name}：{desc}"
                 for aid, name, desc, _c in ACHIEVEMENTS]
        text.insert("end", "\n\n".join(lines))
        text.configure(state="disabled")

    # ================= 托盘左键面板 =================
    def _dash_card(self, parent):
        return tk.Frame(parent, bg=THEME["card"], bd=0,
                        highlightbackground=THEME["border"], highlightthickness=1)

    def _dash_btn(self, parent, text, action, accent=False, font_size=10,
                  wrap=0, dim=False):
        # 长标签（如装扮解锁条件）自动小一号字，再靠 wraplength 换行兜底
        if len(text) > 16:
            font_size = min(font_size, 9)
        b = tk.Button(parent, text=text, relief="flat", bd=0, cursor="hand2",
                      highlightthickness=1,
                      font=(THEME["font"], font_size, "bold" if accent else "normal"),
                      pady=7, padx=6, wraplength=wrap,
                      command=lambda a=action: self._dashboard_dispatch(a))
        self._style_button(b, accent=accent, dim=dim)
        self._attach_tooltip(b, action_tooltip(action, self._tooltip_ctx()))
        return b

    def _dash_section(self, parent, text, color=None):
        # 分组标题：左侧色条+深色标题，颜色与对应状态条一致
        row = tk.Frame(parent, bg=THEME["section_bg"])
        row.pack(fill="x", padx=2, pady=(10, 3))
        if color:
            tk.Label(row, text=" ", bg=color, width=1).pack(side="left",
                                                            fill="y")
        tk.Label(row, text=text, bg=THEME["section_bg"],
                 fg=color or THEME["accent_dark"],
                 font=(THEME["font"], 11, "bold"), anchor="w").pack(
                     side="left", padx=(6, 0))

    # ---- v8.7.2 悬停说明（tooltip）----
    def _tooltip_ctx(self):
        return {"sleeping": getattr(self, "sleeping", False),
                "inventory": self.save.get("inventory", {}),
                "toys_owned": self.save.get("toys_owned", []),
                "unlocked_acc": self.save.get("unlocked_acc", ["bow"]),
                "affection": self.save.get("affection", 0),
                "autostart_state": getattr(self, "autostart_state",
                                           "unsupported"),
                "accessory": getattr(self, "accessory", None)}

    def _attach_tooltip(self, widget, text):
        """鼠标停住约 0.5 秒显示说明；移开/点击/滚动立刻消失。"""
        if not text:
            return
        widget.bind("<Enter>",
                    lambda e, w=widget, t=text: self._tooltip_enter(w, t),
                    add="+")
        widget.bind("<Leave>", lambda e: self._hide_tooltip(), add="+")
        widget.bind("<ButtonPress-1>", lambda e: self._hide_tooltip(),
                    add="+")

    def _tooltip_enter(self, widget, text):
        self._hide_tooltip()
        self._tooltip_target = widget
        try:
            self._tooltip_after = self.root.after(
                500, lambda: self._show_tooltip(widget, text))
        except Exception:
            pass

    def _show_tooltip(self, widget, text):
        self._tooltip_after = None
        try:
            if not widget.winfo_exists():
                return
            px, py = widget.winfo_pointerxy()
            under = widget.winfo_containing(px, py)
            if under is None or not str(under).startswith(str(widget)):
                return   # 鼠标已经移开，不闪现
            tip = tk.Toplevel(self.root)
            tip.overrideredirect(True)
            tip.attributes("-topmost", True)
            frame = tk.Frame(tip, bg=THEME["tooltip_bg"],
                             highlightbackground=THEME["tooltip_border"],
                             highlightthickness=1)
            frame.pack()
            tk.Label(frame, text=text, bg=THEME["tooltip_bg"],
                     fg=THEME["tooltip_fg"],
                     font=(THEME["font"], 9), wraplength=280,
                     justify="left", padx=8, pady=5).pack()
            tip.update_idletasks()
            tw, th = tip.winfo_reqwidth(), tip.winfo_reqheight()
            sw = self.root.winfo_screenwidth()
            sh = self.root.winfo_screenheight()
            x = max(8, min(widget.winfo_rootx(), max(8, sw - tw - 8)))
            y = widget.winfo_rooty() + widget.winfo_height() + 6
            if y + th > sh - 8:      # 下方放不下就显示在按钮上方
                y = widget.winfo_rooty() - th - 6
            y = max(8, y)
            tip.geometry(f"+{int(x)}+{int(y)}")
            self._tooltip = tip
        except Exception:
            self._tooltip = None

    def _hide_tooltip(self):
        if getattr(self, "_tooltip_after", None) is not None:
            try:
                self.root.after_cancel(self._tooltip_after)
            except Exception:
                pass
            self._tooltip_after = None
        if getattr(self, "_tooltip", None) is not None:
            try:
                self._tooltip.destroy()
            except Exception:
                pass
            self._tooltip = None
        self._tooltip_target = None

    def _dash_grid(self, parent, items, cols):
        """items: [(label, action)] / [(label, action, accent)] /
        [(label, action, accent, dim)]，网格大按钮。dim 灰显但可点。"""
        grid = tk.Frame(parent, bg=THEME["bg"])
        grid.pack(fill="x")
        for c in range(cols):
            grid.columnconfigure(c, weight=1, uniform="dash")
        for i, item in enumerate(items):
            label, action = item[0], item[1]
            accent = item[2] if len(item) > 2 else False
            dim = item[3] if len(item) > 3 else False
            wrap = max(90, getattr(self, "dashboard_w", 700) // cols - 36)
            b = self._dash_btn(grid, label, action, accent=accent,
                               font_size=9 if cols >= 3 else 10, wrap=wrap,
                               dim=dim)
            b.grid(row=i // cols, column=i % cols, sticky="ew", padx=3, pady=3)
        return grid

    @staticmethod
    def _dash_bar(canvas, pct, color):
        w = int(canvas.cget("width"))
        canvas.delete("all")
        rounded_rect(canvas, 0, 1, w, 15, 7, fill=THEME["track"], outline="")
        fw = w * max(0.0, min(100.0, pct)) / 100.0
        if fw > 4:
            rounded_rect(canvas, 0, 1, max(14, fw), 15, 7, fill=color, outline="")

    def open_dashboard(self):
        """托盘左键 / 右键菜单「打开面板」：单例，每次打开都在屏幕
        正中央（用户明确要求；拖动后停留原地，关掉重开或再点托盘
        图标会重新居中）。"""
        if self.dashboard is not None:
            try:
                if self.dashboard.winfo_exists():
                    self._hide_tooltip()
                    self.dashboard.deiconify()
                    self.dashboard.update_idletasks()
                    dw = self.dashboard.winfo_width()
                    dh = self.dashboard.winfo_height()
                    if dw > 50 and dh > 50:
                        cx, cy = centered_position(
                            dw, dh, self.root.winfo_screenwidth(),
                            self.root.winfo_screenheight())
                        self.dashboard.geometry(f"{dw}x{dh}+{cx}+{cy}")
                    self.dashboard.attributes("-topmost", self.topmost)
                    self.dashboard.lift()
                    self.dashboard.focus_force()
                    self._refresh_dashboard(rebuild=True)
                    return
            except Exception:
                pass
            self.dashboard = None
        self.ensure_day()
        sw, sh = self.root.winfo_screenwidth(), self.root.winfo_screenheight()
        # 高 DPI 缩放下内容会变高：窗口尽量高（留任务栏边距），页签区可滚动兜底
        # 宽度 700：装扮等长标签（眼镜（好朋友或⭐10））不再被截断；小屏幕夹取
        W = max(420, min(700, sw - 40))
        self.dashboard_w = W
        H = max(480, min(920, sh - 80))   # 高屏多显示，居中且不超工作区
        x, y = centered_position(W, H, sw, sh)   # 屏幕正中央
        win = tk.Toplevel(self.root)
        win.title("小叽面板")
        win.geometry(f"{W}x{H}+{x}+{y}")
        win.resizable(False, False)
        win.configure(bg=THEME["bg"])
        win.attributes("-topmost", self.topmost)
        try:
            win.iconbitmap(os.path.join(HERE, "chi.ico"))
        except Exception:
            pass
        win.protocol("WM_DELETE_WINDOW", self._close_dashboard)
        self.dashboard = win
        refs = self.dashboard_refs = {}

        # ---- 头部卡：头像 + 名字等级 + 经验条 + 货币心情 ----
        head = self._dash_card(win)
        head.pack(fill="x", padx=12, pady=(12, 8))
        try:
            base = self.bases[("idle", 1)]
            self.dashboard_thumb = base.subsample(max(1, base.height() // 76))
        except Exception:
            self.dashboard_thumb = None
        tk.Label(head, image=self.dashboard_thumb, bg=THEME["card"]).pack(
            side="left", padx=(10, 4), pady=6)
        info = tk.Frame(head, bg=THEME["card"])
        info.pack(side="left", fill="both", expand=True, padx=6, pady=8)
        refs["title"] = tk.Label(info, text="小叽", bg=THEME["card"],
                                 fg=THEME["title"], anchor="w",
                                 font=(THEME["font"], 16, "bold"))
        refs["title"].pack(fill="x")
        refs["subtitle"] = tk.Label(info, text="", bg=THEME["card"],
                                    fg=THEME["ink"], anchor="w",
                                    font=(THEME["font"], 10))
        refs["subtitle"].pack(fill="x", pady=(1, 4))
        xp_row = tk.Frame(info, bg=THEME["card"])
        xp_row.pack(fill="x")
        refs["xp_bar"] = tk.Canvas(xp_row, width=max(200, W - 320), height=16,
                                   bg=THEME["card"], highlightthickness=0)
        refs["xp_bar"].pack(side="left")
        refs["xp_text"] = tk.Label(xp_row, text="", bg=THEME["card"],
                                   fg=THEME["ink"], font=(THEME["font"], 9))
        refs["xp_text"].pack(side="left", padx=6)
        refs["chips"] = tk.Label(info, text="", bg=THEME["chip_bg"],
                                 fg=THEME["chip_fg"], anchor="w", padx=8, pady=3,
                                 font=(THEME["font"], 10, "bold"))
        refs["chips"].pack(fill="x", pady=(6, 0))

        # ---- 状态卡：五维条，打开期间每秒刷新 ----
        stats = self._dash_card(win)
        stats.pack(fill="x", padx=12, pady=(0, 8))
        refs["stat_rows"] = []
        for key, label, color, _dark in STAT_DEFS:
            row = tk.Frame(stats, bg=THEME["card"])
            row.pack(fill="x", padx=12, pady=1)
            tk.Label(row, text=label, bg=THEME["card"], fg=THEME["ink"],
                     width=10, anchor="w",
                     font=(THEME["font"], 10)).pack(side="left")
            bar = tk.Canvas(row, width=max(220, W - 240), height=16, bg=THEME["card"],
                            highlightthickness=0)
            bar.pack(side="left")
            val = tk.Label(row, text="", bg=THEME["card"], fg=THEME["ink"],
                           width=4, font=(THEME["font"], 10, "bold"))
            val.pack(side="left", padx=6)
            refs["stat_rows"].append((key, bar, val, color))

        # ---- 页签栏（自定义，不用 ttk）----
        tab_bar = tk.Frame(win, bg=THEME["bg"])
        tab_bar.pack(fill="x", padx=12)
        refs["tab_btns"] = {}
        for key, label in DASHBOARD_TABS:
            b = tk.Button(tab_bar, text=label, relief="flat", bd=0, cursor="hand2",
                          font=(THEME["font"], 11, "bold"), pady=7,
                          command=lambda k=key: self._switch_dashboard_tab(k))
            b.pack(side="left", expand=True, fill="x", padx=3)
            self._attach_tooltip(b, {
                "care": "养成：按饱腹/精力/清洁/心情/健康分类的照顾按钮，悬停看效果",
                "play": "一起玩：猜拳/扔球/躲猫猫/接爱心/跳舞派对/运势",
                "collect": "收集：商店/任务/日记/成就/图鉴/装扮",
                "settings": "设置：开关/大小/番茄钟/回锚点/退出",
            }.get(key, ""))
            refs["tab_btns"][key] = b
        # ---- v8.7.4 提示行：每一次点击的结果都写在这里（成功数值/
        # 拦截原因），就在眼前，不再只靠屏幕角落的桌宠气泡；提示带
        # action 时（如背包×0）点提示行直达商店 ----
        refs["notice"] = tk.Button(
            win, relief="flat", bd=0, highlightthickness=1,
            font=(THEME["font"], 10, "bold"), pady=6, padx=10,
            wraplength=W - 70, justify="center",
            command=self._notice_click)
        refs["notice"].pack(fill="x", padx=12, pady=(6, 0))
        # v8.7.6：悬停提示行暂停自动消失，移开继续计时
        refs["notice"].bind("<Enter>", self._notice_hover_enter)
        refs["notice"].bind("<Leave>", self._notice_hover_leave)
        self._paint_dashboard_notice()
        # ---- 页签内容区：canvas + 滚动条，内容再高也滚得到（高 DPI 防截断）----
        outer = tk.Frame(win, bg=THEME["bg"])
        outer.pack(fill="both", expand=True, padx=12, pady=(4, 12))
        canvas = tk.Canvas(outer, bg=THEME["bg"], highlightthickness=0, bd=0)
        scrollbar = tk.Scrollbar(
            outer, orient="vertical", command=canvas.yview, width=10,
            bd=0, relief="flat", highlightthickness=0,
            bg=THEME["scroll_bg"], troughcolor=THEME["scroll_trough"],
            activebackground=THEME["scroll_active"])
        canvas.configure(yscrollcommand=scrollbar.set)
        scrollbar.pack(side="right", fill="y")
        canvas.pack(side="left", fill="both", expand=True)
        inner = tk.Frame(canvas, bg=THEME["bg"])
        inner_id = canvas.create_window((0, 0), window=inner, anchor="nw")
        inner.bind("<Configure>", lambda e: canvas.configure(
            scrollregion=canvas.bbox("all")))
        canvas.bind("<Configure>", lambda e: canvas.itemconfigure(
            inner_id, width=e.width))
        refs["content"] = inner
        refs["content_canvas"] = canvas
        refs["content_scrollbar"] = scrollbar
        # 滚轮走全局路由 _global_wheel（悬停按钮上也能滚页签区）

        self._build_dashboard_tab()
        self._refresh_dashboard()
        self.dashboard_after = win.after(1000, self._dashboard_tick)

    def _close_dashboard(self):
        self._hide_tooltip()
        # 面板关掉时鼠标不可能还悬停在提示行上：若正暂停着，
        # 恢复计时，免得提示永远不消失（v8.7.6）
        if getattr(self, "_notice_hover", False):
            self._notice_hover_leave()
        if self.dashboard_after is not None and self.dashboard is not None:
            try:
                self.dashboard.after_cancel(self.dashboard_after)
            except Exception:
                pass
        self.dashboard_after = None
        if self.dashboard is not None:
            try:
                self.dashboard.destroy()
            except Exception:
                pass
        self.dashboard = None

    def _dashboard_tick(self):
        if self.dashboard is None:
            return
        try:
            if not self.dashboard.winfo_exists():
                self.dashboard = None
                return
        except Exception:
            self.dashboard = None
            return
        self._refresh_dashboard()
        self.dashboard_after = self.dashboard.after(1000, self._dashboard_tick)

    def _switch_dashboard_tab(self, key):
        self.dashboard_tab = key
        self._build_dashboard_tab(reset_scroll=True)
        self._refresh_dashboard()

    def _build_dashboard_tab(self, reset_scroll=False):
        self._hide_tooltip()   # 按钮要重建，旧说明先收掉防残留
        refs = self.dashboard_refs
        content = refs.get("content")
        if content is None:
            return
        canvas = refs.get("content_canvas")
        scroll_pos = 0.0
        if canvas is not None and not reset_scroll:
            try:
                scroll_pos = canvas.yview()[0]
            except Exception:
                scroll_pos = 0.0
        for child in content.winfo_children():
            child.destroy()
        for key, b in refs.get("tab_btns", {}).items():
            active = key == self.dashboard_tab
            b.configure(bg=THEME["tab_active_bg"] if active else THEME["tab_bg"],
                        fg=THEME["tab_active_fg"] if active else THEME["tab_fg"],
                        activebackground=THEME["accent_dark"] if active
                        else THEME["btn_hover"],
                        activeforeground=THEME["tab_active_fg"] if active
                        else THEME["btn_hover_fg"],
                        highlightthickness=1,
                        highlightbackground=THEME["btn_border"],
                        highlightcolor=THEME["btn_border"])
        tab = self.dashboard_tab
        s = self.save
        if tab == "care":
            # v8.7.2：按五维状态分类（标题色与状态条一致），按钮上
            # 直接写主效果，悬停约 0.5 秒看全部数值
            tk.Label(content, bg=THEME["bg"], fg=THEME["ink"],
                     font=(THEME["font"], 9), wraplength=self.dashboard_w - 60,
                     justify="left",
                     text="按状态分类好啦；鼠标停在按钮上不动约0.5秒，"
                          "能看到具体加多少、花多少。").pack(
                              fill="x", padx=2, pady=(4, 0))
            inv = s.get("inventory", {})
            owned = s.get("toys_owned", [])
            dim_ctx = {"hunger": self.hunger,
                       "cleanliness": self.cleanliness,
                       "inventory": inv, "toys_owned": owned,
                       "studying": bool(self.study_end),
                       "walking": bool(self.walk_tour or self.fetch
                                       or self.hide)}
            labels = {
                "sleep": ("💤 叫醒她" if self.sleeping
                          else "💤 让她睡觉（精力+30/小时）"),
                "bath": "🫧 洗澡（清洁回满）",
                "walk": "🚶 散步一圈（心情+14，散完回锚点）",
                "study": "📖 学习 10 分钟（学识+30，精力-10）",
            }
            for key, title, actions in care_groups():
                color = THEME["stat_title"].get(
                    key, STAT_TITLE_COLOR.get(key))
                self._dash_section(content, title, color=color)
                if key == "health":
                    tk.Label(content, bg=THEME["bg"], fg=THEME["ink"],
                             font=(THEME["font"], 9),
                             wraplength=self.dashboard_w - 60,
                             justify="left",
                             text="健康没有专属按钮：由饱腹30%+精力30%+"
                                  "清洁20%+心情20%派生（保底30），把上面"
                                  "四项照顾好，健康自然高。").pack(
                                      fill="x", padx=8, pady=(0, 2))
                    continue
                items = []
                for action in actions:
                    dim = care_dim(action, dim_ctx)
                    if action.startswith("feed:"):
                        k = action[5:]
                        item = FOOD_ITEMS[k]
                        if self.hunger >= 100:
                            suffix = " 饱腹已满"
                        elif item[1] == 0:
                            suffix = " 免费·点我喂"
                        elif inv.get(k, 0) <= 0:
                            suffix = " ×0·去商店买"
                        else:
                            suffix = f" ×{inv.get(k, 0)}·点我喂"
                        items.append((item[0] + f" 饱腹+{item[2]}" + suffix,
                                      action, False, dim))
                    elif action.startswith("toy:"):
                        k = action[4:]
                        item = TOY_ITEMS[k]
                        items.append((
                            (item[0] if k in owned else f"🔒 {item[0]}") +
                            f" 心情+{item[2] + 2}", action, False, dim))
                    else:
                        items.append((labels[action], action, False, dim))
                cols = 3 if key in ("hunger", "mood") and len(items) > 1 else 1
                if key == "mood":
                    self._dash_grid(content, items[:1], 1)
                    self._dash_grid(content, items[1:], 3)
                else:
                    self._dash_grid(content, items, cols)
        elif tab == "play":
            self._dash_section(content, "✊✌️🖐️ 猜拳")
            self._dash_grid(content, [
                (f"{RPS[k][1]} 出{RPS[k][0]}", f"rps:{k}")
                for k in ("rock", "scissors", "paper")], 3)
            self._dash_section(content, "🎮 一起玩")
            busy = bool(self.walk_tour or self.fetch or self.hide)
            self._dash_grid(content, [
                ("🎾 扔球（她去捡）", "fetch", False, busy),
                ("🙈 躲猫猫", "hide", False, busy),
                ("💗 接爱心小游戏", "heart_game"),
                ("💃 跳舞派对", "party"),
                ("🔮 今日运势", "fortune"),
                ("✨ 让她表演一个", "perform")], 2)
            tk.Label(content, bg=THEME["bg"], fg=THEME["ink"],
                     font=(THEME["font"], 10),
                     text=f"猜拳 {s.get('rps_w',0)} 胜 {s.get('rps_l',0)} 负 "
                          f"{s.get('rps_d',0)} 平 · 接爱心最高 "
                          f"{s.get('best_score',0)} · 摸头 {s.get('pats',0)} 次"
                     ).pack(pady=(12, 0))
        elif tab == "collect":
            self._dash_section(content, "🛍 收集与记录")
            self._dash_grid(content, [
                ("🛒 商店", "shop"), ("📋 每日任务", "quests"),
                ("📔 小叽的日记", "diary"), ("🏆 成就", "achievements"),
                ("🖼 收藏图鉴", "album"), ("📊 养成状态", "status")], 3)
            self._dash_section(content, "🎀 装扮（点一下戴/摘）")
            unlocked = s.get("unlocked_acc", ["bow"])
            items = []
            for k, (name, need_lv, cost) in ACCESSORIES.items():
                if k in unlocked or level_index(s["affection"]) >= need_lv:
                    label = ("✓ " if self.accessory == k else "") + name
                else:
                    label = f"🔒 {name}（{LEVELS[need_lv][1]}或⭐{cost}）"
                locked = not (k in unlocked
                              or level_index(s["affection"]) >= need_lv)
                items.append((label, f"acc:{k}", False, locked))
            self._dash_grid(content, items, 2)
            got = len(s.get("achievements", []))
            tk.Label(content, bg=THEME["bg"], fg=THEME["ink"],
                     font=(THEME["font"], 10),
                     text=f"成就 {got}/{len(ACHIEVEMENTS)} · 投喂 {s.get('feeds',0)} 次 · "
                          f"好感 {s['affection']}（{level_of(s['affection'])}）"
                     ).pack(pady=(12, 0))
        else:  # settings
            self._refresh_autostart()   # 开关状态以系统实测为准
            self._dash_section(content, "⚙ 设置开关")
            self._dash_grid(content, [
                (("✓ " if self.follow else "") + "跟随鼠标", "toggle_follow"),
                (("✓ " if self.sit_window else "") + "坐在活动窗口上", "toggle_sit"),
                (("✓ " if self.particles_on else "") + "季节粒子", "toggle_particles"),
                (("✓ " if getattr(self, "visible", True) else "") + "显示小叽",
                 "toggle_visible"),
                (("✓ " if self.topmost else "") + "置顶显示", "toggle_topmost"),
                (("✓ " if self.click_through else "") + "鼠标穿透（用托盘关闭）",
                 "toggle_click_through"),
                (("✓ " if self.entrance_animation else "") + "入场/退场动画",
                 "toggle_entrance"),
                (("✓ " if self.low_stat_reminders else "") + "状态低时提醒我",
                 "toggle_low_reminders"),
                (("✓ " if self.autostart_on else "")
                 + "🚀 开机自启动"
                 + ("（旧方式）" if self.autostart_state == "legacy"
                    else "（不支持）" if self.autostart_state
                    == "unsupported" else ""),
                 "toggle_autostart", False,
                 self.autostart_state == "unsupported")], 2)
            self._dash_section(content, "🎨 面板皮肤（点选立即换）")
            skin_grid = tk.Frame(content, bg=THEME["bg"])
            skin_grid.pack(fill="x")
            for c in range(3):
                skin_grid.columnconfigure(c, weight=1, uniform="skin")
            for i, key in enumerate(THEME_ORDER):
                th = THEMES[key]
                cur = key == getattr(self, "skin", DEFAULT_SKIN)
                b = tk.Button(
                    skin_grid, relief="flat", bd=0, cursor="hand2",
                    highlightthickness=2 if cur else 1,
                    highlightbackground=th["accent"],
                    highlightcolor=th["accent"],
                    bg=th["btn"], fg=th["btn_fg"],
                    activebackground=th["btn_hover"],
                    activeforeground=th["btn_hover_fg"],
                    font=(THEME["font"], 10, "bold" if cur else "normal"),
                    pady=8, padx=4,
                    text=("✓ " if cur else "● ") + THEME_NAMES[key],
                    command=lambda k=key: self._dashboard_dispatch(
                        f"skin:{k}"))
                b.grid(row=i // 3, column=i % 3, sticky="ew", padx=3, pady=3)
                self._attach_tooltip(
                    b, action_tooltip(f"skin:{key}", self._tooltip_ctx()))
            self._dash_section(content, f"📏 大小（当前 {self.height}）")
            self._dash_grid(content, [("➖ 变小", "size_down"),
                                      ("➕ 变大", "size_up")], 2)
            self._dash_section(content, "🍅 番茄钟")
            pomo_items = [("专注 25 分钟", "pomo:25:focus"),
                          ("专注 50 分钟", "pomo:50:focus"),
                          ("休息 5 分钟", "pomo:5:rest")]
            if self.pomodoro_end:
                left = max(0, int(self.pomodoro_end - time.time()))
                pomo_items.append((f"取消（剩 {left // 60}:{left % 60:02d}）",
                                   "pomo_cancel"))
            self._dash_grid(content, pomo_items, 2)
            self._dash_section(content, "🏠 位置")
            self._dash_grid(content, [("🏠 回到她的位置（锚点）", "home"),
                                      ("↩️ 重置到右下角", "home_reset"),
                                      ("托盘状态", "tray_status")], 2)
            quit_btn = self._dash_btn(content, "💤 让小叽回去睡觉（退出）",
                                      "quit", accent=True)
            quit_btn.pack(fill="x", padx=3, pady=(14, 0))
        if canvas is not None:
            try:
                content.update_idletasks()
                canvas.configure(scrollregion=canvas.bbox("all"))
                canvas.yview_moveto(0.0 if reset_scroll else scroll_pos)
            except Exception:
                pass

    def _refresh_dashboard(self, rebuild=False):
        win = self.dashboard
        if win is None:
            return
        try:
            if not win.winfo_exists():
                self.dashboard = None
                return
        except Exception:
            self.dashboard = None
            return
        refs = self.dashboard_refs
        s = self.save
        lv, into, need = level_from_xp(s.get("xp", 0))
        stage_name = stage_of(lv)[1]
        refs["title"].configure(text=f"小叽 · Lv.{lv}")
        refs["subtitle"].configure(
            text=f"「{stage_name}」阶段 · 好感 {s['affection']}"
                 f"（{level_of(s['affection'])}）")
        refs["chips"].configure(
            text=f"🪙 {s.get('coins', 0)}   ⭐ {s.get('stars', 0)}   "
                 f"{mood_emoji(self.mood)} 心情 {int(self.mood)}")
        self._dash_bar(refs["xp_bar"], 100 * into / need if need else 100,
                       THEME["accent"])
        refs["xp_text"].configure(text=f"{into}/{need}" if need else "MAX")
        values = {"hunger": self.hunger, "energy": self.energy,
                  "cleanliness": self.cleanliness, "mood": self.mood,
                  "health": health_of(self.hunger, self.energy,
                                      self.cleanliness, self.mood)}
        for key, bar, val, color in refs["stat_rows"]:
            self._dash_bar(bar, values[key], color)
            val.configure(text=str(int(values[key])))
        if rebuild:
            self._build_dashboard_tab()

    def set_skin(self, key):
        """v8.7.3 换皮肤：立即生效不用重启。THEME 原地切换后重建
        面板（保持当前页签）、关掉已打开的子窗口（下次打开就是新
        皮肤）、气泡按新皮肤重绘；选择持久化到存档。"""
        self.skin = apply_skin(key)
        self.persist()
        self._hide_tooltip()
        for title, win in list(self.windows.items()):
            try:
                win.destroy()
            except Exception:
                pass
        self.windows = {}
        self._scroll_windows = {}
        if self.dashboard is not None:
            tab = self.dashboard_tab
            self._close_dashboard()
            self.dashboard_tab = tab
            self.open_dashboard()
        if getattr(self, "bubble_shown", False) and \
                getattr(self, "_bubble_text", ""):
            try:
                self._draw_bubble(self._bubble_text)
                self._place_window()
            except Exception:
                pass
        self._notify(f"🎨 换上{THEME_NAMES[self.skin]}皮肤啦，已保存",
                     bubble_text=f"换上{THEME_NAMES[self.skin]}皮肤啦",
                     sec=3)

    def _dashboard_dispatch(self, action):
        """面板按钮统一入口（v8.7.5 异常兜底）：任何按钮抛异常
        都在提示行写出来，绝不静默消失。"""
        try:
            return self._dashboard_dispatch_inner(action)
        except Exception as exc:
            self._report_click_error(f"dashboard:{action}", exc)
            try:
                self._refresh_dashboard(rebuild=True)
            except Exception:
                pass
            return False

    def _dashboard_dispatch_inner(self, action):
        """面板按钮统一入口；每个 dashboard_actions() 都有处理。"""
        self._hide_tooltip()
        if self.exiting and action != "quit":
            self._notify("她正在挥手告别啦，马上就走", kind="warn")
            return True
        if action.startswith("skin:"):
            self.set_skin(action[5:])
            return True   # set_skin 已重建面板，不要再 refresh 旧面板
        elif action.startswith("feed:"):
            self.feed(action[5:])
        elif action.startswith("toy:"):
            self.use_toy(action[4:])
        elif action.startswith("acc:"):
            self.wear_accessory(action[4:])
        elif action.startswith("rps:"):
            self.play_rps(action[4:])
        elif action.startswith("pomo:"):
            _p, minutes, kind = action.split(":")
            self.start_pomodoro(int(minutes), kind)
        else:
            table = {
                "bath": self.bath, "sleep": self.toggle_sleep,
                "study": self.start_study, "walk": self.start_walk_tour,
                "fetch": self.start_fetch, "hide": self.start_hide,
                "heart_game": self.start_game, "party": self.start_party,
                "fortune": self.fortune, "perform": lambda: self.random_action(time.time()),
                "shop": self.open_shop, "quests": self.open_quests,
                "diary": self.open_diary, "achievements": self.open_achievements,
                "album": self.open_album, "status": self.open_status,
                "toggle_follow": self.toggle_follow,
                "toggle_sit": self.toggle_sit,
                "toggle_particles": self.toggle_particles,
                "toggle_visible": self.toggle_visible,
                "toggle_topmost": self.toggle_topmost,
                "toggle_click_through": self.toggle_click_through,
                "toggle_entrance": self.toggle_entrance,
                "toggle_low_reminders": self.toggle_low_reminders,
                "toggle_autostart": self.toggle_autostart,
                "size_down": lambda: self.resize(self.height - 20),
                "size_up": lambda: self.resize(self.height + 20),
                "pomo_cancel": self.cancel_pomodoro,
                "home": self.home, "home_reset": self.home_reset,
                "tray_status": lambda: self.say(self.tray.status),
                "quit": self.quit,
            }
            fn = table.get(action)
            if fn is None:
                self._notify(f"这个按钮（{action}）还没接好，告诉我一声",
                             kind="warn")
                return False
            fn()
        if action != "quit":
            self._refresh_dashboard(rebuild=True)
            try:
                self._sync_tray()
            except Exception:
                pass
        return True

    # ---------------- 菜单 ----------------
    def show_menu(self, e):
        if self.exiting:
            return
        m = tk.Menu(self.root, tearoff=0)
        m.add_command(label="🌸 打开面板", command=self.open_dashboard)
        lv, into, need = level_from_xp(self.save.get("xp", 0))
        m.add_command(label=f"Lv.{lv}「{stage_of(lv)[1]}」经验 {into}/{need if need else 'MAX'}"
                            f" · 🪙 {self.save.get('coins', 0)} · ⭐ {self.save.get('stars', 0)}"
                            f" · 心情 {mood_emoji(self.mood)}",
                      command=self.open_status)
        m.add_separator()
        care = tk.Menu(m, tearoff=0)
        care.add_command(label="📊 养成状态面板", command=self.open_status)
        feed = tk.Menu(care, tearoff=0)
        for key, item in FOOD_ITEMS.items():
            if item[1] == 0:
                feed.add_command(label=item[0], command=lambda k=key: self.feed(k))
            else:
                cnt = self.save.get("inventory", {}).get(key, 0)
                feed.add_command(label=f"{item[0]} ×{cnt}",
                                 command=lambda k=key: self.feed(k))
        care.add_cascade(label="🍽️ 喂食", menu=feed)
        care.add_command(label="🫧 洗澡", command=self.bath)
        care.add_command(label="💤 叫醒她" if self.sleeping else "💤 让她睡觉",
                         command=self.toggle_sleep)
        care.add_command(label="📖 学习 10 分钟" +
                         (f"（剩 {max(0,int(self.study_end-time.time()))//60} 分钟）"
                          if self.study_end else ""),
                         command=self.start_study)
        care.add_command(label="🚶 散步一圈", command=self.start_walk_tour)
        toys = tk.Menu(care, tearoff=0)
        for key, item in TOY_ITEMS.items():
            owned = key in self.save.get("toys_owned", [])
            toys.add_command(label=item[0] if owned else f"🔒 {item[0]}（商店买）",
                             command=lambda k=key: self.use_toy(k))
        care.add_cascade(label="🧸 玩具", menu=toys)
        care.add_separator()
        care.add_command(label="🛒 商店", command=self.open_shop)
        care.add_command(label="🌸 每日任务", command=self.open_quests)
        care.add_command(label="📔 小叽的日记", command=self.open_diary)
        care.add_command(label="📖 收藏图鉴", command=self.open_album)
        m.add_cascade(label="🌱 养成", menu=care)
        pomo = tk.Menu(m, tearoff=0)
        pomo.add_command(label="专注 25 分钟", command=lambda: self.start_pomodoro(25, "focus"))
        pomo.add_command(label="专注 50 分钟", command=lambda: self.start_pomodoro(50, "focus"))
        pomo.add_command(label="休息 5 分钟", command=lambda: self.start_pomodoro(5, "rest"))
        if self.pomodoro_end:
            left = max(0, int(self.pomodoro_end - time.time()))
            pomo.add_command(label=f"取消（剩 {left // 60}:{left % 60:02d}）",
                             command=self.cancel_pomodoro)
        m.add_cascade(label="番茄钟", menu=pomo)
        play = tk.Menu(m, tearoff=0)
        rps = tk.Menu(play, tearoff=0)
        for key in ("rock", "scissors", "paper"):
            rps.add_command(label=f"{RPS[key][1]} 出{RPS[key][0]}",
                            command=lambda k=key: self.play_rps(k))
        play.add_cascade(label="✊✌️🖐️ 猜拳", menu=rps)
        play.add_command(label="🎾 扔球（她去捡）", command=self.start_fetch)
        play.add_command(label="🙈 躲猫猫", command=self.start_hide)
        play.add_command(label="🎮 接爱心小游戏", command=self.start_game)
        play.add_command(label="💃 跳舞派对 30 秒", command=self.start_party)
        play.add_command(label="🔮 今日运势", command=self.fortune)
        m.add_cascade(label="一起玩", menu=play)
        acc = tk.Menu(m, tearoff=0)
        unlocked = self.save.get("unlocked_acc", ["bow"])
        for key, (name, need_lv, cost) in ACCESSORIES.items():
            if key in unlocked or level_index(self.save["affection"]) >= need_lv:
                label = ("✓ " if self.accessory == key else "") + name
            else:
                label = f"🔒 {name}（好感{LEVELS[need_lv][1]}或⭐{cost}）"
            acc.add_command(label=label, command=lambda k=key: self.wear_accessory(k))
        m.add_cascade(label="装扮", menu=acc)
        ach = tk.Menu(m, tearoff=0)
        got = self.save.get("achievements", [])
        for aid, name, desc, _cond in ACHIEVEMENTS:
            ach.add_command(label=("🏆 " if aid in got else "🔒 ") + f"{name}：{desc}",
                            command=lambda n=name, d=desc: self.say(f"{n}——{d}", 4))
        m.add_cascade(label=f"成就 {len(got)}/{len(ACHIEVEMENTS)}", menu=ach)
        m.add_command(label="让她表演一个", command=lambda: self.random_action(time.time()))
        m.add_separator()
        m.add_command(label=("✓ " if self.follow else "") + "跟随鼠标", command=self.toggle_follow)
        m.add_command(label=("✓ " if self.sit_window else "") + "坐在活动窗口上", command=self.toggle_sit)
        m.add_command(label=("✓ " if self.particles_on else "") + "季节粒子", command=self.toggle_particles)
        m.add_command(label=("✓ " if self.topmost else "") + "置顶显示", command=self.toggle_topmost)
        m.add_command(label=("✓ " if self.click_through else "") + "鼠标穿透（用托盘关闭）",
                      command=self.toggle_click_through)
        m.add_command(label=("✓ " if self.entrance_animation else "") + "入场/退场动画",
                      command=self.toggle_entrance)
        m.add_command(label=("✓ " if self.low_stat_reminders else "") + "状态低时提醒我",
                      command=self.toggle_low_reminders)
        self._refresh_autostart()
        m.add_command(label=("✓ " if self.autostart_on else "")
                      + "🚀 开机自启动"
                      + ("（旧方式）" if self.autostart_state == "legacy"
                         else ""),
                      command=self.toggle_autostart)
        skin_menu = tk.Menu(m, tearoff=0)
        for key in THEME_ORDER:
            skin_menu.add_command(
                label=("✓ " if getattr(self, "skin", DEFAULT_SKIN) == key
                       else "") + THEME_NAMES[key],
                command=lambda k=key: self.set_skin(k))
        m.add_cascade(label="🎨 面板皮肤", menu=skin_menu)
        size = tk.Menu(m, tearoff=0)
        for label, h in [("小", 130), ("中", 190), ("大", 260), ("特大", 340)]:
            size.add_command(label=label, command=lambda h=h: self.resize(h))
        m.add_cascade(label="大小", menu=size)
        m.add_command(label="🏠 回到她的位置（锚点）", command=self.home)
        m.add_command(label="↩️ 重置到右下角", command=self.home_reset)
        m.add_separator()
        m.add_command(label="托盘状态", command=lambda: self.say(self.tray.status))
        m.add_command(label="让小叽回去睡觉（退出）", command=self.quit)
        m.tk_popup(e.x_root, e.y_root)

    # ---------------- 托盘 ----------------
    def _sync_tray(self):
        lv = self.level()
        self.tray_state["tooltip"] = (f"小叽 Lv.{lv}「{stage_of(lv)[1]}」"
                                      f" 心情{mood_emoji(self.mood)}"
                                      f" 🪙{self.save.get('coins', 0)}")
        self.tray_state["checks"] = {"follow": self.follow,
                                     "sit_window": self.sit_window,
                                     "particles": self.particles_on,
                                     "topmost": self.topmost,
                                     "click_through": self.click_through,
                                     "entrance_animation":
                                         self.entrance_animation,
                                     "low_stat_reminders":
                                         self.low_stat_reminders,
                                     "autostart":
                                         getattr(self, "autostart_on",
                                                 False)}

    def toggle_visible(self):
        self.visible = not self.visible
        if self.visible:
            self.root.deiconify()
            self.root.attributes("-topmost", self.topmost)
            if self.click_through:   # 重新显示后确保穿透样式还在
                self.root.after_idle(lambda: self._apply_click_through(True))
        else:
            self.root.withdraw()

    def _tray_dispatch(self, action):
        try:
            return self._tray_dispatch_inner(action)
        except Exception as exc:
            return self._report_click_error(f"tray:{action}", exc)

    def _tray_dispatch_inner(self, action):
        if self.exiting and action != "quit":
            return True   # 退场中只接受再点一次退出（立即退出），其它忽略
        if action.startswith("skin:"):
            self.set_skin(action[5:])
            return True
        table = {
            "open_dashboard": self.open_dashboard,
            "toggle_visible": self.toggle_visible,
            "status": self.open_status, "shop": self.open_shop,
            "quests": self.open_quests, "diary": self.open_diary,
            "album": self.open_album,
            "rps_rock": lambda: self.play_rps("rock"),
            "rps_scissors": lambda: self.play_rps("scissors"),
            "rps_paper": lambda: self.play_rps("paper"),
            "fetch": self.start_fetch, "hide": self.start_hide,
            "heart_game": self.start_game, "party": self.start_party,
            "fortune": self.fortune,
            "feed_cake": lambda: self.feed("cake"),
            "feed_dango": lambda: self.feed("dango"),
            "feed_tea": lambda: self.feed("tea"),
            "bath": self.bath, "sleep": self.toggle_sleep,
            "study": self.start_study, "walk": self.start_walk_tour,
            "check:follow": self.toggle_follow,
            "check:sit_window": self.toggle_sit,
            "check:particles": self.toggle_particles,
            "check:topmost": self.toggle_topmost,
            "check:click_through": self.toggle_click_through,
            "check:entrance_animation": self.toggle_entrance,
            "check:low_stat_reminders": self.toggle_low_reminders,
            "check:autostart": self.toggle_autostart,
            "quit": self.quit,
        }
        fn = table.get(action)
        if fn:
            if action not in ("toggle_visible", "quit", "open_dashboard") and not self.visible:
                self.toggle_visible()
            fn()
            self._sync_tray()
        return fn is not None

    def _poll_tray(self):
        try:
            while True:
                action = self.tray_queue.get_nowait()
                if action == "__tray_failed__":
                    self.say("托盘图标创建失败，看 tray_debug.log")
                else:
                    self._tray_dispatch(action)
        except queue.Empty:
            pass

    def quit(self):
        """退出入口（托盘/面板/右键菜单/关窗口都走这里）。
        开着入场/退场动画且她可见时先播退场动画再真正退出；
        退场中再点一次退出 = 立即退出（强制路径，绝不卡死）；
        她被隐藏或动画关掉时直接退出，和旧版一样。"""
        if self._quit_done:
            return
        if self.exiting:
            self._finish_quit()
            return
        if self.entrance_animation and getattr(self, "visible", True):
            self._start_exit()
        else:
            self._finish_quit()

    # ---------------- 活动 ----------------
    def random_action(self, now):
        if self.sleeping:
            self.set_state("sleep")
            self.next_action = now + 10
            return
        if self.energy < 25:
            pool = ["sleep", "lie", "sit", "tea", "sleep", "lie"]
        elif self.hunger < 25:
            pool = ["eat", "tea", "sit", "eat", "think"]
        elif self.mood >= 70:
            pool = ["dance", "cheer", "heart", "wave", "wander", "dance",
                    "cheer", "eat", "tea", "shy"]
        elif self.mood < 40:
            pool = ["sit", "lie", "sleep", "tea", "read", "sit", "stretch", "wander"]
        else:
            pool = ["wander", "dance", "read", "eat", "stretch", "sit",
                    "heart", "wave", "think", "cheer", "tea", "shy"]
        tr = self.save.get("traits", {})
        if tr.get("lively", 50) > 65:
            pool += ["dance", "cheer", "wander"]
        if tr.get("quiet", 50) > 65:
            pool += ["read", "think", "tea"]
        if tr.get("foodie", 50) > 65:
            pool += ["eat", "eat"]
        act = random.choice(pool)
        self.next_action = now + random.uniform(7, 12) if self.mood >= 70 \
            else now + random.uniform(10, 18)
        if act == "wander" and not self.sit_window:
            sw = self.root.winfo_screenwidth()
            hx, hy = self._anchor()
            # 闲逛是“出去溜达一圈再回锚点”，不是越走越远
            self.wander = {"tx": max(0, min(sw - self.w,
                                            hx + random.randint(-420, 420))),
                           "ty": self.floor, "phase": "out",
                           "pause_until": 0, "arrive_state": "idle"}
        else:
            dur = {"read": 8, "eat": 5, "sit": 6, "dance": 4, "think": 6,
                   "tea": 5, "lie": 7, "sleep": 7}.get(act, 2.4)
            self.set_state(act, dur)
            if act in ACT_PHRASES:
                self.say(ACT_PHRASES[act])
            if act == "heart":
                self.hearts()

    def check_pomodoro(self, now):
        if self.pomodoro_end and now >= self.pomodoro_end:
            kind, self.pomodoro_end = self.pomodoro_kind, None
            if kind == "focus":
                self.save["pomodoros"] += 1
                self.set_state("cheer", 3)
                self.say("专注完成！太棒啦，休息一下吧", 6)
                self.hearts(12)
                self.bump_mood(10)
                self.track("pomodoro")
                self.shift_trait("quiet", 1.5)
                self.add_coins(40)
                self.gain_skill("scholar", 25)
                self.gain_xp(50)
                self.add_affection(5)
                self.add_stars(3)
                self.check_achievements()
            else:
                self.energy = min(100, self.energy + 10)
                self.set_state("wave", 2)
                self.say("休息结束，继续加油！", 5)
            self.beep(880, 200)
            self.beep(1174, 300)
            self.persist()

    # ---------------- 坐在窗口上 ----------------
    def foreground_rect(self):
        try:
            hwnd = ctypes.windll.user32.GetForegroundWindow()
            if not hwnd:
                return None
            # 跳过自己的窗口和桌面/任务栏类
            if hwnd == self.root.winfo_id():
                return None
            buf = ctypes.create_unicode_buffer(64)
            ctypes.windll.user32.GetClassNameW(hwnd, buf, 64)
            if buf.value in ("Progman", "WorkerW", "Shell_TrayWnd", "Shell_SecondaryTrayWnd"):
                return None
            rect = wintypes.RECT()
            if not ctypes.windll.user32.GetWindowRect(hwnd, ctypes.byref(rect)):
                return None
            if rect.right - rect.left < 200 or rect.bottom - rect.top < 100:
                return None
            r = (rect.left, rect.top, rect.right, rect.bottom)
            sw, sh = self.root.winfo_screenwidth(), self.root.winfo_screenheight()
            if not valid_window_rect(r, sw, sh):
                return None
            return r
        except Exception:
            return None

    # ---------------- 季节粒子 ----------------
    def update_ambient(self, f=1.0):
        if not self.particles_on:
            return
        month = time.localtime().tm_mon
        if month in (12, 1, 2):
            char, colors = "❄", ["#bcd8ff", "#e3f0ff", "#ffffff"]
        elif month in (3, 4, 5):
            char, colors = "✿", ["#ffb7d5", "#ffd3e6", "#fff0f6"]
        elif month in (9, 10, 11):
            char, colors = "🍂", ["#e8a04c", "#d97b36", "#c95d2b"]
        else:
            char, colors = "✦", ["#ffe28a", "#fff3c4", "#ffd166"]
        if len(self.ambient) < 14 and random.random() < 0.25 * f:
            self.ambient.append([random.uniform(-20, self.w + 20), -10,
                                 random.uniform(-0.4, 0.4), random.uniform(0.5, 1.1),
                                 char, random.choice(colors)])
        alive = []
        for p in self.ambient:
            p[0] += (p[2] + math.sin(time.time() * 2 + p[1] * 0.05) * 0.4) * f
            p[1] += p[3] * f
            if p[1] < self.h + 16:
                alive.append(p)
        self.ambient = alive

    # ---------------- 主循环 ----------------
    def tick(self):
        """v8.7.8 主循环自愈包装：以前 tick 在末尾才重排下一帧，
        中途抛异常（如扔球 float*dict）后 root.after 永不执行，
        主循环停摆、忙碌状态卡住、扔球/躲猫猫一直灰显。
        现在：异常时清掉活动状态机（她恢复可玩）、提示行+日志
        报告（10 秒内只报一次防刷屏），finally 必重排下一帧，
        主循环永不停摆。"""
        try:
            self._tick_once()
        except Exception as exc:
            self.fetch = None
            self.falling = False
            self.fall_dx = 0
            self.hide = None
            self.walk_tour = None
            self.wander = None
            self.game = None
            self.party_end = 0
            now = time.time()
            if now - getattr(self, "_last_tick_error", 0) > 10:
                self._last_tick_error = now
                try:
                    self._report_click_error("tick", exc)
                except Exception:
                    pass
                try:
                    self._refresh_dashboard(rebuild=True)
                except Exception:
                    pass
        finally:
            if not getattr(self, "_quit_done", False):
                try:
                    self.root.after(16, self.tick)   # 60fps
                except Exception:
                    pass

    def _tick_once(self):
        now = time.time()
        dt = min(0.1, max(0.001, now - self.last_tick))   # 60fps delta-time
        self.last_tick = now
        f = dt / 0.033                                    # 帧因子（33ms 基准=1）
        mx, my = self.root.winfo_pointerxy()
        if (mx, my) != self.last_mouse:
            self.last_mouse = (mx, my)
            self.mouse_still = now
        cx, cy = self.x + self.w / 2, self.y + self.h / 3
        dx, dy = mx - cx, my - cy
        dist = max(1.0, math.hypot(dx, dy))
        walking_activity = bool(self.walk_tour or self.fetch or self.wander
                                or (self.follow and dist > 150))
        if not self.entrance and not self.exiting and not walking_activity:
            # 入场/退场/走动中朝向由移动方向定，不被鼠标朝向抢
            if dx > 30 and self.facing < 0:
                self.facing = 1
            elif dx < -30 and self.facing > 0:
                self.facing = -1

        self._poll_tray()
        if self._quit_done:
            return   # 托盘点了退出且已真正退出：窗口已销毁，别再碰它
        # v8.7：入场/退场动画推进；进行中跳过其它移动逻辑（散步/跟随/
        # 坐窗口/随机活动都不跟动画抢位置），托盘和面板照常可用
        animating = self.update_exit(now) or self.update_entrance(now)
        if self._quit_done:
            return   # 退场播完已退出
        if not self.exiting:
            self.check_pomodoro(now)
            self.check_study(now)
        self._show_bubble(now)
        self.check_low_stats(now)
        # ---- 养成状态衰减（只在运行时，小时级，很温和；离线不惩罚）----
        hrs = dt / 3600.0
        self.hunger = max(0.0, self.hunger - 4 * hrs)
        self.cleanliness = max(0.0, self.cleanliness - 2 * hrs)
        if self.sleeping:
            self.energy = min(100.0, self.energy + 30 * hrs)
            if self.state != "sleep" and not self.drag and not animating:
                self.state = "sleep"
        else:
            self.energy = max(0.0, self.energy - 3 * hrs)
        self.mood = max(0.0, self.mood - 1.5 * hrs)
        if self.cleanliness < 30 and random.random() < dt * 0.15:
            self.particles.append([self.w / 2 + random.randint(-30, 30), self.h * 0.5,
                                   -0.4, 1.2, "·", "#b8a88a"])   # 灰尘小点
        if now >= self.next_event and not animating:
            self.random_event(now)
        if now >= self.next_autosave:
            self.next_autosave = now + 60
            self.ensure_day()
            self.persist()
            self._sync_tray()
        if self.walk_tour and not self.drag and not animating:
            self.update_walk_tour(now, f)
        if self.fetch and not self.drag and not animating:
            self.update_fetch(now, f)
        if self.hide and not animating:
            if now >= self.hide["end"]:
                self.hide = None
                self.x, self.y = clamp_anchor(self.x, self.y, self.w,
                                              self.h, self._screen_bounds())
                self._last_xy = (self.x, self.y)
                hx, hy = self._anchor()
                self.wander = {"tx": hx, "ty": hy, "phase": "return",
                               "pause_until": 0, "arrive_state": "wave"}
                self.state = "walk1"
                self.state_until = 0
                self.say("嘿嘿，你没找到我~我走回去啦", 4)
            elif now >= self.hide["next_hint"]:
                self.hide["next_hint"] = now + 6
                d = math.hypot(mx - (self.x + self.w / 2), my - (self.y + self.h / 2))
                hint = "好热好热！🔥" if d < 220 else "热起来了" if d < 450 else \
                    "温温的" if d < 750 else "有点冷" if d < 1100 else "好冷好冷❄"
                self.say(hint, 2.5)
        if self.party_end and not animating:
            if now >= self.party_end:
                self.party_end = 0
                self.set_state("cheer", 2.2)
                self.say("派对结束！好开心~", 3.5)
            elif now >= self.party_next:
                self.party_next = now + 0.38
                self.set_state(random.choice(["dance", "cheer", "wave", "heart", "dance"]), 0.4)
                self.notes(3)
                if random.random() < 0.4:
                    self.jump_t = now

        # 坐在窗口上：贴顶边（目标夹在屏幕内；无有效窗口时停在上一个好位置，绝不飞出屏幕）
        if self.sit_window and not animating:
            self.falling = False
            self.vy = 0
            if not self.drag and not self.game and not self.fetch and not self.hide:
                sw, sh = self.root.winfo_screenwidth(), self.root.winfo_screenheight()
                rect = self.foreground_rect()
                if rect:
                    self.seat_xy = seat_target(rect, self.x, self.w, self.h, sw, sh)
                    if self.state in ("idle", "swayl", "swayr"):
                        self.state = "sit"
                if self.seat_xy is None:
                    self.seat_xy = (self.x, self.y)
                tx, ty = self.seat_xy
                # 平滑滑过去，每帧限速，避免瞬移/冲出屏幕
                step_x = max(-28.0 * f, min(28.0 * f, (tx - self.x) * min(1.0, 0.22 * f)))
                step_y = max(-28.0 * f, min(28.0 * f, (ty - self.y) * min(1.0, 0.22 * f)))
                self.x = max(0, min(self.x + step_x, max(0, sw - self.w)))
                self.y = max(0, min(self.y + step_y, max(0, sh - self.h)))
                # 坐稳后座位即锚点（只改内存，自动存档/退出时落盘，
                # 窗口被拖着走时不会每帧写文件）
                if math.hypot(tx - self.x, ty - self.y) < 6 and \
                        math.hypot(self.home_x - tx, self.home_y - ty) > 12:
                    self._set_anchor(tx, ty, persist=False)

        if self.falling and not animating:
            # v8.7.10 再缓一点：先悬停/飘一下，再低加速度缓降
            elapsed_fall = now - self.fall_start
            self.vy, dy_fall = fall_step(
                self.vy, f, self.fall_dist, elapsed_fall)
            self.y += dy_fall
            if self.fall_dist > 60:
                self.state = fall_pose(elapsed_fall)
                self.state_until = 0
                self.fall_dx = fall_sway(elapsed_fall, self.h)
            if self.y >= self.floor:
                self.y = self.floor
                self.falling = False
                self.fall_dx = 0
                self.land_t = now       # 压扁回弹计时
                self._set_anchor(self.x, self.floor, persist=False)
                self.set_state("sit", 1.2)
                # 落地小尘土/星星（复用粒子系统）
                for _ in range(7 if self.fall_dist > 260 else 4):
                    self.particles.append(
                        [self.w / 2 + random.randint(-34, 34), self.h - 6,
                         random.uniform(-0.7, -0.25), random.uniform(0.6, 1.6),
                         random.choice("✦·"), "#d8c9a3"])
                self.say("啪！坐稳啦" if self.fall_dist > 420 else "哎哟！")
        elif self.state_until and now > self.state_until and not animating:
            self.set_state("idle")

        # 接爱心游戏
        if self.game and not animating:
            g = self.game
            if now > g["next_spawn"]:
                # 爱心用屏幕坐标，拖动小叽去接
                g["hearts"].append([self.x + random.uniform(-260, self.w + 260),
                                    self.y - random.uniform(60, 160),
                                    random.uniform(2.2, 3.6)])
                g["next_spawn"] = now + random.uniform(0.5, 0.9)
            alive = []
            for hx, hy, vy in g["hearts"]:
                hy += vy * f
                caught = (self.y + self.h * 0.2 < hy < self.y + self.h * 0.8 and
                          abs(hx - (self.x + self.w / 2)) < self.w * 0.5)
                if caught:
                    g["score"] += 1
                    self.hearts(2)
                elif hy < self.floor + self.h:
                    alive.append([hx, hy, vy])
            g["hearts"] = alive
            if now >= g["end"]:
                self.end_game()

        # 闲逛/走回锚点：独立于待机状态推进（旧版在 idle 分支里，
        # 一设 walk 姿势就不再 idle，闲逛只走一步就卡住）
        if self.wander and not animating and not self.drag and not self.game \
                and not self.fetch and not self.hide and not self.party_end \
                and not self.sleeping and not self.study_end \
                and not (self.pomodoro_end and self.pomodoro_kind == "focus"):
            wd = self.wander
            if isinstance(wd, tuple):      # 兼容旧格式（不应出现）
                wd = self.wander = {"tx": wd[0], "ty": wd[1], "phase": "out",
                                    "pause_until": 0, "arrive_state": "idle"}
            if now < wd.get("pause_until", 0):
                if self.state in WALK_POSES:
                    self.set_state("sit", 0.4)
            else:
                ddx, ddy = wd["tx"] - self.x, wd["ty"] - self.y
                dd = math.hypot(ddx, ddy)
                if dd < 6:
                    if wd["phase"] == "out":
                        # 溜达到地方，坐一会儿再回锚点
                        hx, hy = self._anchor()
                        wd.update(tx=hx, ty=hy, phase="return",
                                  pause_until=now + random.uniform(1.0, 2.0))
                        self.set_state("sit", 1.6)
                    else:
                        arrive = wd.get("arrive_state", "idle")
                        self.wander = None
                        self.x, self.y = self._anchor()
                        self.next_action = now + random.uniform(7, 14)
                        self.set_state(arrive, 1.8 if arrive != "idle" else 0)
                else:
                    if abs(ddx) > 2:
                        self.facing = 1 if ddx > 0 else -1
                    step = 1.8 * f
                    self.x += ddx / dd * step
                    self.y += ddy / dd * step * 0.7
                    self.state = "walk1"
                    self.state_until = 0

        idle_like = self.state in ("idle", "swayl", "swayr")
        if idle_like and not animating and not self.drag and not self.game and not self.fetch and not self.hide and not self.party_end and not self.wander:
            if self.sleeping:
                self.state = "sleep"
            elif self.study_end:
                self.state = "read" if int(now / 6) % 2 == 0 else "think"
            elif self.pomodoro_end and self.pomodoro_kind == "focus":
                self.state = "think" if int(now / 6) % 2 == 0 else "read"
            elif now - self.mouse_still > 90 and not self.sit_window:
                self.set_state("lie")
                self.say("Zzz...", 6)
            elif now > self.next_blink:
                self.set_state("blink", 0.16)
                self.next_blink = now + random.uniform(2.2, 4.8)
            elif self.wander:
                pass   # 闲逛移动在上面独立推进，这里不抢状态
            elif now > self.next_action:
                self.random_action(now)
            elif dist < 120 and not self.sit_window:
                self.set_state("wave", 1.6)
            elif not self.sit_window:
                self.state = ("idle", "swayl", "idle", "swayr")[int(now / 0.65) % 4]

        if self.state == "lie" and not animating and not self.sleeping and now - self.mouse_still < 1:
            self.set_state("stretch", 1.8)
            self.say("你回来啦！")

        if self.follow and not animating and not self.drag and not self.falling and not self.sit_window and not self.fetch and not self.hide \
                and dist > 150:
            self.wander = None
            step = min(3.4, dist / 55) * f
            # 缓动：越近越慢
            self.x += dx / dist * step
            self.y += dy / dist * step * 0.7
            self.state = "walk1"   # 帧/起伏由走路动画统一推进
            self.state_until = 0

        if now > self.next_phrase and not animating and not self.sleeping and self.state != "lie" and not self.game and not self.hide:
            pool = PHRASES[self.daypart()] + PHRASES["any"] + (PHRASES["happy"] if self.mood >= 70 else PHRASES["low"] if self.mood < 40 else [])
            self.say(random.choice(pool))
            self.next_phrase = now + random.uniform(45, 100)

        # ---- v8.7.2 走路动画：按本帧实际移动距离推进 ----
        # 散步/入场/扔球/闲逛/跟随/躲猫猫回程全走这一套：交替两帧 +
        # 身体起伏 + 左右摆动，步频随速度；停下平滑衰减并切回站姿。
        moved = math.hypot(self.x - self._last_xy[0],
                           self.y - self._last_xy[1])
        if self.state in WALK_POSES and moved > 0.05 and not self.drag:
            self.walk_phase += moved
            pose, self.walk_dx, self.walk_dy = walk_frame(
                self.walk_phase, self.facing, self.h)
            self.state = pose
            self.state_until = 0
        else:
            self.walk_dx = int(self.walk_dx * 0.6)
            self.walk_dy = int(self.walk_dy * 0.6)
            if self.state in WALK_POSES and not self.drag \
                    and not animating:
                self.set_state("idle")   # 停下平滑切回站姿
        self._last_xy = (self.x, self.y)
        is_walking = self.state in WALK_POSES

        # 探向鼠标 + 呼吸/跳舞起伏 + 跳跃（走路时不探向，免得和步态打架）
        amt = 0.0 if is_walking else min(10.0, 3000.0 / dist)
        lean_a = min(1.0, 0.15 * f)
        self.lean_x += (dx / dist * amt - self.lean_x) * lean_a
        self.lean_y += (dy / dist * amt * 0.6 - self.lean_y) * lean_a
        speed = 1.1 if self.state == "lie" else 6.0 if self.state == "dance" else 2.2
        bob = int(math.sin(now * speed) * (4 if self.state == "dance" else 2))
        jy = 0
        if self.jump_t:
            t = (now - self.jump_t) / 0.5
            if t >= 1:
                self.jump_t = None
            else:
                jy = -int(math.sin(t * math.pi) * 36)

        self.update_ambient(f)
        c = self.canvas
        c.delete("all")
        lift = max(0, -jy) + (self.floor - self.y if self.falling else 0)
        # v8.7 退场变小：用预生成缩放图居中、脚底对齐绘制，影子跟着缩；
        # 变小时不画装扮（坐标按全尺寸算的，画了会飘在头上）
        exit_img = None
        if self.exiting and self.exit_scale < 1.0:
            exit_img = self.exit_imgs.get(
                (self.state, self.facing, exit_scale_index(self.exit_scale)))
        swd = max(20, self.w * 0.55 - lift * 0.25)
        if is_walking:
            swd *= 1.0 + self.walk_dy * 0.012   # 身体抬起时影子略缩
        if exit_img is not None:
            swd *= self.exit_scale
        if not self.sit_window:
            c.create_oval(15 + self.w / 2 - swd / 2, self.h + 2,
                          15 + self.w / 2 + swd / 2, self.h + 11,
                          fill="#cccccc", outline="")
        if exit_img is not None:
            # 退场变小也走同一锚点：中心+地面线不变，向脚底缩
            ex, ey = pose_draw_xy(self.state, self.facing,
                                  exit_img.height(), self.w, self.h)
            c.create_image(ex, ey, anchor="nw", image=exit_img)
        else:
            # v8.7.9 落地压扁：0.28 秒内用压扁图（向脚底压），
            # 之后自动恢复 sit 原图，回弹感靠压扁量正弦收尾
            squash = land_squash(now - self.land_t) if self.land_t else 0.0
            if squash > 0.25 and self.state == "sit" and not self.falling:
                img = self.land_imgs[self.facing]
            else:
                img = self.imgs[(self.state, self.facing)]
            px, py = pose_draw_xy(self.state, self.facing,
                                  img.height(), self.w, self.h)
            # 走路起伏/摆动是绘制偏移：地面线基准和窗口位置都不动
            px += self.walk_dx + (self.fall_dx if self.falling else 0)
            py += self.walk_dy
            c.create_image(px, py, anchor="nw", image=img)
            self.draw_accessory(c, dx=px - 15, dy=py)
        if self.fetch:
            bx, by = self.fetch["ball"]
            c.create_oval(bx - self.x - 11, by - self.y - 11,
                          bx - self.x + 11, by - self.y + 11,
                          fill="#c6e265", outline="#8aa63d", width=2)
            c.create_arc(bx - self.x - 11, by - self.y - 11,
                         bx - self.x + 11, by - self.y + 11,
                         start=60, extent=120, style="arc", outline="#ffffff", width=2)
        for p in self.ambient:
            c.create_text(p[0], p[1], text=p[4], fill=p[5],
                          font=("Microsoft YaHei", 11))
        alive = []
        for p in self.particles:
            p[1] += p[2] * f
            p[3] -= dt
            if p[3] > 0:
                alive.append(p)
                c.create_text(15 + p[0], p[1], text=p[4], fill=p[5],
                              font=("Microsoft YaHei", 13, "bold"))
        self.particles = alive
        if self.game:
            for hx, hy, _vy in self.game["hearts"]:
                c.create_text(hx - self.x, hy - self.y, text="♥", fill="#ff4d7e",
                              font=("Microsoft YaHei", 16, "bold"))
            left = max(0, int(self.game["end"] - now))
            c.create_text(self.w / 2 + 15, 12, text=f"♥ {self.game['score']} · {left}s",
                          fill="#ff4d7e", font=("Microsoft YaHei", 12, "bold"))
        if self.pomodoro_end:
            left = max(0, int(self.pomodoro_end - now))
            c.create_text(self.w / 2 + 15, 12,
                          text=f"🍅 {left // 60}:{left % 60:02d}",
                          fill="#e8590c", font=("Microsoft YaHei", 11, "bold"))
        if self.study_end:
            left = max(0, int(self.study_end - now))
            c.create_text(self.w / 2 + 15, 12,
                          text=f"📖 {left // 60}:{left % 60:02d}",
                          fill="#1971c2", font=("Microsoft YaHei", 11, "bold"))
        if self.sleeping:
            c.create_text(self.w / 2 + 15, 14, text="💤",
                          fill="#748ffc", font=("Microsoft YaHei", 13, "bold"))

        self._bob, self._jy = bob, jy
        self._place_window()
        # 下一帧由 tick() 包装的 finally 重排（异常也不停摆）


_mutex_handle = None
def _single_instance():
    """命名互斥体防双开（两个小叽会让托盘/存档都乱）。已有一个在跑返回 False。"""
    global _mutex_handle
    try:
        kernel32 = ctypes.WinDLL("kernel32", use_last_error=True)
        kernel32.CreateMutexW.argtypes = [ctypes.c_void_p, wintypes.BOOL, wintypes.LPCWSTR]
        kernel32.CreateMutexW.restype = ctypes.c_void_p
        ctypes.set_last_error(0)
        _mutex_handle = kernel32.CreateMutexW(None, False,
                                              "ChiDesktopPetStandaloneMutex")
        return ctypes.get_last_error() != 183   # ERROR_ALREADY_EXISTS
    except Exception:
        return True

if __name__ == "__main__":
    if not _single_instance():
        sys.exit(0)
    root = tk.Tk()
    root.title("小叽")
    Pet(root)
    root.mainloop()
