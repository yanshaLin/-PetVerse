"""
动物功能 - 记录、删除、显示
"""

import streamlit as st
from datetime import datetime
from .互动功能 import 添加评论, 切换点赞, 删除评论

# ============ 添加动物 ============
def 添加动物记录(名称, 类别, 地点, 描述, 发现人, 照片, 照片数据):
    """添加动物记录"""
    新id = len(st.session_state.动物记录) + 1
    st.session_state.动物记录.append({
        'id': 新id,
        '名称': 名称,
        '类别': 类别,
        '地点': 地点,
        '描述': 描述,
        '时间': datetime.now().strftime('%Y-%m-%d %H:%M'),
        '发现人': 发现人,
        '照片': 照片,
        '照片数据': 照片数据,
        '点赞数': 0
    })
    if 新id not in st.session_state.点赞状态:
        st.session_state.点赞状态[新id] = False
    if 新id not in st.session_state.评论:
        st.session_state.评论[新id] = []

def 删除动物记录(id):
    """删除动物记录"""
    st.session_state.动物记录 = [i for i in st.session_state.动物记录 if i['id'] != id]
    if id in st.session_state.评论:
        del st.session_state.评论[id]
    if id in st.session_state.点赞状态:
        del st.session_state.点赞状态[id]

# ============ 显示动物卡片（含互动） ============
def 显示动物卡片带互动(动物):
    """显示动物卡片（含点赞、评论、删除评论）"""
    评论列表 = st.session_state.评论.get(动物['id'], [])
    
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
        <hr style="margin:10px 0;">
        <div style="display:flex; gap:20px; align-items:center;">
            <span style="cursor:pointer; color:{'#FF6B6B' if st.session_state.点赞状态.get(动物['id'], False) else '#888'};">
                {'❤️' if st.session_state.点赞状态.get(动物['id'], False) else '🤍'} {动物.get('点赞数', 0)}
            </span>
            <span style="color:#888; cursor:pointer;">💬 {len(评论列表)}</span>
        </div>
    </div>
    """, unsafe_allow_html=True)
    
    # 显示照片
    if 动物.get('照片数据'):
        try:
            st.image(f"data:image/jpeg;base64,{动物['照片数据']}", width=250)
        except:
            pass
    
    # 点赞按钮
    if st.button("❤️ 点赞", key=f"like_animal_{动物['id']}"):
        切换点赞(动物['id'])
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
                if st.button("🗑️", key=f"del_comment_animal_{动物['id']}_{评论id}"):
                    删除评论(动物['id'], 评论id)
                    st.rerun()
    
    # 输入评论
    col_input, col_btn = st.columns([5, 1])
    with col_input:
        评论内容 = st.text_input("", placeholder="写评论...", key=f"comment_animal_{动物['id']}", label_visibility="collapsed")
    with col_btn:
        if st.button("发送", key=f"comment_btn_animal_{动物['id']}"):
            if 评论内容:
                添加评论(动物['id'], st.session_state.用户, 评论内容)
                st.rerun()