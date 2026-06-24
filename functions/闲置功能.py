"""
闲置功能 - 发布、删除、显示
"""

import streamlit as st
from datetime import datetime
from .互动功能 import 添加评论, 切换点赞, 删除评论
import style

# ============ 添加闲置 ============
def 添加闲置物品(名称, 类型, 分类, 新旧, 价格, 描述, 是否临期, 到期日, 发布人, 图片, 联系方式, 照片数据, 额外信息):
    """添加闲置物品"""
    新id = len(st.session_state.闲置物品) + 1
    st.session_state.闲置物品.append({
        'id': 新id,
        '名称': 名称,
        '类型': 类型,
        '分类': 分类,
        '新旧': 新旧,
        '价格': 价格,
        '描述': 描述,
        '是否临期': 是否临期,
        '到期日': 到期日,
        '发布人': 发布人,
        '时间': datetime.now().strftime('%Y-%m-%d'),
        '图片': 图片,
        '联系方式': 联系方式,
        '照片数据': 照片数据,
        '额外信息': 额外信息,
        '点赞数': 0
    })
    if 新id not in st.session_state.评论:
        st.session_state.评论[新id] = []
    if 新id not in st.session_state.点赞状态:
        st.session_state.点赞状态[新id] = False

def 删除闲置物品(id):
    """删除闲置物品"""
    st.session_state.闲置物品 = [i for i in st.session_state.闲置物品 if i['id'] != id]
    if id in st.session_state.评论:
        del st.session_state.评论[id]
    if id in st.session_state.点赞状态:
        del st.session_state.点赞状态[id]

# ============ 显示闲置卡片（含互动） ============
def 显示闲置卡片带互动(物品):
    """显示闲置卡片（含点赞、评论、删除评论）"""
    价格标签 = "🆓 免费" if 物品.get('价格') == '免费' else f"💰 {物品.get('价格', '')}"
    类型标签 = style.获取类型标签(物品.get('类型', ''))
    评论列表 = st.session_state.评论.get(物品['id'], [])
    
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
        <hr style="margin:10px 0;">
        <div style="display:flex; gap:20px; align-items:center;">
            <span style="cursor:pointer; color:{'#FF6B6B' if st.session_state.点赞状态.get(物品['id'], False) else '#888'};">
                {'❤️' if st.session_state.点赞状态.get(物品['id'], False) else '🤍'} {物品.get('点赞数', 0)}
            </span>
            <span style="color:#888; cursor:pointer;">💬 {len(评论列表)}</span>
        </div>
    </div>
    """, unsafe_allow_html=True)
    
    # 显示照片
    if 物品.get('照片数据'):
        try:
            st.image(f"data:image/jpeg;base64,{物品['照片数据']}", width=200)
        except:
            pass
    
    # 点赞按钮
    if st.button("❤️ 点赞", key=f"like_item_{物品['id']}"):
        切换点赞(物品['id'])
        st.rerun()
    
    # 显示评论（含删除按钮）
    for 评论 in 评论列表:
        评论id = 评论.get('id', 0)
        col1, col2 = st.columns([10, 1])
        with col1:
            st.markdown(f"""
            <div style="background:#f5f5f5; border-radius:10px; padding:6px 12px; margin-bottom:3px;">
                <span style="font-weight:600; font-size:0.9rem;">{评论['用户']}</span>
                <span style="color:#999; font-size:0.75rem; margin-left:8px;">{评论['时间']}</span>
                <div style="font-size:0.9rem; color:#333;">{评论['内容']}</div>
            </div>
            """, unsafe_allow_html=True)
        with col2:
            # 只有评论者本人可以删除
            if 评论['用户'] == st.session_state.用户:
                if st.button("🗑️", key=f"del_comment_item_{物品['id']}_{评论id}"):
                    删除评论(物品['id'], 评论id)
                    st.rerun()
    
    # 输入评论
    col_input, col_btn = st.columns([5, 1])
    with col_input:
        评论内容 = st.text_input("", placeholder="写评论...", key=f"comment_item_{物品['id']}", label_visibility="collapsed")
    with col_btn:
        if st.button("发送", key=f"comment_btn_item_{物品['id']}"):
            if 评论内容:
                添加评论(物品['id'], st.session_state.用户, 评论内容)
                st.rerun()