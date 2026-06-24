"""
互动功能 - 点赞、评论、删除评论
"""

import streamlit as st
from datetime import datetime

# ============ 评论 ============
def 添加评论(目标id, 用户, 内容):
    """添加评论"""
    if 目标id not in st.session_state.评论:
        st.session_state.评论[目标id] = []
    st.session_state.评论[目标id].append({
        '用户': 用户,
        '内容': 内容,
        '时间': datetime.now().strftime('%m-%d %H:%M'),
        'id': len(st.session_state.评论.get(目标id, [])) + 1
    })

def 添加留言评论(留言id, 用户, 内容):
    """添加留言回复"""
    if 留言id not in st.session_state.留言评论:
        st.session_state.留言评论[留言id] = []
    st.session_state.留言评论[留言id].append({
        '用户': 用户,
        '内容': 内容,
        '时间': datetime.now().strftime('%m-%d %H:%M'),
        'id': len(st.session_state.留言评论.get(留言id, [])) + 1
    })

def 删除评论(目标id, 评论id):
    """删除评论（仅评论者本人可删）"""
    if 目标id in st.session_state.评论:
        评论列表 = st.session_state.评论[目标id]
        st.session_state.评论[目标id] = [c for c in 评论列表 if c.get('id') != 评论id]

def 删除留言评论(留言id, 评论id):
    """删除留言回复（仅评论者本人可删）"""
    if 留言id in st.session_state.留言评论:
        评论列表 = st.session_state.留言评论[留言id]
        st.session_state.留言评论[留言id] = [c for c in 评论列表 if c.get('id') != 评论id]

# ============ 点赞 ============
def 切换点赞(目标id):
    """切换点赞状态"""
    if 目标id in st.session_state.点赞状态:
        st.session_state.点赞状态[目标id] = not st.session_state.点赞状态[目标id]
        # 更新动物点赞数
        for item in st.session_state.动物记录:
            if item['id'] == 目标id:
                if st.session_state.点赞状态[目标id]:
                    item['点赞数'] += 1
                else:
                    item['点赞数'] -= 1
                return
        # 更新闲置点赞数
        for item in st.session_state.闲置物品:
            if item['id'] == 目标id:
                if st.session_state.点赞状态[目标id]:
                    item['点赞数'] += 1
                else:
                    item['点赞数'] -= 1
                return

def 切换留言点赞(留言id):
    """切换留言点赞状态"""
    if 留言id in st.session_state.留言点赞:
        st.session_state.留言点赞[留言id] = not st.session_state.留言点赞[留言id]
        for msg in st.session_state.留言板:
            if msg['id'] == 留言id:
                if st.session_state.留言点赞[留言id]:
                    msg['点赞数'] += 1
                else:
                    msg['点赞数'] -= 1
                return

# ============ 初始化点赞状态 ============
def 初始化点赞状态():
    """初始化所有点赞状态"""
    for item in st.session_state.闲置物品:
        if item['id'] not in st.session_state.点赞状态:
            st.session_state.点赞状态[item['id']] = False
    for a in st.session_state.动物记录:
        if a['id'] not in st.session_state.点赞状态:
            st.session_state.点赞状态[a['id']] = False
    for msg in st.session_state.留言板:
        if msg['id'] not in st.session_state.留言点赞:
            st.session_state.留言点赞[msg['id']] = False
        if msg['id'] not in st.session_state.留言评论:
            st.session_state.留言评论[msg['id']] = []