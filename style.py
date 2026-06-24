"""
🐾 PetVerse - 界面样式文件
所有CSS样式集中管理
"""

import streamlit as st

def 应用样式():
    """应用所有自定义CSS样式"""
    
    st.markdown("""
    <style>
        /* ===== 全局 ===== */
        .stApp {
            background: #faf7f2;
        }
        
        /* ===== 标题 ===== */
        .main-title {
            font-size: 2rem;
            font-weight: 700;
            color: #4a3728;
            display: flex;
            align-items: center;
            gap: 10px;
            padding: 10px 0;
        }
        .main-title span {
            background: #ff8a5c;
            color: white;
            font-size: 0.8rem;
            padding: 2px 14px;
            border-radius: 20px;
        }
        .sub-caption {
            color: #8a7a6a;
            font-size: 0.95rem;
            margin-bottom: 20px;
        }
        
        /* ===== 统计卡片 ===== */
        .stat-card {
            background: white;
            border-radius: 16px;
            padding: 18px 20px;
            text-align: center;
            box-shadow: 0 2px 12px rgba(0,0,0,0.05);
            border: 1px solid #f0ebe4;
            transition: 0.2s;
        }
        .stat-card:hover {
            transform: translateY(-2px);
            box-shadow: 0 6px 20px rgba(0,0,0,0.08);
        }
        .stat-number {
            font-size: 1.8rem;
            font-weight: 700;
            color: #4a3728;
        }
        .stat-label {
            font-size: 0.85rem;
            color: #8a7a6a;
            margin-top: 2px;
        }
        .stat-icon {
            font-size: 1.5rem;
        }
        
        /* ===== 内容卡片 ===== */
        .content-card {
            background: white;
            border-radius: 16px;
            padding: 16px 18px;
            margin-bottom: 12px;
            box-shadow: 0 2px 12px rgba(0,0,0,0.04);
            border: 1px solid #f0ebe4;
            transition: 0.2s;
        }
        .content-card:hover {
            box-shadow: 0 4px 20px rgba(0,0,0,0.08);
        }
        
        /* ===== 标签 ===== */
        .tag {
            display: inline-block;
            padding: 2px 14px;
            border-radius: 20px;
            font-size: 0.75rem;
            font-weight: 500;
            margin-right: 6px;
        }
        .tag-orange { background: #ffede5; color: #d96c3a; }
        .tag-green { background: #e6f5ed; color: #2d8f6f; }
        .tag-blue { background: #e5edf5; color: #3a6d8f; }
        .tag-red { background: #f5e5e5; color: #8f3a3a; }
        .tag-purple { background: #ede5f5; color: #6d3a8f; }
        .tag-gray { background: #f0f0f0; color: #666; }
        
        /* ===== 侧边栏 ===== */
        .css-1d391kg {
            background: #faf7f2;
            border-right: 1px solid #f0ebe4;
        }
        .sidebar-title {
            font-size: 1.3rem;
            font-weight: 700;
            color: #4a3728;
            padding: 10px 0 5px 0;
        }
        .sidebar-sub {
            color: #8a7a6a;
            font-size: 0.85rem;
        }
        
        /* ===== 按钮 ===== */
        .stButton > button {
            border-radius: 30px !important;
            font-weight: 500 !important;
            background: #ff8a5c !important;
            color: white !important;
            border: none !important;
            transition: 0.2s !important;
        }
        .stButton > button:hover {
            background: #e87a4e !important;
            transform: translateY(-1px);
            box-shadow: 0 4px 15px rgba(255,138,92,0.3) !important;
        }
        
        /* ===== 输入框 ===== */
        .stTextInput > div > div > input,
        .stTextArea > div > div > textarea {
            border-radius: 12px !important;
            border: 1px solid #e8e0d8 !important;
            background: white !important;
            font-size: 0.95rem !important;
        }
        .stTextInput > div > div > input:focus,
        .stTextArea > div > div > textarea:focus {
            border-color: #ff8a5c !important;
            box-shadow: 0 0 0 3px rgba(255,138,92,0.12) !important;
        }
        
        /* ===== 选择框 ===== */
        .stSelectbox > div > div {
            border-radius: 12px !important;
            border: 1px solid #e8e0d8 !important;
        }
        
        /* ===== 文件上传 ===== */
        .stFileUploader > div {
            border-radius: 12px !important;
            border: 2px dashed #e8e0d8 !important;
            background: #faf8f6 !important;
            padding: 10px !important;
        }
        .stFileUploader > div:hover {
            border-color: #ff8a5c !important;
        }
        
        /* ===== 分割线 ===== */
        hr {
            border: none;
            border-top: 2px solid #f0ebe4;
            margin: 20px 0;
        }
        
        /* ===== 侧边栏Radio ===== */
        .stRadio > div > label {
            padding: 6px 16px !important;
            border-radius: 30px !important;
            transition: 0.2s !important;
            font-weight: 500 !important;
        }
        .stRadio > div > label:hover {
            background: #f5f0eb !important;
        }
        
        /* ===== Expander ===== */
        .streamlit-expanderHeader {
            border-radius: 14px !important;
            background: white !important;
            border: 1px solid #f0ebe4 !important;
            font-weight: 500 !important;
        }
        .streamlit-expanderHeader:hover {
            border-color: #ff8a5c !important;
        }
        
        /* ===== 页脚 ===== */
        .footer {
            text-align: center;
            color: #b8aaa0;
            font-size: 0.8rem;
            padding: 20px 0 10px 0;
            border-top: 1px solid #f0ebe4;
            margin-top: 30px;
        }
        
        /* ===== 响应式 ===== */
        @media (max-width: 768px) {
            .main-title {
                font-size: 1.6rem;
            }
            .stat-number {
                font-size: 1.4rem;
            }
        }
    </style>
    """, unsafe_allow_html=True)


def 显示页脚():
    """显示页脚"""
    st.markdown("""
    <div class="footer">
        🐾 PetVerse 校园动物社区 · 用爱记录每一只小动物
    </div>
    """, unsafe_allow_html=True)


def 显示统计卡片(动物数, 闲置数, 免费数, 参与人数):
    """显示统计卡片"""
    col1, col2, col3, col4 = st.columns(4)
    with col1:
        st.markdown(f"""
        <div class="stat-card">
            <div class="stat-icon">🐾</div>
            <div class="stat-number">{动物数}</div>
            <div class="stat-label">校园动物</div>
        </div>
        """, unsafe_allow_html=True)
    with col2:
        st.markdown(f"""
        <div class="stat-card">
            <div class="stat-icon">📦</div>
            <div class="stat-number">{闲置数}</div>
            <div class="stat-label">闲置物品</div>
        </div>
        """, unsafe_allow_html=True)
    with col3:
        st.markdown(f"""
        <div class="stat-card">
            <div class="stat-icon">🎁</div>
            <div class="stat-number">{免费数}</div>
            <div class="stat-label">免费物品</div>
        </div>
        """, unsafe_allow_html=True)
    with col4:
        st.markdown(f"""
        <div class="stat-card">
            <div class="stat-icon">👥</div>
            <div class="stat-number">{参与人数}</div>
            <div class="stat-label">参与同学</div>
        </div>
        """, unsafe_allow_html=True)


def 显示动物卡片(动物):
    """显示动物卡片"""
    with st.container():
        st.markdown(f"""
        <div class="content-card">
            <div style="display:flex; align-items:center; gap:8px; flex-wrap:wrap;">
                <span style="font-size:1.5rem;">{动物.get('照片', '🐾')}</span>
                <span style="font-weight:600; font-size:1.1rem;">{动物.get('名称', '')}</span>
                <span class="tag tag-orange">{动物.get('类别', '')}</span>
                <span style="color:#b8aaa0; font-size:0.8rem; margin-left:auto;">{动物.get('时间', '')}</span>
            </div>
            <div style="color:#8a7a6a; font-size:0.9rem; margin-top:4px;">📍 {动物.get('地点', '')}</div>
            <div style="color:#6a5a4a; font-size:0.95rem; margin-top:4px;">{动物.get('描述', '')}</div>
            <div style="color:#b8aaa0; font-size:0.8rem; margin-top:4px;">👤 发现人：{动物.get('发现人', '')}</div>
        </div>
        """, unsafe_allow_html=True)


def 显示闲置卡片(物品):
    """显示闲置卡片"""
    价格标签 = "🆓 免费" if 物品.get('价格') == '免费' else f"💰 {物品.get('价格', '')}"
    类型标签 = 获取类型标签(物品.get('类型', ''))
    
    with st.container():
        st.markdown(f"""
        <div class="content-card">
            <div style="display:flex; align-items:center; gap:8px; flex-wrap:wrap;">
                <span style="font-size:1.2rem;">{物品.get('图片', '📦')}</span>
                <span style="font-weight:600;">{物品.get('名称', '')}</span>
                <span class="tag {类型标签[0]}">{类型标签[1]}</span>
                <span style="color:#b8aaa0; font-size:0.8rem; margin-left:auto;">{物品.get('时间', '')}</span>
            </div>
            <div style="display:flex; gap:8px; flex-wrap:wrap; margin-top:4px;">
                <span style="color:#8a7a6a; font-size:0.85rem;">{物品.get('分类', '')}</span>
                <span style="color:#8a7a6a; font-size:0.85rem;">{物品.get('新旧', '')}</span>
                <span style="color:#ff8a5c; font-size:0.85rem; font-weight:500;">{价格标签}</span>
            </div>
            <div style="color:#6a5a4a; font-size:0.95rem; margin-top:6px;">{物品.get('描述', '')}</div>
            <div style="color:#b8aaa0; font-size:0.8rem; margin-top:4px;">👤 {物品.get('发布人', '')} · 📞 {物品.get('联系方式', '')}</div>
        </div>
        """, unsafe_allow_html=True)


def 显示留言卡片(留言):
    """显示留言卡片"""
    with st.container():
        st.markdown(f"""
        <div class="content-card">
            <div style="display:flex; align-items:center; gap:8px; flex-wrap:wrap;">
                <span style="font-weight:600;">👤 {留言.get('用户', '')}</span>
                <span style="color:#b8aaa0; font-size:0.8rem;">{留言.get('时间', '')}</span>
                <span style="color:#b8aaa0; font-size:0.8rem; margin-left:auto;">❤️ {留言.get('点赞', 0)}</span>
            </div>
            <div style="color:#6a5a4a; font-size:1rem; margin-top:6px;">{留言.get('内容', '')}</div>
        </div>
        """, unsafe_allow_html=True)


def 获取类型标签(类型):
    """获取类型对应的CSS标签"""
    标签 = {
        "出闲置": ("tag-green", "📦 出闲置"),
        "收物": ("tag-blue", "🛒 收物"),
        "代养": ("tag-orange", "🐾 代养"),
        "求收养": ("tag-red", "🏠 求收养"),
        "想收养": ("tag-purple", "❤️ 想收养")
    }
    return 标签.get(类型, ("tag-gray", 类型))