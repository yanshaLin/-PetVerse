"""
🐾 PetVerse - 校园动物社区
记录校园动物 · 闲置交换 · 爱心传递 · 留言板
"""

import sys
import os
sys.path.append(os.path.dirname(os.path.abspath(__file__)))
import streamlit as st
import base64
from datetime import datetime

# ============ 导入样式和功能模块 ============
from functions import style
from functions import (
    添加动物记录, 删除动物记录, 显示动物卡片带互动,
    添加闲置物品, 删除闲置物品, 显示闲置卡片带互动,
    添加留言, 删除留言, 显示留言卡片带互动,
    初始化点赞状态
)

# ============ 应用样式 ============
style.应用样式()

# ============ 页面配置 ============
st.set_page_config(
    page_title="🐾 PetVerse 校园动物社区",
    page_icon="🐾",
    layout="wide"
)

# ============ 初始化数据 ============
if '动物记录' not in st.session_state:
    st.session_state.动物记录 = []
if '闲置物品' not in st.session_state:
    st.session_state.闲置物品 = []
if '用户' not in st.session_state:
    st.session_state.用户 = "同学"
if '发布成功' not in st.session_state:
    st.session_state.发布成功 = False
if '发布类型' not in st.session_state:
    st.session_state.发布类型 = ""
if '留言板' not in st.session_state:
    st.session_state.留言板 = []
if '评论' not in st.session_state:
    st.session_state.评论 = {}
if '点赞状态' not in st.session_state:
    st.session_state.点赞状态 = {}
if '留言点赞' not in st.session_state:
    st.session_state.留言点赞 = {}
if '留言评论' not in st.session_state:
    st.session_state.留言评论 = {}

# ============ 模拟初始数据 ============
def 获取初始动物():
    return [
        {'id': 1, '名称': '橘橘', '类别': '猫', '地点': '图书馆门口', '描述': '超粘人的橘猫，喜欢晒太阳', 
         '时间': '2024-01-15 14:30', '发现人': '小明', '照片': '🐱', '照片数据': None, '点赞数': 2},
        {'id': 2, '名称': '小花', '类别': '猫', '地点': '食堂后门', '描述': '三花猫，有点胆小但很可爱', 
         '时间': '2024-01-14 17:20', '发现人': '小红', '照片': '🐈', '照片数据': None, '点赞数': 1},
    ]

def 获取初始闲置():
    return [
        {'id': 1, '名称': '猫粮 2kg', '类型': '出闲置', '分类': '食品', '新旧': '9成新', '价格': '免费', 
         '描述': '猫咪不爱吃这个口味，还剩大半袋', '是否临期': '否', '到期日': '2025-06-30',
         '发布人': '小明', '时间': '2024-01-15', '图片': '🍖', '联系方式': '微信: xiaoming', '照片数据': None,
         '额外信息': {}, '点赞数': 3},
        {'id': 2, '名称': '求收养小橘猫', '类型': '求收养', '分类': '动物', '新旧': '-', '价格': '免费', 
         '描述': '在图书馆门口捡到的小橘猫，很乖很亲人', '是否临期': '否', '到期日': '-',
         '发布人': '小刚', '时间': '2024-01-16', '图片': '🐱', '联系方式': '电话: 138xxxx', '照片数据': None,
         '额外信息': {'动物种类': '猫', '年龄': '约2个月', '性别': '公', '健康状况': '健康', '性格': '亲人温顺'}, '点赞数': 5},
    ]

def 获取初始留言():
    return [
        {'id': 1, '用户': '小明', '内容': '欢迎大家来到PetVerse！🐾 一起记录校园里的小动物吧', '时间': '2024-01-15 10:00', '点赞数': 5},
        {'id': 2, '用户': '小红', '内容': '今天在图书馆门口看到一只小橘猫，好可爱！有人一起去看吗？', '时间': '2024-01-15 11:30', '点赞数': 3},
        {'id': 3, '用户': '小刚', '内容': '有没有人想一起喂猫？我这有猫粮', '时间': '2024-01-15 14:00', '点赞数': 2},
    ]

if not st.session_state.动物记录:
    st.session_state.动物记录 = 获取初始动物()
if not st.session_state.闲置物品:
    st.session_state.闲置物品 = 获取初始闲置()
if not st.session_state.留言板:
    st.session_state.留言板 = 获取初始留言()

# ============ 初始化点赞状态 ============
初始化点赞状态()

# ============ 工具函数 ============
def 图片转base64(图片文件):
    if 图片文件 is not None:
        bytes_data = 图片文件.getvalue()
        base64_str = base64.b64encode(bytes_data).decode('utf-8')
        return base64_str
    return None

# ============ 侧边栏 ============
with st.sidebar:
    st.markdown('<div class="sidebar-title">🐾 PetVerse</div>', unsafe_allow_html=True)
    st.markdown('<div class="sidebar-sub">🏫 校园动物社区</div>', unsafe_allow_html=True)
    st.markdown("---")
    
    昵称 = st.text_input("👤 你的称呼", value=st.session_state.用户, placeholder="输入你的名字或昵称...")
    if 昵称:
        st.session_state.用户 = 昵称
    
    st.markdown("---")
    
    页面 = st.radio(
        "📋 功能",
        ["🏠 首页", "🐾 校园动物", "📦 闲置交换", "💬 留言板", "❤️ 我的发布"],
        index=0
    )
    
    st.markdown("---")
    
    动物数 = len(st.session_state.动物记录)
    闲置数 = len(st.session_state.闲置物品)
    留言数 = len(st.session_state.留言板)
    
    st.markdown(f"""
    <div style="background:white; border-radius:14px; padding:14px; border:1px solid #f0ebe4;">
        <div style="display:flex; justify-content:space-between; padding:4px 0;">
            <span style="color:#8a7a6a;">🐾 动物</span>
            <span style="font-weight:600; color:#4a3728;">{动物数}</span>
        </div>
        <div style="display:flex; justify-content:space-between; padding:4px 0;">
            <span style="color:#8a7a6a;">📦 闲置</span>
            <span style="font-weight:600; color:#4a3728;">{闲置数}</span>
        </div>
        <div style="display:flex; justify-content:space-between; padding:4px 0;">
            <span style="color:#8a7a6a;">💬 留言</span>
            <span style="font-weight:600; color:#4a3728;">{留言数}</span>
        </div>
    </div>
    """, unsafe_allow_html=True)
    
    st.caption(f"👤 当前：{st.session_state.用户}")

# ============ 1. 首页 ============
if 页面 == "🏠 首页":
    st.markdown('<div class="main-title">🐾 PetVerse <span>校园</span></div>', unsafe_allow_html=True)
    st.markdown('<div class="sub-caption">🏫 记录校园动物 · 闲置交换 · 爱心传递</div>', unsafe_allow_html=True)
    
    st.markdown("---")
    
    动物数 = len(st.session_state.动物记录)
    闲置数 = len(st.session_state.闲置物品)
    免费数 = len([i for i in st.session_state.闲置物品 if i['价格'] == '免费'])
    参与人数 = len(set([a['发现人'] for a in st.session_state.动物记录] + [i['发布人'] for i in st.session_state.闲置物品] + [m['用户'] for m in st.session_state.留言板]))
    
    style.显示统计卡片(动物数, 闲置数, 免费数, 参与人数)
    
    st.markdown("---")
    
    col1, col2 = st.columns(2)
    
    with col1:
        st.markdown("#### 🐾 最近发现")
        for a in st.session_state.动物记录[-3:][::-1]:
            style.显示动物卡片(a)
            if a['照片数据']:
                try:
                    st.image(f"data:image/jpeg;base64,{a['照片数据']}", width=200)
                except:
                    pass
    
    with col2:
        st.markdown("#### 📦 最新闲置")
        for item in st.session_state.闲置物品[-3:][::-1]:
            style.显示闲置卡片(item)
            if item['照片数据']:
                try:
                    st.image(f"data:image/jpeg;base64,{item['照片数据']}", width=200)
                except:
                    pass

# ============ 2. 校园动物 ============
elif 页面 == "🐾 校园动物":
    st.markdown('<div class="main-title">🐾 校园动物</div>', unsafe_allow_html=True)
    st.markdown('<div class="sub-caption">📝 记录你在校园里遇到的动物，可以上传照片</div>', unsafe_allow_html=True)
    
    with st.expander("➕ 记录新发现的动物", expanded=False):
        if st.session_state.发布成功 and st.session_state.发布类型 == "动物":
            st.success(f"✅ 已成功记录！")
            st.session_state.发布成功 = False
            st.session_state.发布类型 = ""
        
        col1, col2 = st.columns(2)
        with col1:
            名称 = st.text_input("动物名字 *", placeholder="橘橘/旺财...", key="animal_name")
            类别 = st.text_input("动物类别 *", placeholder="猫/狗/兔子...", key="animal_category")
            地点 = st.text_input("发现地点 *", placeholder="图书馆门口/操场...", key="animal_location")
        with col2:
            描述 = st.text_area("描述", placeholder="外貌、性格特征...", height=100, key="animal_desc")
            照片表情 = st.selectbox("选择表情", ["🐱", "🐕", "🐰", "🐦", "🐹", "🐢", "🦊", "🐾", "🐿️", "🦔", "🐨", "🦝"], key="animal_emoji")
            上传照片 = st.file_uploader("📸 上传照片（可选）", type=['jpg', 'jpeg', 'png', 'gif'], key="animal_photo")
        
        if st.button("📝 记录这只动物", use_container_width=True, key="animal_submit"):
            if 名称 and 类别 and 地点:
                照片数据 = 图片转base64(上传照片)
                添加动物记录(名称, 类别, 地点, 描述, st.session_state.用户, 照片表情, 照片数据)
                st.session_state.发布成功 = True
                st.session_state.发布类型 = "动物"
                st.rerun()
            else:
                st.warning("请填写名称、类别和地点（带*的必填）")
    
    st.markdown("---")
    
    col1, col2, col3 = st.columns(3)
    with col1:
        所有类别 = list(set([a['类别'] for a in st.session_state.动物记录]))
        类别选项 = ["全部"] + 所有类别
        类别筛选 = st.selectbox("按类别筛选", 类别选项)
    with col2:
        搜索地点 = st.text_input("🔍 按地点搜索", placeholder="图书馆/操场...")
    with col3:
        排序方式 = st.selectbox("排序", ["最新发现", "名称", "地点", "类别"])
    
    显示列表 = st.session_state.动物记录.copy()
    if 类别筛选 != "全部":
        显示列表 = [a for a in 显示列表 if a['类别'] == 类别筛选]
    if 搜索地点:
        显示列表 = [a for a in 显示列表 if 搜索地点 in a['地点']]
    
    if 排序方式 == "名称":
        显示列表 = sorted(显示列表, key=lambda x: x['名称'])
    elif 排序方式 == "地点":
        显示列表 = sorted(显示列表, key=lambda x: x['地点'])
    elif 排序方式 == "类别":
        显示列表 = sorted(显示列表, key=lambda x: x['类别'])
    else:
        显示列表 = sorted(显示列表, key=lambda x: x['id'], reverse=True)
    
    st.caption(f"共 {len(显示列表)} 只动物")
    
    for a in 显示列表:
        col1, col2 = st.columns([5, 1])
        with col1:
            显示动物卡片带互动(a)
        with col2:
            if a['发现人'] == st.session_state.用户:
                if st.button("🗑️", key=f"del_animal_{a['id']}"):
                    删除动物记录(a['id'])
                    st.rerun()

# ============ 3. 闲置交换 ============
elif 页面 == "📦 闲置交换":
    st.markdown('<div class="main-title">📦 闲置交换</div>', unsafe_allow_html=True)
    st.markdown('<div class="sub-caption">🔄 出闲置 · 收物 · 代养 · 求收养 · 想收养</div>', unsafe_allow_html=True)
    
    with st.expander("📌 发布类型说明", expanded=False):
        st.markdown("""
        - 🏷️ **出闲置**：出售或赠送闲置的宠物用品
        - 🛒 **收物**：求购需要的宠物用品
        - 🐾 **代养**：找人帮忙照顾宠物
        - 🏠 **求收养**：为流浪动物找家
        - ❤️ **想收养**：想领养一只动物
        """)
    
    with st.expander("➕ 发布信息", expanded=False):
        if st.session_state.发布成功 and st.session_state.发布类型 == "闲置":
            st.success(f"✅ 已成功发布闲置物品！")
            st.session_state.发布成功 = False
            st.session_state.发布类型 = ""
        
        col1, col2 = st.columns(2)
        with col1:
            发布类型 = st.selectbox("发布类型 *", ["出闲置", "收物", "代养", "求收养", "想收养"], key="item_type")
            物品名称 = st.text_input("标题 *", placeholder="猫粮/求收养小猫...", key="item_name")
            联系方式 = st.text_input("联系方式 *", placeholder="微信/QQ/电话...", key="item_contact")
        with col2:
            图片 = st.selectbox("图标", ["🍖", "🎾", "🚽", "🥫", "🧸", "🦴", "🐾", "🎁", "🧶", "🫙", "🐱", "🐕", "🐰"], key="item_icon")
            上传照片 = st.file_uploader("📸 上传照片（可选）", type=['jpg', 'jpeg', 'png', 'gif'], key="item_photo")
        
        额外信息 = {}
        
        if 发布类型 == "出闲置":
            st.markdown("---")
            st.caption("📦 出闲置信息")
            col1, col2, col3 = st.columns(3)
            with col1:
                分类 = st.selectbox("分类", ["食品", "玩具", "用具", "其他"], key="item_category")
            with col2:
                新旧 = st.selectbox("新旧程度", ["全新", "9成新", "8成新", "7成新", "5成新"], key="item_new")
            with col3:
                价格 = st.text_input("价格", placeholder="免费 或 10元", key="item_price")
            是否临期 = st.selectbox("是否临期（食品类）", ["否", "是"], key="item_expire")
            if 是否临期 == "是":
                到期日 = st.text_input("到期日期", placeholder="2025-06-30", key="item_expire_date")
            else:
                到期日 = "-"
            物品描述 = st.text_area("描述 *", placeholder="物品状态、为什么出、注意事项...", key="item_desc")
            额外信息 = {'分类': 分类, '新旧': 新旧, '价格': 价格, '是否临期': 是否临期, '到期日': 到期日}
        
        elif 发布类型 == "收物":
            st.markdown("---")
            st.caption("🛒 收物信息")
            col1, col2 = st.columns(2)
            with col1:
                想收什么 = st.text_input("想收什么 *", placeholder="猫粮/猫砂盆/玩具...", key="item_want")
                品牌要求 = st.text_input("品牌要求（可选）", placeholder="皇家/渴望/无要求...", key="item_brand")
            with col2:
                预算 = st.text_input("预算 *", placeholder="50元以内/100元左右...", key="item_budget")
                新旧要求 = st.selectbox("新旧要求", ["不限", "全新", "9成新", "8成新", "7成新"], key="item_new_require")
            物品描述 = st.text_area("详细说明 *", placeholder="为什么需要、具体要求...", key="item_desc")
            额外信息 = {'想收什么': 想收什么, '品牌要求': 品牌要求, '预算': 预算, '新旧要求': 新旧要求}
        
        elif 发布类型 == "代养":
            st.markdown("---")
            st.caption("🐾 代养信息")
            col1, col2 = st.columns(2)
            with col1:
                动物种类 = st.text_input("动物种类 *", placeholder="猫/狗/兔子...", key="item_species")
                动物名字 = st.text_input("动物名字", placeholder="橘橘/旺财...", key="item_pet_name")
                代养时间 = st.text_input("代养时间 *", placeholder="2024-07-01 至 2024-07-07", key="item_time")
            with col2:
                动物年龄 = st.text_input("动物年龄", placeholder="2岁/3个月...", key="item_age")
                动物性格 = st.text_input("动物性格 *", placeholder="温顺/活泼/胆小...", key="item_character")
                特殊需求 = st.text_area("特殊需求", placeholder="需要喂药/每天遛狗...", key="item_need")
            物品描述 = st.text_area("详细说明 *", placeholder="为什么需要代养、注意事项...", key="item_desc")
            额外信息 = {'动物种类': 动物种类, '动物名字': 动物名字, '代养时间': 代养时间, 
                       '动物年龄': 动物年龄, '动物性格': 动物性格, '特殊需求': 特殊需求}
        
        elif 发布类型 == "求收养":
            st.markdown("---")
            st.caption("🏠 求收养信息")
            col1, col2 = st.columns(2)
            with col1:
                动物种类 = st.text_input("动物种类 *", placeholder="猫/狗/兔子...", key="item_species")
                动物名字 = st.text_input("动物名字（如有）", placeholder="橘橘/旺财...", key="item_pet_name")
                发现地点 = st.text_input("发现地点 *", placeholder="图书馆门口/操场...", key="item_location")
            with col2:
                估计年龄 = st.text_input("估计年龄 *", placeholder="约2个月/约1岁...", key="item_age")
                性别 = st.selectbox("性别", ["未知", "公", "母"], key="item_gender")
                健康状况 = st.text_input("健康状况 *", placeholder="健康/有伤/已驱虫...", key="item_health")
            性格描述 = st.text_area("性格描述 *", placeholder="亲人/胆小/活泼...", key="item_character")
            物品描述 = st.text_area("详细说明 *", placeholder="捡到的时间、经过...", key="item_desc")
            额外信息 = {'动物种类': 动物种类, '动物名字': 动物名字, '发现地点': 发现地点,
                       '估计年龄': 估计年龄, '性别': 性别, '健康状况': 健康状况, '性格描述': 性格描述}
        
        elif 发布类型 == "想收养":
            st.markdown("---")
            st.caption("❤️ 想收养信息")
            col1, col2 = st.columns(2)
            with col1:
                想收养种类 = st.text_input("想收养的动物种类 *", placeholder="猫/狗/兔子...", key="item_species")
                偏好年龄 = st.text_input("偏好年龄", placeholder="幼年/成年/都可以", key="item_age")
            with col2:
                居住环境 = st.text_input("居住环境 *", placeholder="宿舍/校外租房/家里...", key="item_environment")
                饲养经验 = st.text_input("饲养经验", placeholder="有/无/养过猫...", key="item_experience")
            收养理由 = st.text_area("为什么想收养 *", placeholder="喜欢动物/想给流浪动物一个家...", key="item_reason")
            物品描述 = st.text_area("其他说明", placeholder="对动物的要求...", key="item_desc")
            额外信息 = {'想收养种类': 想收养种类, '偏好年龄': 偏好年龄, 
                       '居住环境': 居住环境, '饲养经验': 饲养经验, '收养理由': 收养理由}
        
        if st.button("📤 发布", use_container_width=True, key="item_submit"):
            if 物品名称 and 联系方式 and 物品描述:
                照片数据 = 图片转base64(上传照片)
                if 发布类型 == "出闲置":
                    分类值, 新旧值, 价格值, 是否临期值, 到期日值 = 额外信息.get('分类', '其他'), 额外信息.get('新旧', '全新'), 额外信息.get('价格', '免费'), 额外信息.get('是否临期', '否'), 额外信息.get('到期日', '-')
                elif 发布类型 == "收物":
                    分类值, 新旧值, 价格值, 是否临期值, 到期日值 = "求购", 额外信息.get('新旧要求', '不限'), 额外信息.get('预算', '未说明'), "否", "-"
                else:
                    分类值, 新旧值, 价格值, 是否临期值, 到期日值 = "动物", "-", "免费", "否", "-"
                添加闲置物品(物品名称, 发布类型, 分类值, 新旧值, 价格值, 物品描述, 是否临期值, 到期日值, st.session_state.用户, 图片, 联系方式, 照片数据, 额外信息)
                st.session_state.发布成功 = True
                st.session_state.发布类型 = "闲置"
                st.rerun()
            else:
                st.warning("请填写所有带*的必填项")
    
    st.markdown("---")
    
    col1, col2, col3, col4, col5 = st.columns(5)
    with col1:
        类型筛选 = st.selectbox("发布类型", ["全部", "出闲置", "收物", "代养", "求收养", "想收养"])
    with col2:
        分类筛选 = st.selectbox("分类", ["全部", "食品", "玩具", "用具", "其他", "动物", "求购"])
    with col3:
        价格筛选 = st.selectbox("价格", ["全部", "免费", "有价"])
    with col4:
        临期筛选 = st.selectbox("临期", ["全部", "是", "否"])
    with col5:
        排序 = st.selectbox("排序", ["最新发布", "名称"])
    
    显示列表 = st.session_state.闲置物品.copy()
    if 类型筛选 != "全部":
        显示列表 = [i for i in 显示列表 if i['类型'] == 类型筛选]
    if 分类筛选 != "全部":
        显示列表 = [i for i in 显示列表 if i['分类'] == 分类筛选]
    if 价格筛选 == "免费":
        显示列表 = [i for i in 显示列表 if i['价格'] == '免费']
    elif 价格筛选 == "有价":
        显示列表 = [i for i in 显示列表 if i['价格'] != '免费']
    if 临期筛选 != "全部":
        显示列表 = [i for i in 显示列表 if i['是否临期'] == 临期筛选]
    if 排序 == "名称":
        显示列表 = sorted(显示列表, key=lambda x: x['名称'])
    else:
        显示列表 = sorted(显示列表, key=lambda x: x['id'], reverse=True)
    
    st.caption(f"找到 {len(显示列表)} 条信息")
    
    for item in 显示列表:
        col1, col2 = st.columns([5, 1])
        with col1:
            显示闲置卡片带互动(item)
        with col2:
            if item['发布人'] == st.session_state.用户:
                if st.button("🗑️", key=f"del_item_{item['id']}"):
                    删除闲置物品(item['id'])
                    st.rerun()

# ============ 4. 留言板 ============
elif 页面 == "💬 留言板":
    st.markdown('<div class="main-title">💬 留言板</div>', unsafe_allow_html=True)
    st.markdown('<div class="sub-caption">📝 自由交流 · 分享 · 提问 · 大家一起讨论</div>', unsafe_allow_html=True)
    
    with st.expander("✏️ 发布留言", expanded=False):
        with st.form("留言表单"):
            留言内容 = st.text_area("说说你想说什么...", height=80, placeholder="分享你的想法、提问、找搭子、约一起喂猫...")
            if st.form_submit_button("📤 发布留言", use_container_width=True):
                if 留言内容:
                    添加留言(st.session_state.用户, 留言内容)
                    st.success("✅ 留言发布成功！")
                    st.rerun()
                else:
                    st.warning("请写点内容再发布")
    
    st.markdown("---")
    
    st.caption(f"共 {len(st.session_state.留言板)} 条留言")
    
    for m in st.session_state.留言板[::-1]:
        显示留言卡片带互动(m)
        st.markdown("---")

# ============ 5. 我的发布 ============
elif 页面 == "❤️ 我的发布":
    st.markdown('<div class="main-title">❤️ 我的发布</div>', unsafe_allow_html=True)
    st.caption(f"👤 {st.session_state.用户} 发布的内容")
    
    我的动物 = [a for a in st.session_state.动物记录 if a['发现人'] == st.session_state.用户]
    我的闲置 = [i for i in st.session_state.闲置物品 if i['发布人'] == st.session_state.用户]
    我的留言 = [m for m in st.session_state.留言板 if m['用户'] == st.session_state.用户]
    
    tab1, tab2, tab3 = st.tabs([f"🐾 动物 ({len(我的动物)})", f"📦 闲置 ({len(我的闲置)})", f"💬 留言 ({len(我的留言)})"])
    
    with tab1:
        if 我的动物:
            for a in 我的动物:
                col1, col2 = st.columns([5, 1])
                with col1:
                    style.显示动物卡片(a)
                    if a['照片数据']:
                        try:
                            st.image(f"data:image/jpeg;base64,{a['照片数据']}", width=150)
                        except:
                            pass
                with col2:
                    if st.button("🗑️ 删除", key=f"my_del_animal_{a['id']}"):
                        删除动物记录(a['id'])
                        st.rerun()
        else:
            st.info("还没有记录过动物")
    
    with tab2:
        if 我的闲置:
            for item in 我的闲置:
                col1, col2 = st.columns([5, 1])
                with col1:
                    style.显示闲置卡片(item)
                    if item['照片数据']:
                        try:
                            st.image(f"data:image/jpeg;base64,{item['照片数据']}", width=150)
                        except:
                            pass
                with col2:
                    if st.button("🗑️ 删除", key=f"my_del_item_{item['id']}"):
                        删除闲置物品(item['id'])
                        st.rerun()
        else:
            st.info("还没有发布过闲置")
    
    with tab3:
        if 我的留言:
            for m in 我的留言:
                col1, col2 = st.columns([5, 1])
                with col1:
                    st.markdown(f"""
                    <div class="content-card">
                        <div style="display:flex; align-items:center; gap:8px; flex-wrap:wrap;">
                            <span style="font-weight:600;">👤 {m['用户']}</span>
                            <span style="color:#b8aaa0; font-size:0.8rem;">{m['时间']}</span>
                        </div>
                        <div style="color:#6a5a4a; font-size:1rem; margin-top:6px;">{m['内容']}</div>
                        <div style="color:#b8aaa0; font-size:0.8rem; margin-top:4px;">❤️ {m.get('点赞数', 0)}</div>
                    </div>
                    """, unsafe_allow_html=True)
                with col2:
                    if st.button("🗑️ 删除", key=f"my_del_msg_{m['id']}"):
                        删除留言(m['id'])
                        st.rerun()
        else:
            st.info("还没有发布过留言")

# ============ 页脚 ============
style.显示页脚()