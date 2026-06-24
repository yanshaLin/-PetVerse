"""
留言功能 - 发布、删除、显示
"""

import streamlit as st
from datetime import datetime
from .互动功能 import 添加留言评论, 切换留言点赞, 删除留言评论

# ============ 添加留言 ============
def 添加留言(用户, 内容):
    """添加留言"""
    新id = len(st.session_state.留言板) + 1
    st.session_state.留言板.append({
        'id': 新id,
        '用户': 用户,
        '内容': 内容,
        '时间': datetime.now().strftime('%Y-%m-%d %H:%M'),
        '点赞数': 0
    })
    st.session_state.留言点赞[新id] = False
    st.session_state.留言评论[新id] = []

def 删除留言(id):
    """删除留言"""
    st.session_state.留言板 = [m for m in st.session_state.留言板 if m['id'] != id]
    if id in st.session_state.留言点赞:
        del st.session_state.留言点赞[id]
    if id in st.session_state.留言评论:
        del st.session_state.留言评论[id]

# ============ 显示留言卡片（含互动） ============
def 显示留言卡片带互动(留言):
    """显示留言卡片（含点赞、评论、删除评论）"""
    评论列表 = st.session_state.留言评论.get(留言['id'], [])
    
    st.markdown(f"""
    <div class="content-card">
        <div style="display:flex; align-items:center; gap:8px; flex-wrap:wrap;">
            <span style="font-weight:600;">👤 {留言['用户']}</span>
            <span style="color:#b8aaa0; font-size:0.8rem;">{留言['时间']}</span>
            <span style="color:#b8aaa0; font-size:0.8rem; margin-left:auto;">❤️ {留言.get('点赞数', 0)}</span>
        </div>
        <div style="color:#6a5a4a; font-size:1rem; margin-top:6px;">{留言['内容']}</div>
        <hr style="margin:10px 0;">
        <div style="display:flex; gap:20px; align-items:center;">
            <span style="cursor:pointer; color:{'#FF6B6B' if st.session_state.留言点赞.get(留言['id'], False) else '#888'};">
                {'❤️' if st.session_state.留言点赞.get(留言['id'], False) else '🤍'} {留言.get('点赞数', 0)}
            </span>
            <span style="color:#888; cursor:pointer;">💬 {len(评论列表)}</span>
        </div>
    </div>
    """, unsafe_allow_html=True)
    
    # 点赞按钮
    if st.button("❤️ 点赞", key=f"msg_like_{留言['id']}"):
        切换留言点赞(留言['id'])
        st.rerun()
    
    # 显示评论（含删除按钮）
    for 评论 in 评论列表:
        评论id = 评论.get('id', 0)
        col1, col2 = st.columns([10, 1])
        with col1:
            st.markdown(f"""
            <div style="background:#f5f5f5; border-radius:10px; padding:6px 12px; margin-bottom:3px; margin-left:20px;">
                <span style="font-weight:600; font-size:0.9rem;">{评论['用户']}</span>
                <span style="color:#999; font-size:0.75rem; margin-left:8px;">{评论['时间']}</span>
                <div style="font-size:0.9rem; color:#333;">{评论['内容']}</div>
            </div>
            """, unsafe_allow_html=True)
        with col2:
            # 只有评论者本人可以删除
            if 评论['用户'] == st.session_state.用户:
                if st.button("🗑️", key=f"del_msg_comment_{留言['id']}_{评论id}"):
                    删除留言评论(留言['id'], 评论id)
                    st.rerun()
    
    # 输入回复
    col_input, col_btn = st.columns([5, 1])
    with col_input:
        回复内容 = st.text_input("", placeholder="回复...", key=f"msg_reply_{留言['id']}", label_visibility="collapsed")
    with col_btn:
        if st.button("发送", key=f"msg_reply_btn_{留言['id']}"):
            if 回复内容:
                添加留言评论(留言['id'], st.session_state.用户, 回复内容)
                st.rerun()