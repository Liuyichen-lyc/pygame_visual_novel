import os
os.environ["SDL_IME_SHOW_UI"] = "1"
import pygame
import sys
import json

#os.environ['SDL_VIDEO_WINDOW_POS'] = 'center'

# 转场效果函数
def fade_out(screen, speed=4):
    fade_surface = pygame.Surface(screen.get_size())
    fade_surface.fill((0, 0, 0))
    for alpha in range(0, 255, speed):
        fade_surface.set_alpha(alpha)
        screen.blit(fade_surface, (0, 0))
        pygame.display.flip()
        pygame.time.delay(15)

def fade_in(screen, bg, speed=4):
    fade_surface = pygame.Surface(screen.get_size())
    fade_surface.fill((0, 0, 0))
    for alpha in range(255, 0, -speed):
        screen.blit(bg, (0, 0))
        fade_surface.set_alpha(alpha)
        screen.blit(fade_surface, (0, 0))
        pygame.display.flip()
        pygame.time.delay(15)

def get_resource_path(relative_path):
    """获取资源的绝对路径，兼容开发环境和打包后环境"""
    if hasattr(sys, '_MEIPASS'):
        # 打包后运行：_MEIPASS是PyInstaller的临时运行目录
        base_path = sys._MEIPASS
    else:
        # 开发环境运行：用当前文件的目录
        base_path = os.path.abspath(".")
    return os.path.join(base_path, relative_path)

# ---------------------- 初始化配置（可调整初始窗口尺寸） ----------------------
pygame.init()
pygame.mixer.init()


try:
    icon_path = get_resource_path("game_icon.png")
    icon = pygame.image.load(icon_path)
    pygame.display.set_icon(icon)
except:
    print("⚠️ 未找到游戏图标，使用默认图标")

# 自定义初始窗口尺寸（想改初始大小只改这两个值）
SCREEN_WIDTH = 1080
SCREEN_HEIGHT = 720

# 创建可调整大小的有边框窗口（核心：pygame.RESIZABLE）
screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT), pygame.RESIZABLE)
pygame.display.set_caption("铁道学园")
clock = pygame.time.Clock()
FPS = 60

# 颜色定义
WHITE = (255, 255, 255)
BLACK = (0, 0, 0)
BROWN = (139, 69, 19)  # 对话框背景色
RED = (255, 0, 0)  # 缺省立绘填充色
TEXT_COLOR = (255, 255, 255)  # 文字颜色
BUTTON_COLOR = (70, 130, 180)  # 按钮底色
BUTTON_HOVER = (100, 149, 237)  # 按钮悬浮色
HINT_COLOR = (200, 200, 200)  # 浅灰色提示文字
ARROW_NORMAL = (200, 200, 200)  # 箭头常态色
ARROW_LIGHT = (255, 255, 0)  # 箭头高亮色（黄色发亮）

# 菜单BGM配置（固定）
MENU_BGM_PATH = get_resource_path("assets/bgm/menu_theme.mp3")  # TODO: 替换为你的菜单BGM路径
MENU_BGM_VOLUME = 0.4

# 设置界面样式配置
SETTINGS_BUTTON_SIZE = 80
SLIDER_WIDTH = 200
SLIDER_HEIGHT = 15
SLIDER_HANDLE_SIZE = 25
SETTINGS_ICON_PATH = get_resource_path("assets/icons/setting.png")  # TODO: 替换为你的设置图标路径（若无则用默认圆形）

# 按钮基础样式配置（恢复背景按钮）
BUTTON_COLOR = (70, 130, 180)       # 按钮默认底色（钢蓝色）
BUTTON_HOVER = (100, 149, 237)      # 悬浮底色（浅钢蓝）
BUTTON_BORDER_COLOR = (255, 255, 255) # 边框颜色（白色）
BUTTON_BORDER_WIDTH = 2             # 边框宽度
BUTTON_RADIUS = 10                  # 圆角半径

# 章节目录样式配置（新增）
CHAPTER_BUTTON_WIDTH_RATIO = 0.35  # 按钮宽度 = 窗口宽度的35% 【新增这行】
CHAPTER_BUTTON_HEIGHT_RATIO = 0.09
CHAPTER_BUTTON_MARGIN = 20
CHAPTER_TITLE_FONT_SIZE = 60
CHAPTER_BUTTON_FONT_SIZE = 30

MAX_BUTTONS_PER_COL = 8  # 每列最多5个按钮（可保留）
COLUMN_MARGIN_RATIO = 0.05  # 列间距 = 窗口宽度的5%（替代固定50像素）
START_X_RATIO = 0.09       # 第一列起始X = 窗口宽度的9%（替代固定100像素）
START_Y_RATIO = 0.28       # 第一行起始Y = 窗口高度的28%（替代固定200像素）
CHAPTER_BUTTON_HEIGHT = 60  # 高度可固定，也可设为比例（比如0.08）

CHAPTER_BG_PATH = get_resource_path("assets/bg/chapter_bg.jpg")
CHAPTER_BG_COLOR = (30, 30, 60)  # 目录背景兜底纯色（深蓝色）

MENU_BG_RAW_PATH = get_resource_path("assets/bg/menu_bg.jpg")
STORY_BG_RAW_PATH = get_resource_path("assets/bg/bg1.jpg")
MAIN_MENU_BG_RAW_PATH = get_resource_path("assets/bg/main_menu_bg.png")
BACK_TO_MAIN_ICON = get_resource_path("assets/icons/back_icon.png")


#剧情加载函数（多章节JSON版）
def load_chapter_list():
    """加载章节列表配置（总控文件）"""
    try:
        json_path = get_resource_path("story/chapter_list.json")
        with open(json_path, "r", encoding="utf-8") as f:
            chapter_list = json.load(f)
        print("✅ 章节列表加载成功")
        return chapter_list
    except FileNotFoundError:
        print("⚠️ 未找到章节列表文件 story/chapter_list.json")
        return []
    except json.JSONDecodeError:
        print("⚠️ 章节列表文件格式错误")
        return []


def load_chapter_story(chapter_file_path):
    """加载指定章节的剧情文件（修复后）"""
    try:
        json_path = get_resource_path(chapter_file_path)
        with open(json_path, "r", encoding="utf-8") as f:
            chapter_story = json.load(f)
        print(f"✅ 加载章节剧情：{chapter_file_path}")
        return chapter_story
    except FileNotFoundError:
        print(f"⚠️ 未找到章节文件：{chapter_file_path}")
        return []  # 加载失败返回空列表
    except json.JSONDecodeError:
        print(f"⚠️ 章节文件格式错误：{chapter_file_path}")
        return []  # 格式错误返回空列表


def load_character_data():
    try:
        json_path = get_resource_path("story/character_data.json")
        with open(json_path, "r", encoding="utf-8") as f:
            data = json.load(f)

        for char in data["characters"]:
            char["color"] = tuple(char["color"])

        return data
    except:
        return {
            "characters": [],
            "config": {
                "bg_path": "",
                "char_image_width_ratio": 0.4,
                "char_name_font_ratio": 0.08,
                "char_intro_font_ratio": 0.04,
                "slide_arrow_size_ratio": 0.08,
                "slide_hint_font_ratio": 0.03
            }
        }

char_data = load_character_data()
CHARACTERS = char_data["characters"]
CHAR_CFG = char_data["config"]

# 全局变量：加载章节列表
chapter_list = load_chapter_list()
# 全局变量：当前章节的剧情数据
current_chapter_story = []


# ---------------------- 游戏场景管理（核心适配逻辑） ----------------------
class GameScene:
    def __init__(self):
        self.char_images_cache = {}  # 用于缓存角色立绘/其他图片
        # 实时窗口尺寸（初始为默认值，随窗口变化更新）
        self.screen_width = SCREEN_WIDTH
        self.screen_height = SCREEN_HEIGHT

        # 场景状态：menu（菜单）/ chapter_list（目录）/ story（剧情）
        self.current_scene = "menu"
        self.current_chapter_id = None  # 记录当前章节ID
        self.current_story_idx = 0  # 当前章节内的剧情索引

        # 初始化字体（按窗口比例）
        self.update_fonts()

        # 资源加载（重构：分离原始图片和缩放后图片）
        # 加载原始图片（不缩放，用于后续动态适配）
        self.menu_bg_raw = self._load_raw_image(MENU_BG_RAW_PATH)
        self.story_bg_raw = self._load_raw_image(STORY_BG_RAW_PATH)
        self.chapter_bg_raw = self._load_raw_image(CHAPTER_BG_PATH)
        # 功能选择页独立背景
        self.main_menu_bg_raw = self._load_raw_image(MAIN_MENU_BG_RAW_PATH)
        self.main_menu_bg_image = self._scale_image(self.main_menu_bg_raw, self.screen_width, self.screen_height)

        # 初始化缩放后的背景图（适配初始窗口尺寸）
        self.menu_bg_image = self._scale_image(self.menu_bg_raw, self.screen_width, self.screen_height)
        self.bg_image = self._scale_image(self.story_bg_raw, self.screen_width, self.screen_height)
        self.chapter_bg_image = self._scale_image(self.chapter_bg_raw, self.screen_width, self.screen_height)

        # 欢迎页面专用背景（新加）
        self.welcome_bg_raw = self._load_raw_image(MAIN_MENU_BG_RAW_PATH)
        self.welcome_bg_image = self._scale_image(self.welcome_bg_raw, self.screen_width, self.screen_height)

        # 交互状态
        self.arrow_color = ARROW_NORMAL
        self.space_pressed = False

        # 角色配置（TODO: 替换为你的游戏角色名）
        self.main_chars = ["穹", "白厄","那刻夏","星期日","知更鸟"]  # 核心角色列表
        self.char_shown = {char: False for char in self.main_chars}  # 是否首次显示
        self.char_cache = {}  # 立绘缓存

        # CG相关状态（新增）
        self.current_cg_image = None  # 当前显示的CG图片
        self.cg_raw = None  # CG原始图片（用于缩放）
        self.show_cg = False  # 是否显示CG

        self.current_bg_image = None

        # 打字机效果状态
        self.current_display_text = ""
        self.full_dialogue = ""
        self.text_speed = 2  # TODO: 调整打字速度（越大越快）
        self.text_index = 0
        self.is_text_complete = False

        # BGM状态
        self.bgm_playing = False
        self.bgm_loaded = False
        self.current_bgm_path = None  # 记录当前播放的BGM路径
        self._init_bgm(MENU_BGM_PATH)  # 初始化菜单BGM

        # 设置界面状态
        self.settings_scene = False
        self.bgm_volume = MENU_BGM_VOLUME  # 实时BGM音量
        self.bgm_mute = False
        self.last_scene = ""
        self.settings_icon = None
        self.slider_held = False

        # 章节目录状态
        self.chapter_buttons = []
        self.selected_chapter = None


        # 角色介绍页-走廊滑动核心状态
        self.current_char_idx = 0  # 当前显示的角色索引
        self.char_intro_bg_raw = self._load_raw_image(get_resource_path(CHAR_CFG["bg_path"]))
        self.char_intro_bg_image = self._scale_image(self.char_intro_bg_raw, self.screen_width, self.screen_height)
        self.char_images_cache = {}  # 角色立绘缓存

        # 滑动走廊核心变量
        self.corridor_x = 0  # 走廊整体X轴偏移（核心：控制滑动位置）
        self.mouse_down = False  # 鼠标是否按下
        self.last_mouse_x = 0  # 上一帧鼠标X坐标
        self.slide_speed = 0  # 滑动惯性速度（可选，提升体验）
        self.char_spacing = 80  # 角色之间的间距（从200改为80，更紧凑）
        self.char_width = 0  # 单个角色的宽度（动态计算）
        self.character_page_first_enter = True  # 标记是否首次进入角色页

        # 昵称系统
        self.nickname = ""
        self.nickname_set = False
        self.welcome_scene = False
        self.load_nickname()

        # 对话历史
        self.dialogue_history = []
        # 历史面板是否打开
        self.show_history = False
        # 历史面板滚动条位置
        self.history_scroll = 0

    # ---------------------- 通用图片处理方法（核心修复缩放） ----------------------
    def _load_raw_image(self, path):
        """加载原始图片（不缩放），保留透明通道 + 防重复加载"""
        # 第一步：先查内存缓存，有就直接返回，不重复加载
        if path in self.char_images_cache:
            print(f"🔍 从缓存读取：{path}")
            return self.char_images_cache[path]

        abs_path = get_resource_path(path)
        #print(f"🔍 首次尝试加载：{abs_path}")

        if not abs_path or not os.path.exists(abs_path):
            print(f"❌ 路径不存在：{abs_path}")
            return None

        try:
            # 关键修复：根据图片是否有透明通道选择加载方式
            img = pygame.image.load(abs_path)
            # 保留透明通道（PNG）/ 普通加载（JPG）
            if img.get_alpha() is not None:
                img = img.convert_alpha()  # 透明图片用这个
                #print(f"✅ 首次加载透明图片成功：{abs_path}")
            else:
                img = img.convert()  # 不透明图片用这个
                #print(f"✅ 首次加载普通图片成功：{abs_path}")

            # 第二步：加载成功后存入缓存，后续直接取缓存
            self.char_images_cache[path] = img
            return img
        except Exception as e:
            print(f"❌ 加载失败：{abs_path} | 错误：{e}")
            return None

    def _scale_image(self, raw_image, target_width, target_height):
        """
        【修复：和CG一样等比例缩放，不变形、居中裁剪】
        按原图比例缩放，填满屏幕，超出部分自动裁掉，完全不变形
        """
        if raw_image is None:
            return None

        try:
            # 原图尺寸
            img_w, img_h = raw_image.get_size()
            img_ratio = img_w / img_h
            screen_ratio = target_width / target_height

            # 等比例缩放（和CG完全相同逻辑）
            if img_ratio > screen_ratio:
                # 图片更宽 → 按高度填满，宽度超出裁剪
                new_h = target_height
                new_w = int(new_h * img_ratio)
            else:
                # 图片更高 → 按宽度填满，高度超出裁剪
                new_w = target_width
                new_h = int(new_w / img_ratio)

            # 高质量缩放
            scaled = pygame.transform.smoothscale(raw_image, (new_w, new_h))

            # 居中裁剪，正好填满屏幕
            final_surf = pygame.Surface((target_width, target_height))
            blit_x = (target_width - new_w) // 2
            blit_y = (target_height - new_h) // 2
            final_surf.blit(scaled, (blit_x, blit_y))

            return final_surf

        except Exception as e:
            print(f"⚠️ 图片等比缩放失败：{e}")
            return None

    def _scale_cg(self, target_width, target_height):
        """按原图比例缩放CG，超出屏幕部分不显示（居中裁剪）"""
        if not self.cg_raw:
            return

        # 原图尺寸
        img_w, img_h = self.cg_raw.get_size()
        img_ratio = img_w / img_h  # 原图比例
        screen_ratio = target_width / target_height  # 屏幕比例

        # 按比例缩放，保证填满一边
        if img_ratio > screen_ratio:
            # 图更宽：按屏幕高度缩放，宽度超出
            new_h = target_height
            new_w = int(new_h * img_ratio)
        else:
            # 图更高：按屏幕宽度缩放，高度超出
            new_w = target_width
            new_h = int(new_w / img_ratio)

        # 高质量缩放
        self.current_cg_image = pygame.transform.smoothscale(self.cg_raw, (new_w, new_h))

    # ---------------------- BGM相关方法 ----------------------
    def _init_bgm(self, bgm_path):
        """初始化背景音乐（支持指定路径）"""
        try:
            if not bgm_path or not os.path.exists(bgm_path):
                self.bgm_loaded = False
                print(f"BGM文件不存在：{bgm_path}")
                return False

            pygame.mixer.music.load(bgm_path)
            self.bgm_loaded = True
            print(f"BGM加载成功：{bgm_path}")
            return True
        except Exception as e:
            self.bgm_loaded = False
            print(f"BGM加载失败：{e}")
            return False

    def play_bgm(self, bgm_path, default_volume=0.5):
        """播放BGM：优先用用户调整的音量，无则用默认值（JSON/菜单默认）"""
        if self.current_bgm_path == bgm_path and self.bgm_playing:
            self._sync_volume_to_mixer()  # 仅同步音量/静音状态
            print(f"✅ BGM {bgm_path} 已在播放，无需重启，同步音量即可")
            return
        self.stop_bgm()
        if self._init_bgm(bgm_path) and not self.bgm_playing:
            try:
                # 核心逻辑：优先用滑块调整的音量，其次用默认值
                actual_volume = self.bgm_volume if hasattr(self, 'bgm_volume') else default_volume
                # 叠加静音状态
                final_volume = 0 if self.bgm_mute else actual_volume

                pygame.mixer.music.set_volume(final_volume)
                pygame.mixer.music.play(-1)
                self.bgm_playing = True
                print(
                    f"播放BGM：{bgm_path} | 默认音量：{default_volume} → 实际使用：{actual_volume} | 最终：{final_volume}")
            except Exception as e:
                print(f"BGM播放失败：{e}")
                self.bgm_playing = False

    def _sync_volume_to_mixer(self):
        """通用方法：将self.bgm_volume同步到pygame混音器（叠加静音状态）"""
        if not self.bgm_loaded:
            return
        final_volume = 0 if self.bgm_mute else self.bgm_volume
        pygame.mixer.music.set_volume(final_volume)
        print(f"同步音量：{self.bgm_volume}（静音：{self.bgm_mute}）→ 最终：{final_volume}")

    def stop_bgm(self):
        """停止当前播放的BGM"""
        if self.bgm_playing:
            pygame.mixer.music.stop()
            self.bgm_playing = False
            print("🔇 BGM已停止")
    # ---------------------- 字体/资源加载方法 ----------------------
    def _get_support_chinese_font(self, size):
        """获取支持中文的字体"""
        # TODO: 替换为你的自定义字体路径（若无则用系统默认）
        font_paths = [
            #"C:/Windows/Fonts/simkai.ttf",
            "C:/Windows/Fonts/simsun.ttf",
            "C:/Windows/Fonts/simhei.ttf",
            "C:/Windows/Fonts/msyh.ttc",

            "/System/Library/Fonts/PingFang.ttc",
            "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"
        ]
        for path in font_paths:
            if os.path.exists(path):
                try:
                    font = pygame.font.Font(path, size)
                    #print(f"✅ 加载字体成功：{path}")  # 新增打印
                    return font
                except Exception as e:
                    print(f"⚠️ 加载字体失败 {path}：{e}")
                    continue
        # 兜底：使用pygame默认字体
        return pygame.font.Font(None, size)

    def update_fonts(self):
        """更新字体大小（适配窗口缩放）"""
        base_font_size = int(self.screen_height * 0.047)
        title_font_size = int(self.screen_height * 0.1)
        button_font_size = int(self.screen_height * 0.067)

        self.font = self._get_support_chinese_font(base_font_size)
        self.title_font = self._get_support_chinese_font(title_font_size)
        self.button_font = self._get_support_chinese_font(button_font_size)
        self.hint_font = self._get_support_chinese_font(int(self.screen_height * 0.03))

    def _load_character(self, img_path):
        """加载角色立绘（适配窗口缩放）"""
        if not img_path:
            return None

        if img_path in self.char_cache:
            return self.char_cache[img_path]

        try:
            # TODO: 确保立绘路径正确（对应JSON中的char_image）
            img_path = get_resource_path(img_path)
            img = pygame.image.load(img_path).convert_alpha()
            char_width = int(self.screen_width * 0.35)
            scale_ratio = char_width / img.get_width()
            new_size = (int(img.get_width() * scale_ratio), int(img.get_height() * scale_ratio))
            img = pygame.transform.smoothscale(img, new_size)  # 高清缩放
            self.char_cache[img_path] = img
            return img
        except:
            print(f"⚠️ 未找到立绘 {img_path}，显示占位矩形")
            char_width = int(self.screen_width * 0.35)
            char_height = int(self.screen_height * 1)
            img = pygame.Surface((char_width, char_height))
            img.fill(RED)
            self.char_cache[img_path] = img
            return img

    def _load_cg(self, cg_path):
        """加载CG图片（适配窗口缩放）"""
        if not cg_path:
            self.cg_raw = None
            self.current_cg_image = None
            self.show_cg = False
            return

        abs_path = get_resource_path(cg_path)
        if not abs_path or not os.path.exists(abs_path):
            print(f"⚠️ CG图片不存在：{abs_path}")
            self.cg_raw = None
            self.current_cg_image = None
            self.show_cg = False
            return

        try:
            self.cg_raw = pygame.image.load(abs_path).convert()
            # 初始缩放（适配当前窗口）
            self._scale_cg(self.screen_width, self.screen_height)
            self.show_cg = True
            print(f"✅ 加载CG成功：{abs_path}")
        except Exception as e:
            print(f"⚠️ 加载CG失败 {cg_path}：{e}")
            self.cg_raw = None
            self.current_cg_image = None
            self.show_cg = False

    def load_nickname(self):
        try:
            with open("nickname.txt", "r", encoding="utf-8") as f:
                self.nickname = f.read().strip()
                self.nickname_set = True
        except:
            self.nickname_set = False

    def save_nickname(self):
        if not self.nickname:
            return
        with open("nickname.txt", "w", encoding="utf-8") as f:
            f.write(self.nickname)
        self.nickname_set = True

    # ---------------------- 界面绘制方法 ----------------------
    def _draw_menu(self):
        """绘制菜单界面"""
        # 背景
        if self.menu_bg_image:
            screen.blit(self.menu_bg_image, (0, 0))
        else:
            screen.fill((240, 248, 255))

        # 标题
        title_str = "铁道学园"
        stroke_color = (0, 0, 0)
        title_stroke1 = self.title_font.render(title_str, True, stroke_color)
        title_stroke2 = self.title_font.render(title_str, True, stroke_color)
        title_stroke3 = self.title_font.render(title_str, True, stroke_color)
        title_stroke4 = self.title_font.render(title_str, True, stroke_color)

        gold_color = (243, 210, 122)
        title_text = self.title_font.render(title_str, True, gold_color)

        title_rect = title_text.get_rect(
            center=(self.screen_width // 2, self.screen_height // 2 - self.screen_height * 0.17)
        )
        # screen.blit(title_stroke1, (title_rect.x - 2, title_rect.y))
        # screen.blit(title_stroke2, (title_rect.x + 2, title_rect.y))
        # screen.blit(title_stroke3, (title_rect.x, title_rect.y - 2))
        # screen.blit(title_stroke4, (title_rect.x, title_rect.y + 2))
        screen.blit(title_text, title_rect)

        # 章节目录按钮（纯文字模式）
        button_width = int(self.screen_width * 0.38)
        button_height = int(self.screen_height * 0.10)  # 和点击逻辑一致
        # 保留点击区域（保证能点击），但不绘制背景
        button_rect = pygame.Rect(
            self.screen_width // 2 - button_width // 2,
            self.screen_height // 2 - button_height // 2,  # 垂直居中
            button_width,
            button_height
        )
        # 按钮悬浮状态判断
        mouse_pos = pygame.mouse.get_pos()
        is_hover = button_rect.collidepoint(mouse_pos)

        # 章节目录按钮（纯文字模式，加粗反馈）
        button_width = int(self.screen_width * 0.38)
        button_height = int(self.screen_height * 0.13)
        button_rect = pygame.Rect(
            self.screen_width // 2 - button_width // 2,
            self.screen_height // 2,
            button_width,
            button_height
        )

        mouse_pos = pygame.mouse.get_pos()
        is_hover = button_rect.collidepoint(mouse_pos)

        # 悬浮：深棕+加粗，常态：金棕+普通
        text_color = (70, 40, 20) if is_hover else (180, 120, 60)
        # 用同一个字号，只调整加粗（需确保字体支持加粗）
        button_text = self.button_font.render("开始", True, text_color)
        button_text_rect = button_text.get_rect(center=button_rect.center)
        screen.blit(button_text, button_text_rect)

        # 悬浮下划线+文字描边（增强反馈，无重影）
        if is_hover:
            # 1. 下划线
            underline_y = button_text_rect.bottom + 3
            pygame.draw.line(screen, text_color, (button_text_rect.left, underline_y),
                             (button_text_rect.right, underline_y), 2)
            # 2. 轻微文字描边（可选，更突出）
            stroke_text = self.button_font.render("开始", True, (240, 220, 200))
            screen.blit(stroke_text, (button_text_rect.x + 1, button_text_rect.y + 1))
            # 重新绘制文字覆盖描边（只留1像素描边）
            screen.blit(button_text, button_text_rect)

        # # 设置按钮
        # settings_rect = pygame.Rect(
        #     self.screen_width - SETTINGS_BUTTON_SIZE - 10,
        #     10,
        #     SETTINGS_BUTTON_SIZE,
        #     SETTINGS_BUTTON_SIZE
        # )
        #
        # # 加载设置图标
        # if self.settings_icon is None:
        #     try:
        #         img = pygame.image.load(SETTINGS_ICON_PATH).convert_alpha()
        #         self.settings_icon = pygame.transform.smoothscale(img, (SETTINGS_BUTTON_SIZE, SETTINGS_BUTTON_SIZE))
        #     except:
        #         self.settings_icon = pygame.Surface((SETTINGS_BUTTON_SIZE, SETTINGS_BUTTON_SIZE), pygame.SRCALPHA)
        #         pygame.draw.circle(self.settings_icon, BUTTON_COLOR,
        #                            (SETTINGS_BUTTON_SIZE // 2, SETTINGS_BUTTON_SIZE // 2),
        #                            SETTINGS_BUTTON_SIZE // 2)
        #
        # screen.blit(self.settings_icon, settings_rect)

    def _draw_nickname_input(self):
        if self.menu_bg_image:
            screen.blit(self.menu_bg_image, (0, 0))
        else:
            screen.fill((20, 20, 30))

        title = self.title_font.render("创建你的昵称", True, (243, 210, 122))
        t_rect = title.get_rect(center=(self.screen_width // 2, self.screen_height // 2 - 120))
        screen.blit(title, t_rect)

        input_w = 480
        input_h = 70
        input_rect = pygame.Rect(0, 0, input_w, input_h)
        input_rect.center = self.screen_width // 2, self.screen_height // 2
        pygame.draw.rect(screen, (30, 30, 50), input_rect, border_radius=12)
        pygame.draw.rect(screen, WHITE, input_rect, 2, border_radius=12)

        text = self.button_font.render(self.nickname, True, WHITE)
        text_rect = text.get_rect(center=input_rect.center)
        screen.blit(text, text_rect)

        hint = self.hint_font.render("按 ENTER 确定", True, HINT_COLOR)
        hint_rect = hint.get_rect(center=(self.screen_width // 2, self.screen_height // 2 + 80))
        screen.blit(hint, hint_rect)

    def _draw_welcome(self):
        if self.welcome_bg_image:
            screen.blit(self.welcome_bg_image, (0, 0))
        else:
            screen.fill((20, 20, 30))

        # ==========================
        # 中间 50% 区域（绝对不超出）
        # ==========================
        text_area_width = int(self.screen_width * 0.4)
        text_area_x = int(self.screen_width * 0.3)
        text_area_y = self.screen_height // 3

        # 字体设置
        font_path = "C:/Windows/Fonts/STXINGKA.TTF"
        font_welcome = pygame.font.Font(font_path, 36)
        font_nickname = pygame.font.Font(font_path, 34)

        # 欢迎文字
        text = ("谨以此作纪念小小的数据们。"
                "回忆永不卸载，无论世界如何更新，我会始终记得，曾与你们同行。")

        # ==========================
        # 自动换行（修复版，不报错）
        # ==========================
        lines = []
        current_line = ""
        for char in text:
            test_line = current_line + char
            test_width = font_welcome.render(test_line, True, WHITE).get_width()
            if test_width > text_area_width:
                lines.append(current_line)
                current_line = char
            else:
                current_line = test_line
        if current_line:
            lines.append(current_line)

        # 绘制换行文字
        y_offset = 0
        line_height = font_welcome.get_height()
        last_rect = None
        for line in lines:
            surf = font_welcome.render(line, True, BROWN)
            rect = surf.get_rect(
                center=(text_area_x + text_area_width // 2, text_area_y + y_offset)
            )
            screen.blit(surf, rect)
            last_rect = rect
            y_offset += line_height

        # ==========================
        # 昵称放在右下角
        # ==========================
        if self.nickname:
            nick_surf = font_nickname.render(self.nickname, True, BROWN)
            # 位置：区域内靠右，留出一点边距
            nick_x = text_area_x + text_area_width - nick_surf.get_width() - 20
            # 固定在文字下方 2.5 行，不跟随文字长短乱跑
            nick_y = text_area_y + y_offset + 2.5 * line_height
            nick_rect = nick_surf.get_rect(x=nick_x, y=nick_y)
            screen.blit(nick_surf, nick_rect)

        # 提示
        tip = self.hint_font.render("点击任意键继续", True, (100,100,100))
        tip_rect = tip.get_rect(center=(self.screen_width // 2, self.screen_height - 40))
        screen.blit(tip, tip_rect)

    def _draw_main_menu(self):
        """修复按钮重叠问题，加大间距，清晰区分点击区域"""
        # 背景
        # 功能选择页独立背景
        if self.main_menu_bg_image:
            screen.blit(self.main_menu_bg_image, (0, 0))
        else:
            screen.fill((20, 20, 30))

        # 标题（上移，避免和按钮重叠）
        title = self.title_font.render("功能选择", True, (243, 210, 122))
        title_rect = title.get_rect(center=(self.screen_width // 2, self.screen_height // 2 - 300))
        screen.blit(title, title_rect)

        # 按钮尺寸（按窗口比例，加大高度和间距）
        bw = int(self.screen_width * 0.35)  # 加宽按钮
        bh = int(self.screen_height * 0.12)  # 加高按钮
        btn_margin = int(self.screen_height * 0.15)  # 加大按钮间距（避免重叠）

        # 按钮Y轴坐标（彻底分开，无重叠）
        y1 = self.screen_height // 2 - bh - btn_margin // 2  # 角色介绍按钮（上）
        y2 = self.screen_height // 2 + btn_margin // 2  # 目录按钮（下）

        # 按钮矩形（精准定义，无重叠）
        btn1 = pygame.Rect(self.screen_width // 2 - bw // 2, y1, bw, bh)  # 角色介绍
        btn2 = pygame.Rect(self.screen_width // 2 - bw // 2, y2, bw, bh)  # 目录
        back_btn = pygame.Rect(20, 20, 100, 50)  # 加大返回按钮，便于点击

        mx, my = pygame.mouse.get_pos()

        # ========== 角色介绍按钮（纯文字） ==========
        is_hover_btn1 = btn1.collidepoint(mx, my)
        text_color_btn1 = (180, 120, 60) if is_hover_btn1 else (70, 40, 20)
        t1 = self.button_font.render("角色介绍", True, text_color_btn1)
        t1_rect = t1.get_rect(center=btn1.center)
        screen.blit(t1, t1_rect)
        # 悬浮下划线
        if is_hover_btn1:
            underline_y = t1_rect.bottom + 3
            pygame.draw.line(screen, text_color_btn1, (t1_rect.left, underline_y),
                             (t1_rect.right, underline_y), 2)

        # ========== 章节目录按钮（纯文字） ==========
        is_hover_btn2 = btn2.collidepoint(mx, my)
        text_color_btn2 = (180, 120, 60) if is_hover_btn2 else (70, 40, 20)
        t2 = self.button_font.render("章节目录", True, text_color_btn2)
        t2_rect = t2.get_rect(center=btn2.center)
        screen.blit(t2, t2_rect)
        # 悬浮下划线
        if is_hover_btn2:
            underline_y = t2_rect.bottom + 3
            pygame.draw.line(screen, text_color_btn2, (t2_rect.left, underline_y),
                             (t2_rect.right, underline_y), 2)

        # ========== 返回按钮（统一左上角图标） ==========
        back_btn = pygame.Rect(20, 20, 60, 60)
        mx, my = pygame.mouse.get_pos()
        is_hover = back_btn.collidepoint((mx, my))
        is_click = pygame.mouse.get_pressed()[0] and is_hover
        try:
            back_icon = pygame.image.load(BACK_TO_MAIN_ICON).convert_alpha()
            back_icon = pygame.transform.smoothscale(back_icon, (60, 60))
            self._draw_image_button(back_btn, back_icon, is_hover, is_click)
        except:
            pygame.draw.rect(screen, (100, 149, 237), back_btn)

    def _draw_character_intro(self):
        """角色介绍页：只在首次进入时加载图片，后续读缓存"""
        # 背景（保留）
        if self.char_intro_bg_image:
            screen.blit(self.char_intro_bg_image, (0, 0))
        else:
            screen.fill((30, 30, 60))

        # ========== 核心修改：只在首次进入时加载所有角色图片 ==========
        if self.character_page_first_enter:
            # 首次进入：加载所有角色图片并缓存
            for char in CHARACTERS:
                img_path = char["image"]
                if img_path not in self.char_images_cache:
                    self._load_raw_image(img_path)  # 加载一次，存入缓存
            self.character_page_first_enter = False  # 标记为非首次

        # ========== 原有立绘绘制逻辑（保留，只改加载部分） ==========
        if not CHARACTERS:
            txt = self.font.render("暂无角色", True, (255, 255, 255))
            txt_rect = txt.get_rect(center=(self.screen_width // 2, self.screen_height // 2))
            screen.blit(txt, txt_rect)
            return

        # 布局参数（保留你之前改的避开底部文字的逻辑）
        hint_font_height = self.hint_font.get_height()
        bottom_margin = 30
        hint_total_height = hint_font_height + bottom_margin
        card_width = int(self.screen_width * 0.28)
        char_area_height = int(self.screen_height * 0.55)
        name_area_height = int(self.screen_height * 0.05)
        text_area_height = int(self.screen_height * 0.23)
        card_height = char_area_height + name_area_height + text_area_height
        card_margin = 40
        card_max_bottom = self.screen_height - hint_total_height
        card_y = (card_max_bottom - card_height) // 2
        total_width = len(CHARACTERS) * (card_width + card_margin)
        max_slide = max(0, total_width - self.screen_width)
        self.corridor_x = max(-max_slide, min(0, self.corridor_x))
        current_x = self.corridor_x

        for char in CHARACTERS:
            card_rect = pygame.Rect(current_x, card_y, card_width, card_height)
            # 卡片背景（保留）
            card_bg = pygame.Surface((card_width, card_height))
            card_bg.set_alpha(190)
            card_bg.fill((20, 20, 40))
            screen.blit(card_bg, card_rect)
            pygame.draw.rect(screen, (100, 140, 230), card_rect, 2, border_radius=10)

            # ========== 立绘加载（只读缓存，不重复加载） ==========
            char_img = None
            img_path = char["image"]
            # 直接从缓存取，不再调用 _load_raw_image
            if img_path in self.char_images_cache:
                raw_img = self.char_images_cache[img_path]
            else:
                # 缓存里没有（兜底），才加载一次
                raw_img = self._load_raw_image(img_path)

            if raw_img:
                draw_w = card_width - 40
                draw_h = char_area_height - 30
                img_w, img_h = raw_img.get_size()
                scale = min(draw_w / img_w, draw_h / img_h)
                new_w = int(img_w * scale)
                new_h = int(img_h * scale)
                char_img = pygame.transform.smoothscale(raw_img, (new_w, new_h))
            else:
                char_img = pygame.Surface((150, 220))
                char_img.fill((220, 0, 0))

            # 立绘、名字、介绍绘制（保留原有逻辑）
            img_rect = char_img.get_rect(centerx=card_rect.centerx, centery=card_rect.top + char_area_height // 2)
            screen.blit(char_img, img_rect)
            name_y = card_rect.top + char_area_height + 5
            name_font = self._get_support_chinese_font(int(self.screen_height * 0.05))
            name_txt = name_font.render(char["name"], True, char["color"])
            name_rect = name_txt.get_rect(centerx=card_rect.centerx, top=name_y)
            screen.blit(name_txt, name_rect)
            text_start_y = card_rect.top + char_area_height + name_area_height + 10
            intro_font = self._get_support_chinese_font(int(self.screen_height * 0.038))
            max_text_w = card_width - 30
            intro = char["intro"]
            lines = []
            line = ""
            for c in intro:
                test = intro_font.render(line + c, True, (255, 255, 255))
                if test.get_width() <= max_text_w:
                    line += c
                else:
                    lines.append(line)
                    line = c
            if line:
                lines.append(line)
            y = text_start_y
            line_h = intro_font.get_height() + 6
            for line in lines:
                if y > card_rect.bottom - 15:
                    break
                txt = intro_font.render(line, True, (255, 255, 255))
                rc = txt.get_rect(centerx=card_rect.centerx, top=y)
                screen.blit(txt, rc)
                y += line_h
            current_x += card_width + card_margin

        # 返回按钮、提示文字（保留）
        back_btn = pygame.Rect(20, 20, 60, 60)
        mx, my = pygame.mouse.get_pos()
        is_hover = back_btn.collidepoint((mx, my))
        is_click = pygame.mouse.get_pressed()[0] and is_hover
        try:
            icon = pygame.image.load(BACK_TO_MAIN_ICON).convert_alpha()
            icon = pygame.transform.smoothscale(icon, (60, 60))
            self._draw_image_button(back_btn, icon, is_hover, is_click)
        except:
            pygame.draw.rect(screen, (100, 149, 237), back_btn)

    def _draw_chapter_list(self):
        """绘制章节目录界面"""
        # 背景
        if self.chapter_bg_image:
            screen.blit(self.chapter_bg_image, (0, 0))
        else:
            screen.fill(CHAPTER_BG_COLOR)  # 使用目录兜底纯色

        # 标题
        title_font = self._get_support_chinese_font(CHAPTER_TITLE_FONT_SIZE)
        title_text = title_font.render("章节目录", True, (243, 210, 122))
        title_rect = title_text.get_rect(center=(self.screen_width // 3.5, self.screen_height // 2 - 300))
        screen.blit(title_text, title_rect)

        # 章节按钮列表
        self.chapter_buttons = []
        mouse_pos = pygame.mouse.get_pos()

        for idx, chapter in enumerate(chapter_list):
            # 计算列/行（保留你的原有代码）
            col = idx // MAX_BUTTONS_PER_COL
            row = idx % MAX_BUTTONS_PER_COL

            # ---------------------- 以下是要新增/修改的代码 ----------------------
            # 1. 按窗口比例计算按钮宽度 【新增这行】
            button_width = int(self.screen_width * CHAPTER_BUTTON_WIDTH_RATIO)

            # 2. 计算起始位置（保留你之前的比例代码）
            start_x = int(self.screen_width * START_X_RATIO)
            start_y = int(self.screen_height * START_Y_RATIO)

            # 3. 列间距适配按钮宽度（替代原来的COLUMN_MARGIN_RATIO）【新增这行】
            column_margin = int(button_width * 0.15)  # 列间距=按钮宽度的15%

            # 4. 计算按钮坐标（修改button_width为动态值）
            button_x = start_x + col * (button_width + column_margin)  # 用动态width
            button_y = start_y + row * (CHAPTER_BUTTON_HEIGHT + CHAPTER_BUTTON_MARGIN)

            # 5. 创建按钮矩形（用动态button_width）【修改这行】
            button_rect = pygame.Rect(button_x, button_y, button_width, CHAPTER_BUTTON_HEIGHT)

            # 缓存按钮信息
            self.chapter_buttons.append({
                "chapter_id": chapter["chapter_id"],
                "file_path": chapter["file_path"],
                "bgm_path": chapter.get("bgm_path"),
                "bgm_volume": chapter.get("bgm_volume", 0.5),
                "rect": button_rect
            })



            # 绘制按钮文字（白色，居中）
            is_hover = button_rect.collidepoint(mouse_pos)
            text_color = BUTTON_HOVER if is_hover else BUTTON_COLOR
            button_font = self._get_support_chinese_font(CHAPTER_BUTTON_FONT_SIZE)
            chapter_text = button_font.render(chapter["chapter_name"], True, text_color)
            chapter_rect = chapter_text.get_rect(center=button_rect.center)
            screen.blit(chapter_text, chapter_rect)

            # 悬浮下划线（模拟钢笔划线）
            if is_hover:
                underline_y = chapter_rect.bottom + 2
                pygame.draw.line(
                    screen, text_color,
                    (chapter_rect.left, underline_y),
                    (chapter_rect.right, underline_y),
                    2
                )

        # 4. 返回按钮（统一左上角图标）
        back_icon_rect = pygame.Rect(20, 20, 60, 60)
        mx, my = pygame.mouse.get_pos()
        is_hover = back_icon_rect.collidepoint((mx, my))
        is_click = pygame.mouse.get_pressed()[0] and is_hover
        try:
            back_icon = pygame.image.load(BACK_TO_MAIN_ICON).convert_alpha()
            back_icon = pygame.transform.smoothscale(back_icon, (60, 60))
            self._draw_image_button(back_icon_rect, back_icon, is_hover, is_click)
        except:
            pygame.draw.rect(screen, (100, 149, 237), back_icon_rect)
        back_button_rect = back_icon_rect

    def _draw_character(self):
        """绘制角色立绘"""
        current = current_chapter_story[self.current_story_idx]
        current_speaker = current["speaker"]

        # 整理角色最新立绘/位置
        char_latest_data = {}
        for idx in range(self.current_story_idx + 1):
            item = current_chapter_story[idx]
            speaker = item["speaker"]
            if speaker in self.main_chars:
                char_latest_data[speaker] = {
                    "image": item["char_image"],
                    "pos": item["char_pos"]
                }

        # 绘制角色
        for char_name in self.main_chars:
            if not self.char_shown[char_name]:
                continue
            if char_name not in char_latest_data:
                continue

            latest_data = char_latest_data[char_name]
            char_img = self._load_character(latest_data["image"])
            if not char_img:
                continue

            # 非当前说话者加灰色滤镜
            if char_name != current_speaker:
                char_img = char_img.copy()
                gray_surf = pygame.Surface(char_img.get_size(), pygame.SRCALPHA)
                gray_surf.fill((50, 50, 50, 230))
                char_img.blit(gray_surf, (0, 0), special_flags=pygame.BLEND_RGBA_MULT)

            # 绘制位置
            char_bottom = self.screen_height
            if latest_data["pos"] == "left":
                char_rect = char_img.get_rect(left=self.screen_width * 0.06, bottom=char_bottom)
            else:
                char_rect = char_img.get_rect(right=self.screen_width * 0.94, bottom=char_bottom)
            screen.blit(char_img, char_rect)

    def _draw_dialogue_box(self):
        """绘制剧情对话框"""
        current = current_chapter_story[self.current_story_idx]
        self.full_dialogue = current["dialogue"]

        # 对话框背景
        dialog_height = int(self.screen_height * 0.3)
        dialog_surface = pygame.Surface((self.screen_width, dialog_height))
        dialog_surface.set_alpha(200)
        dialog_surface.fill(BROWN)
        screen.blit(dialog_surface, (0, self.screen_height - dialog_height))

        # 说话人位置
        char_latest_data = {}
        for idx in range(self.current_story_idx + 1):
            item = current_chapter_story[idx]
            s = item["speaker"]
            if s in self.main_chars:
                char_latest_data[s] = {"pos": item["char_pos"]}
        speaker_pos = char_latest_data.get(current["speaker"], {}).get("pos", "left")

        # 分割线
        speaker_y = self.screen_height - dialog_height + self.screen_height * 0.02
        line_color = (80, 40, 20)
        line1_y = speaker_y + self.font.render(current["speaker"], True, TEXT_COLOR).get_height() + 20
        pygame.draw.line(screen, line_color, (0, line1_y), (self.screen_width, line1_y), 3)
        pygame.draw.line(screen, line_color, (0, self.screen_height * 0.7),
                         (self.screen_width, self.screen_height * 0.7), 5)

        # 说话人名字
        speaker_text = self.font.render(current["speaker"], True, TEXT_COLOR)
        if speaker_pos == "left":
            speaker_x = self.screen_width * 0.06
        else:
            speaker_x = self.screen_width * 0.8 - speaker_text.get_width()
        screen.blit(speaker_text, (speaker_x, speaker_y))

        # 对话文字（打字机）
        start_y = line1_y + 20
        max_text_width = self.screen_width * 0.88
        line_height = int(self.screen_height * 0.058)

        dialogue_lines = []
        current_line = ""
        for char in self.current_display_text:
            test_text = self.font.render(current_line + char, True, TEXT_COLOR)
            if test_text.get_width() < max_text_width:
                current_line += char
            else:
                dialogue_lines.append(current_line)
                current_line = char
        if current_line:
            dialogue_lines.append(current_line)

        # 绘制文字
        for i, line in enumerate(dialogue_lines):
            line_text = self.font.render(line, True, TEXT_COLOR)
            screen.blit(line_text, (self.screen_width * 0.06, start_y + i * line_height))

        # 提示文字+箭头
        hint_text = self.hint_font.render("按空格/点击阅读下一句", True, HINT_COLOR)
        hint_x = self.screen_width - hint_text.get_width() - 20
        hint_y = self.screen_height - hint_text.get_height() - 10
        screen.blit(hint_text, (hint_x, hint_y))

        arrow_font = self._get_support_chinese_font(int(self.screen_height * 0.04))
        arrow_text = arrow_font.render("▼", True, self.arrow_color)
        arrow_rect = arrow_text.get_rect(center=(self.screen_width // 2, self.screen_height - 10))
        screen.blit(arrow_text, arrow_rect)

    def _draw_story(self):
        """绘制剧情界面"""
        # 背景
        # 优先显示章节内切换的背景
        if self.current_bg_image:
            screen.blit(self.current_bg_image, (0, 0))
        elif self.bg_image:
            screen.blit(self.bg_image, (0, 0))
        else:
            screen.fill(WHITE)
        #cg
        if self.show_cg and self.current_cg_image:
            current = current_chapter_story[self.current_story_idx]
            cg_mode = current.get("cg_mode", "fullscreen")

            if cg_mode == "fullscreen":
                # 全屏CG：直接绘制
                screen.blit(self.current_cg_image, (0, 0))
            elif cg_mode == "half":
                # 半屏CG：绘制在上半屏
                screen.blit(self.current_cg_image, (0, 0))

        #角色立绘（只有无CG时才显示）
        if not self.show_cg:  # 有CG时隐藏立绘
            self._draw_character()

        #对话框（始终在最上层）
        self._draw_dialogue_box()

    def _draw_settings(self):
        """绘制设置界面（完全适配窗口缩放+点击交互正常）"""
        # 半透明背景（适配当前窗口尺寸）
        bg_surf = pygame.Surface((self.screen_width, self.screen_height))
        bg_surf.set_alpha(200)
        bg_surf.fill(BLACK)
        screen.blit(bg_surf, (0, 0))

        # 设置面板（保留比例，适配窗口）
        panel_width = int(self.screen_width * 0.5)
        panel_height = int(self.screen_height * 0.6)
        panel_rect = pygame.Rect(
            self.screen_width // 2 - panel_width // 2,
            self.screen_height // 2 - panel_height // 2,
            panel_width,
            panel_height
        )
        pygame.draw.rect(screen, BROWN, panel_rect, border_radius=15)
        pygame.draw.rect(screen, WHITE, panel_rect, 3, border_radius=15)

        # 标题（动态字号：面板高度的12%）
        title_font_size = int(panel_height * 0.12)
        title_font = self._get_support_chinese_font(title_font_size)
        title_text = title_font.render("游戏设置", True, WHITE)
        title_rect = title_text.get_rect(center=(panel_rect.centerx, panel_rect.y + panel_height * 0.1))
        screen.blit(title_text, title_rect)

        # 音量滑块（容错处理）
        try:
            volume = float(self.bgm_volume)
            volume = max(0, min(1, volume))
        except:
            volume = 0.5
        self.bgm_volume = volume

        # 音量文字（固定占位框，数字变化不影响滑块）
        volume_percent = int(volume * 100)
        volume_font_size = int(panel_height * 0.05)
        bgm_font = self._get_support_chinese_font(volume_font_size)

        # 1. 定义固定的文字占位框（关键：预留足够宽度，比如200像素，也可按面板比例）
        text_placeholder_width = int(panel_width * 0.25)  # 面板宽度的25%，足够放下“BGM音量 (100%)”
        text_placeholder_x = panel_rect.x + panel_width * 0.1  # 占位框左侧起点（固定）
        text_placeholder_y = panel_rect.y + panel_height * 0.3 - volume_font_size // 2  # 垂直居中

        # 2. 渲染文字，并在占位框内右对齐
        bgm_text = bgm_font.render(f"BGM音量 ({volume_percent}%)", True, WHITE)
        bgm_text_rect = bgm_text.get_rect()
        # 文字右对齐到占位框的右侧，左边留空，数字变化只会往左占空，不会往右挤
        bgm_text_rect.right = text_placeholder_x + text_placeholder_width
        bgm_text_rect.centery = panel_rect.y + panel_height * 0.3
        screen.blit(bgm_text, bgm_text_rect)

        # 3. 滑块起点绑定到占位框右侧（固定偏移，彻底和文字无关）
        slider_height = int(panel_height * 0.025)
        slider_width = int(panel_width * 0.4)
        # 滑块起点 = 占位框右侧 + 固定间距（比如20像素）
        slider_start_x = text_placeholder_x + text_placeholder_width + 20
        slider_bg_rect = pygame.Rect(
            slider_start_x,  # 固定起点，文字再怎么变都不影响
            bgm_text_rect.centery - slider_height // 2,
            slider_width,
            slider_height
        )
        pygame.draw.rect(screen, (100, 100, 100), slider_bg_rect, border_radius=slider_height // 2)

        # 滑块进度
        slider_fill_width = int(slider_width * volume)
        slider_fill_rect = pygame.Rect(
            slider_bg_rect.x,
            slider_bg_rect.y,
            slider_fill_width,
            slider_height
        )
        pygame.draw.rect(screen, BUTTON_HOVER, slider_fill_rect, border_radius=slider_height // 2)

        # 滑块手柄（动态大小：滑块高度的2倍，适配缩放）
        handle_size = int(slider_height * 2)
        handle_x = slider_bg_rect.x + slider_fill_width - handle_size // 2
        handle_x = min(handle_x, slider_bg_rect.x + slider_width - handle_size // 2)
        handle_rect = pygame.Rect(
            handle_x,
            slider_bg_rect.centery - handle_size // 2,
            handle_size,
            handle_size
        )
        pygame.draw.circle(screen, WHITE, handle_rect.center, handle_size // 2)

        # 静音按钮（完全动态适配+点击区域匹配）
        # 1. 静音文字（动态字号：面板高度的6%）
        mute_font_size = int(panel_height * 0.05)
        mute_font = self._get_support_chinese_font(mute_font_size)
        mute_text = mute_font.render("BGM静音", True, WHITE)
        mute_text_rect = mute_text.get_rect(
            midleft=(panel_rect.x + panel_width * 0.1, panel_rect.y + panel_height * 0.45))
        screen.blit(mute_text, mute_text_rect)

        # 2. 静音圆形按钮（直径=滑块高度的2.4倍，适配面板）
        mute_btn_radius = int(slider_height * 1.2)  # 半径=滑块高度的1.2倍
        mute_btn_rect = pygame.Rect(
            mute_text_rect.right + 20,
            mute_text_rect.centery - mute_btn_radius,
            mute_btn_radius * 2,
            mute_btn_radius * 2
        )
        mute_color = RED if self.bgm_mute else BUTTON_HOVER
        pygame.draw.circle(screen, mute_color, mute_btn_rect.center, mute_btn_radius)

        # 3. 对错号（动态字号：按钮直径的60%，绝对不会超出）
        tip_font_size = int(mute_btn_radius)  # 按钮直径=radius*2 → 取60%（修复之前的字号过大问题）
        tip_font = self._get_support_chinese_font(tip_font_size)
        mute_tip = tip_font.render("ON" if self.bgm_mute else "OFF", True, WHITE)
        mute_tip_rect = mute_tip.get_rect(center=mute_btn_rect.center)
        screen.blit(mute_tip, mute_tip_rect)

        # 返回按钮（完全动态适配）
        back_btn_width = int(panel_width * 0.3)
        back_btn_height = int(panel_height * 0.1)
        back_btn_rect = pygame.Rect(
            panel_rect.centerx - back_btn_width // 2,
            panel_rect.y + panel_height * 0.8,
            back_btn_width,
            back_btn_height
        )
        pygame.draw.rect(screen, BUTTON_COLOR, back_btn_rect, border_radius=10)

        # 返回按钮文字（动态字号：按钮高度的50%，适配缩放）
        back_font_size = int(back_btn_height * 0.5)
        back_font = self._get_support_chinese_font(back_font_size)
        back_text = back_font.render("返回", True, WHITE)
        back_text_rect = back_text.get_rect(center=back_btn_rect.center)
        screen.blit(back_text, back_text_rect)

    def _draw_global_settings_button(self):
        """全局设置按钮（图片版，带放大效果）"""
        btn_rect = pygame.Rect(
            self.screen_width - SETTINGS_BUTTON_SIZE - 10,
            10,
            SETTINGS_BUTTON_SIZE,
            SETTINGS_BUTTON_SIZE
        )

        # 鼠标判断
        mx, my = pygame.mouse.get_pos()
        is_hover = btn_rect.collidepoint((mx, my))
        is_click = pygame.mouse.get_pressed()[0] and is_hover

        # 加载图标（只加载一次）
        if self.settings_icon is None:
            try:
                img = pygame.image.load(SETTINGS_ICON_PATH).convert_alpha()
                self.settings_icon = pygame.transform.smoothscale(img, (SETTINGS_BUTTON_SIZE, SETTINGS_BUTTON_SIZE))
            except:
                self.settings_icon = None

        self._draw_image_button(btn_rect, self.settings_icon, is_hover, is_click)
    def _draw_image_button(self, rect, icon_surf, is_hover, is_click):
        """
        图片按钮专用：悬浮放大 + 点击缩小 + 居中对齐
        """
        if not icon_surf:
            return

        # 缩放比例
        if is_click:
            scale = 0.95
        elif is_hover:
            scale = 1.10
        else:
            scale = 1.0

        # 缩放后的尺寸
        w, h = icon_surf.get_size()
        new_w = int(w * scale)
        new_h = int(h * scale)

        # 缩放并居中
        scaled_icon = pygame.transform.smoothscale(icon_surf, (new_w, new_h))
        draw_rect = scaled_icon.get_rect(center=rect.center)

        screen.blit(scaled_icon, draw_rect)

    # ---------------------- 交互处理方法 ----------------------
    def _handle_menu_click(self, mouse_pos):
        button_width = int(self.screen_width * 0.38)
        button_height = int(self.screen_height * 0.13)
        button_rect = pygame.Rect(
            self.screen_width // 2 - button_width // 2,
            self.screen_height // 2,
            button_width,
            button_height
        )
        if button_rect.collidepoint(mouse_pos):
            if not self.nickname_set:
                self.nickname = ""
                self.current_scene = "nick_input"
            else:
                self.welcome_scene = True

    def _handle_main_menu_click(self, pos):
        """修复按钮坐标，和绘制逻辑完全一致，无重叠"""
        # 按钮尺寸/位置和绘制逻辑100%对齐
        bw = int(self.screen_width * 0.35)
        bh = int(self.screen_height * 0.12)
        btn_margin = int(self.screen_height * 0.15)

        y1 = self.screen_height // 2 - bh - btn_margin // 2
        y2 = self.screen_height // 2 + btn_margin // 2

        btn1 = pygame.Rect(self.screen_width // 2 - bw // 2, y1, bw, bh)  # 角色介绍
        btn2 = pygame.Rect(self.screen_width // 2 - bw // 2, y2, bw, bh)  # 目录
        back = pygame.Rect(20, 20, 60, 60)

        # 精准判断，一个点击只触发一个逻辑
        if btn1.collidepoint(pos):
            self.current_scene = "character_intro"
            self.current_char_idx = 0  # 重置角色索引
        elif btn2.collidepoint(pos):
            self.current_scene = "chapter_list"
        elif back.collidepoint(pos):
            self.current_scene = "menu"  # 回到初始菜单

    def _handle_character_intro_event(self, event):
        """角色介绍页：鼠标拖动滑动逻辑（走廊式）"""
        if not CHARACTERS:
            return

        mx, my = pygame.mouse.get_pos()

        # 1. 鼠标按下：记录初始位置
        if event.type == pygame.MOUSEBUTTONDOWN and event.button == 1:
            self.mouse_down = True
            self.last_mouse_x = mx
            self.slide_speed = 0  # 按下时重置惯性

            # 返回按钮点击
            back_btn_rect = pygame.Rect(20, 20, 60, 60)
            if back_btn_rect.collidepoint(mx, my):
                self.current_scene = "main_menu"
                # 重置滑动状态
                self.corridor_x = 0
                self.mouse_down = False

        # 2. 鼠标松开：停止拖动
        elif event.type == pygame.MOUSEBUTTONUP and event.button == 1:
            self.mouse_down = False

        # 3. 鼠标拖动：计算偏移，让走廊跟随鼠标移动
        elif event.type == pygame.MOUSEMOTION:
            if self.mouse_down:
                # 计算鼠标移动距离
                mouse_delta_x = mx - self.last_mouse_x
                # 应用到走廊偏移（反向：鼠标左拖=走廊右移，符合直觉）
                self.corridor_x += mouse_delta_x
                # 更新上一帧鼠标位置
                self.last_mouse_x = mx

        # 4. 惯性滑动（可选：提升体验，松开鼠标后继续滑动一点）
        # if not self.mouse_down and abs(self.slide_speed) > 0.1:
        #     self.corridor_x += self.slide_speed
        #     self.slide_speed *= 0.9  # 摩擦力，逐渐减速
        # else:
        #     self.slide_speed = 0
    def _handle_chapter_list_click(self, mouse_pos):
        """处理章节目录点击（修复后完整版本）"""
        # 1. 检测返回按钮
        back_button_rect = pygame.Rect(20, 20, 60, 60)
        if back_button_rect.collidepoint(mouse_pos):
            self.current_scene = "main_menu"
            # 新增：停止当前BGM，播放菜单BGM
            #self.stop_bgm()  # 先停止章节BGM
            #self.play_bgm(MENU_BGM_PATH, MENU_BGM_VOLUME)  # 切回菜单BGM
            return

        # 2. 检测章节按钮
        global current_chapter_story
        for btn in self.chapter_buttons:
            if btn["rect"].collidepoint(mouse_pos):
                # 步骤1：加载章节剧情文件
                new_chapter_story = load_chapter_story(btn["file_path"])

                # 步骤2：判断加载结果并赋值（核心：修复空列表逻辑）
                if not new_chapter_story:  # 空列表=加载失败
                    print(f"❌ 章节{btn['chapter_id']}加载失败：文件不存在/格式错误")
                    current_chapter_story = [
                        {"speaker": "系统",
                         "dialogue": "剧情文件不存在或格式错误！",
                         "char_image": "",
                         "char_pos": "left"}
                    ]
                else:  # 非空列表=加载成功
                    print(f"✅ 章节{btn['chapter_id']}加载成功，共{len(new_chapter_story)}句剧情")
                    current_chapter_story = new_chapter_story  # 关键：赋值全局变量

                # 步骤3：强制重置所有状态（避免文字覆盖）
                self.current_chapter_id = btn["chapter_id"]
                self.current_story_idx = 0  # 重置为第一句剧情
                self.char_shown = {char: False for char in self.main_chars}
                self._update_char_shown_status()

                # 步骤4：彻底重置打字机状态（核心）
                self.current_display_text = ""
                self.full_dialogue = ""
                self.text_index = 0
                self.is_text_complete = False

                # 步骤5：切换到剧情场景+播放章节BGM
                self.current_scene = "story"  # 强制切换到剧情场景（关键！）
                if btn["bgm_path"]:
                    bgm_abs_path = get_resource_path(btn["bgm_path"])
                    self.play_bgm(bgm_abs_path, btn["bgm_volume"])

                # 在步骤5之后新增：初始化CG
                if btn["bgm_path"]:
                    bgm_abs_path = get_resource_path(btn["bgm_path"])
                    self.play_bgm(bgm_abs_path, btn["bgm_volume"])
                # 新增：初始化CG（加载第一句对话的CG）
                if current_chapter_story:
                    self.full_dialogue = current_chapter_story[self.current_story_idx]["dialogue"]
                    self.current_display_text = ""
                    self.text_index = 0
                    self.is_text_complete = False
                    # 加载第一句的CG
                    self._load_cg(current_chapter_story[self.current_story_idx].get("cg_image", ""))

                if current_chapter_story:  # 确保剧情列表非空
                    self.full_dialogue = current_chapter_story[self.current_story_idx]["dialogue"]
                    self.current_display_text = ""  # 清空显示文字，让打字机从头开始
                    self.text_index = 0  # 强制从第一个字符开始
                    self.is_text_complete = False

                break  # 找到点击的按钮后退出循环

    def handle_window_resize(self, new_width, new_height):
        """处理窗口缩放 —— 修复版：不清空缓存，只重新缩放图片"""
        self.screen_width = new_width
        self.screen_height = new_height
        self.update_fonts()

        # 只重新缩放，不清空缓存！！！（核心修复）
        self.menu_bg_image = self._scale_image(self.menu_bg_raw, new_width, new_height)
        self.bg_image = self._scale_image(self.story_bg_raw, new_width, new_height)
        self.chapter_bg_image = self._scale_image(self.chapter_bg_raw, new_width, new_height)
        self.main_menu_bg_image = self._scale_image(self.main_menu_bg_raw, new_width, new_height)

        self._scale_cg(new_width, new_height)
        self.char_intro_bg_image = self._scale_image(self.char_intro_bg_raw, new_width, new_height)
        self.welcome_bg_image = self._scale_image(self.welcome_bg_raw, new_width, new_height)

        # 滑动走廊重置位置（不删）
        self.corridor_x = 0


    def _update_char_shown_status(self):
        """更新角色首次显示状态"""
        current = current_chapter_story[self.current_story_idx]
        current_speaker = current["speaker"]
        if current_speaker in self.char_shown and not self.char_shown[current_speaker]:
            self.char_shown[current_speaker] = True

    def update_typer(self):
        """更新打字机效果"""
        if not self.is_text_complete and self.text_index < len(self.full_dialogue):
            self.text_index += self.text_speed
            self.text_index = min(self.text_index, len(self.full_dialogue))
            self.current_display_text = self.full_dialogue[:self.text_index]
            if self.text_index >= len(self.full_dialogue):
                self.is_text_complete = True

    def reset_typer(self):
        """重置打字机状态（确保完整）"""
        self.current_display_text = ""
        self.full_dialogue = ""  # 新增：清空完整对话
        self.text_index = 0
        self.is_text_complete = False

    def _next_story(self):
        """推进剧情 + 场景切换 + 转场效果"""
        # if current_chapter_story and self.current_story_idx < len(current_chapter_story):
        #     current = current_chapter_story[self.current_story_idx]
        #     self.dialogue_history.append({
        #         "speaker": current["speaker"],
        #         "text": current["dialogue"]
        #     })
        if self.current_story_idx < len(current_chapter_story) - 1:
            self.current_story_idx += 1
            self._update_char_shown_status()
            self.reset_typer()
            current = current_chapter_story[self.current_story_idx]

            # ======================
            # 核心：章节内切换背景 + 转场
            # ======================
            if "bg" in current:
                bg_path = current["bg"]
                full_path = get_resource_path(bg_path)
                raw_bg = self._load_raw_image(full_path)
                if raw_bg:
                    # 转场淡出
                    fade_out(screen)

                    # 加载新背景
                    self.current_bg_image = self._scale_image(
                        raw_bg, self.screen_width, self.screen_height
                    )

                    # 转场淡入
                    fade_in(screen, self.current_bg_image)

            new_cg = current.get("cg_image", "").strip()

            if new_cg:
                # 有新CG → 先淡出再换新CG淡入
                fade_out(screen)
                self._load_cg(new_cg)
                fade_in(screen, self.current_cg_image)
            else:
                # 没写CG → 保留上一张，不做转场
                pass
            # ======================
            # 剧情中途切换BGM
            # ======================
            if "bgm" in current:
                bgm_path = get_resource_path(current["bgm"])
                bgm_vol = current.get("bgm_volume", 0.5)
                self.play_bgm(bgm_path, bgm_vol)
        else:
            # 章节结束返回目录
            self.stop_bgm()
            self.current_scene = "chapter_list"
            self.char_shown = {char: False for char in self.main_chars}
            self.reset_typer()
            self.char_cache.clear()
            self.show_cg = False
            self.current_cg_image = None
            self.cg_raw = None
            self.play_bgm(MENU_BGM_PATH, MENU_BGM_VOLUME)
    # ---------------------- 主循环 ----------------------
    def run(self):
        """游戏主循环"""
        # 启动时播放菜单BGM
        self.play_bgm(MENU_BGM_PATH, MENU_BGM_VOLUME)

        running = True
        while running:
            clock.tick(FPS)
            surf = pygame.display.get_surface()  # 统一获取画布，全局只用这一个

            # ======================
            # 【1】事件处理
            # ======================
            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    running = False

                # 窗口大小变化
                elif event.type == pygame.VIDEORESIZE:
                    self.handle_window_resize(event.w, event.h)

                # F11 全屏切换
                if event.type == pygame.KEYDOWN:
                    if event.key == pygame.K_F11:
                        if surf.get_flags() & pygame.FULLSCREEN:
                            pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT), pygame.RESIZABLE)
                        else:
                            pygame.display.set_mode((0, 0), pygame.FULLSCREEN)
                        self.handle_window_resize(pygame.display.get_window_size()[0],
                                                  pygame.display.get_window_size()[1])

                # ======================
                # 昵称输入专用事件
                # ======================
                if self.current_scene == "nick_input":
                    if event.type == pygame.KEYDOWN:
                        if event.key == pygame.K_ESCAPE:
                            self.current_scene = "menu"
                        elif event.key == pygame.K_RETURN:
                            if self.nickname.strip():
                                self.save_nickname()
                                self.current_scene = "menu"
                                self.welcome_scene = True
                        elif event.key == pygame.K_BACKSPACE:
                            self.nickname = self.nickname[:-1]

                    if event.type == pygame.TEXTINPUT:
                        if len(self.nickname) < 8:
                            self.nickname += event.text
                    continue

                # ======================
                # 欢迎界面：点击关闭
                # ======================
                if self.welcome_scene:
                    if event.type == pygame.MOUSEBUTTONDOWN:
                        self.welcome_scene = False
                        self.current_scene = "main_menu"
                    continue

                # ======================
                # 滚轮：控制历史面板滚动
                # ======================
                if event.type == pygame.MOUSEWHEEL:
                    if self.show_history and self.current_scene == "story":
                        self.history_scroll -= event.y * 30

                # ======================
                # 鼠标点击事件
                # ======================
                if event.type == pygame.MOUSEBUTTONDOWN and event.button == 1:
                    mouse_pos = event.pos

                    # 设置按钮
                    settings_rect = pygame.Rect(self.screen_width - SETTINGS_BUTTON_SIZE - 10, 10, SETTINGS_BUTTON_SIZE,
                                                SETTINGS_BUTTON_SIZE)
                    if settings_rect.collidepoint(mouse_pos):
                        self.last_scene = self.current_scene
                        self.settings_scene = True
                        continue

                    # 剧情页：历史按钮点击
                    if self.current_scene == "story":
                        history_btn_rect = pygame.Rect(20, 20, 80, 80)
                        if history_btn_rect.collidepoint(mouse_pos):
                            self.show_history = not self.show_history
                            self.history_scroll = 0
                            continue

                    # 打开历史时：点击任意位置关闭
                    if self.show_history and self.current_scene == "story":
                        self.show_history = False
                        continue

                    # 非设置界面：处理各场景点击
                    if not self.settings_scene:
                        if self.current_scene == "menu":
                            self._handle_menu_click(mouse_pos)
                        elif self.current_scene == "main_menu":
                            self._handle_main_menu_click(mouse_pos)
                        elif self.current_scene == "chapter_list":
                            self._handle_chapter_list_click(mouse_pos)

                # ======================
                # 设置界面交互
                # ======================
                if self.settings_scene:
                    self._handle_settings_event(event)
                    continue

                # ======================
                # 剧情交互（空格/点击）
                # ======================
                if self.current_scene == "story" and not self.settings_scene:
                    if event.type in (pygame.KEYDOWN, pygame.MOUSEBUTTONDOWN):
                        self.arrow_color = ARROW_LIGHT
                        if not self.is_text_complete:
                            self.current_display_text = self.full_dialogue
                            self.text_index = len(self.full_dialogue)
                            self.is_text_complete = True
                        else:
                            self._next_story()

                    if event.type in (pygame.KEYUP, pygame.MOUSEBUTTONUP):
                        self.arrow_color = ARROW_NORMAL

            # ======================
            # 【2】逻辑更新（只放更新，不放绘制）
            # ======================
            # 自动记录当前台词到历史（不重复）
            if self.current_scene == "story" and not self.settings_scene:
                if current_chapter_story and self.current_story_idx < len(current_chapter_story):
                    current_line = current_chapter_story[self.current_story_idx]
                    if not self.dialogue_history or self.dialogue_history[-1] != {
                        "speaker": current_line["speaker"],
                        "text": current_line["dialogue"]
                    }:
                        self.dialogue_history.append({
                            "speaker": current_line["speaker"],
                            "text": current_line["dialogue"]
                        })

            # 打字机效果更新
            if self.current_scene == "story" and not self.settings_scene:
                self.update_typer()

            # ======================
            # 【3】界面绘制
            # ======================
            if self.settings_scene:
                self._draw_settings()
            elif self.welcome_scene:
                self._draw_welcome()
            elif self.current_scene == "nick_input":
                self._draw_nickname_input()
            else:
                if self.current_scene == "menu":
                    self._draw_menu()
                elif self.current_scene == "main_menu":
                    self._draw_main_menu()
                elif self.current_scene == "chapter_list":
                    self._draw_chapter_list()
                elif self.current_scene == "character_intro":
                    self._draw_character_intro()
                elif self.current_scene == "story":
                    self._draw_story()

            # 全局：绘制设置按钮
            if not self.settings_scene:
                self._draw_global_settings_button()

            # ======================
            # 历史图标（左上角 80×80 + 鼠标悬浮放大）
            # ======================
            if self.current_scene == "story":
                surf = pygame.display.get_surface()
                mx, my = pygame.mouse.get_pos()

                # 基础尺寸按你写的 80x80
                base_x = 15
                base_y = 15
                base_size = 80

                # 鼠标是否悬浮
                hist_btn_rect = pygame.Rect(base_x, base_y, base_size, base_size)
                is_hover = hist_btn_rect.collidepoint((mx, my))

                # 悬浮放大效果
                icon_size = base_size + 8 if is_hover else base_size
                draw_x = base_x - (icon_size - base_size) // 2
                draw_y = base_y - (icon_size - base_size) // 2

                try:
                    icon = pygame.image.load("assets/icons/history_icon.png").convert_alpha()
                    icon = pygame.transform.smoothscale(icon, (icon_size, icon_size))
                    surf.blit(icon, (draw_x, draw_y))
                except:
                    # 图片找不到时的兜底按钮
                    pygame.draw.circle(surf,
                                       (100, 149, 237) if is_hover else (70, 130, 180),
                                       (base_x + base_size // 2, base_y + base_size // 2),
                                       icon_size // 2
                                       )

            # ======================
            # 对话历史面板（带边界+裁剪）
            # ======================
            if self.show_history and self.current_scene == "story":
                # 背景遮罩
                mask = pygame.Surface((self.screen_width, self.screen_height))
                mask.set_alpha(200)
                mask.fill((0, 0, 0))
                surf.blit(mask, (0, 0))

                # 面板位置
                panel_w = int(self.screen_width * 0.8)
                panel_h = int(self.screen_height * 0.7)
                panel_x = (self.screen_width - panel_w) // 2
                panel_y = (self.screen_height - panel_h) // 2
                panel_rect = pygame.Rect(panel_x, panel_y, panel_w, panel_h)

                # 内容区域
                padding = 20
                content_rect = pygame.Rect(panel_x + padding, panel_y + 70, panel_w - padding * 2, panel_h - 90)

                # 绘制面板
                pygame.draw.rect(surf, (40, 40, 60), panel_rect, border_radius=15)
                pygame.draw.rect(surf, (200, 200, 200), panel_rect, 3, border_radius=15)

                # 标题
                title_font = self._get_support_chinese_font(int(panel_h * 0.08))
                surf.blit(title_font.render("对话历史", True, (255, 255, 255)), (panel_x + 20, panel_y + 15))
                tip = self.hint_font.render("点击空白处关闭", True, (180, 180, 180))
                surf.blit(tip, (panel_x + panel_w - tip.get_width() - 15, panel_y + 30))

                # 计算总高度，限制滚动
                text_font = self._get_support_chinese_font(int(panel_h * 0.045))
                line_height = 30
                total_height = 0
                for msg in self.dialogue_history:
                    name_w = text_font.size(f"{msg['speaker']}：")[0]
                    w, h = text_font.size(msg['text'])
                    total_height += line_height * ((name_w + w) // (content_rect.width) + 1) + 5

                # 滚动边界
                max_scroll = max(0, total_height - content_rect.height)
                self.history_scroll = max(0, min(self.history_scroll, max_scroll))

                # 裁剪绘制
                surf.set_clip(content_rect)
                current_y = content_rect.top - self.history_scroll
                for msg in self.dialogue_history:
                    name_surf = text_font.render(f"{msg['speaker']}：", True, (255, 200, 100))
                    surf.blit(name_surf, (content_rect.left, current_y))
                    name_w = name_surf.get_width()
                    line = ""
                    for c in msg["text"]:
                        if text_font.size(line + c)[0] < content_rect.width - name_w:
                            line += c
                        else:
                            surf.blit(text_font.render(line, True, (255, 255, 255)),
                                      (content_rect.left + name_w, current_y))
                            current_y += line_height
                            line = c
                    if line:
                        surf.blit(text_font.render(line, True, (255, 255, 255)),
                                  (content_rect.left + name_w, current_y))
                    current_y += line_height + 5
                surf.set_clip(None)

            pygame.display.flip()

        # 退出
        self.stop_bgm()
        pygame.quit()
        sys.exit()
if __name__ == "__main__":
    game = GameScene()
    game.run()