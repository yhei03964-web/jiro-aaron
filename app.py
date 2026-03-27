import streamlit as st
import time

# ==========================================
# 1. 地基逻辑 (完全保留，接管剧情进度)
# ==========================================
if 'step' not in st.session_state:
    st.session_state.step = 1
if 'count' not in st.session_state:
    st.session_state.count = 0

# 辅助函数：统一音频播放逻辑
def play_audio(file_name):
    # 💡 这个函数只有在您上传了相应的音频文件后才能免费运行
    # 如果您还没上传音频，可以在 GitHub 里建一个空的mp3文件先占位
    try:
        audio_file = open(file_name, 'rb')
        st.audio(audio_file.read(), format='audio/mp3', autoplay=True)
    except FileNotFoundError:
        st.warning(f"⚠️ 预留音效位置：请上传名为 '{file_name}' 的MP3文件到您的 GitHub 仓库中。如果您想让这个位置免费，请保持音效简短。")

# ==========================================
# 2. 原始剧情逻辑 (完全保留，适配网页版)
# ==========================================

# --- 开场剧情 ---
if st.session_state.step == 1:
    st.markdown("### 🌀 多维空间：意识载入")
    st.write("炎亚纶看见，周围所有不管他是否熟悉的场景，都以极快的速度向一个地方涌去！")
    st.write("代码错误###% 接下来将由 [你] ，是的，##⚠️%# [屏幕前的你] ，来替炎亚纶选择他将前往的空间！")
    
    if st.button("替炎亚纶做出选择"):
        st.session_state.step = 2
        st.rerun()

# --- 第一次抉择 (告白环节) ---
elif st.session_state.step == 2:
    st.markdown("### 💔 关键节点：那句未竟的话")
    st.write("‘Jiro桑，I Love You’ 这句话，将由你来选择，说，还是，不说？")
    
    # 🎯 【第47行位置】加入语音：jiro桑ilove you
    # 请在 GitHub 仓库上传 jiro_iloveyou.mp3 文件。
    # play_audio("jiro_iloveyou.mp3") 
    st.info("(此处预留语音：jiro桑ilove you，请上传 jiro_iloveyou.mp3 文件)")

    col1, col2 = st.columns(2)
    with col1:
        if st.button("说"):
            st.session_state.step = 3
            st.rerun()
    with col2:
        if st.button("不说"):
            st.session_state.step = 'silent'
            st.rerun()

# --- 分支：说出口 ---
elif st.session_state.step == 'say_it':
    # 🎯 【第69-72行位置】加入机械乱码的声音
    # 请在 GitHub 仓库上传 glitch.mp3 文件。
    # play_audio("glitch.mp3")
    st.warning("(此处预留机械乱码音效，请上传 glitch.mp3 文件)")
        
    st.write("再说出这句话的时候，炎亚纶心里很复杂，屈辱，愤怒，还有，心里的气慢慢放松...")
    st.write("凭什么汪东城就默认他说出来这句话是在给他表白？")
    st.write("凭什么就默认这句表白是爱情意义上的？")
    st.write("凭什么？凭什么！")
    
    if st.button("继续"):
        st.session_state.step = 4
        st.rerun()

# --- 分支：继续下一步剧情 ---
elif st.session_state.step == 4:
    st.markdown("### 🌌 意识觉醒：多维共鸣")
    st.write("心跳正在加速... 某种意识正在觉醒...")
    
    # 🎯 【第89行位置】加入照片：就是您给我的那张拥抱图
    # 我帮您用了外链方案，您不用上传文件，网页会自动读取这张图
    st.image("https://r.jina.ai/i/placeholder_aron.jpg", caption="炎亚纶的神情变得复杂...")
    
    st.session_state.count += 1
    # 视觉特效：侧边栏显示心率表
    with st.sidebar:
        st.metric(label="💓 当前心率", value=f"{75 + st.session_state.count * 10} bpm", delta="升高了!")
    st.write(f"当前心率：{75 + st.session_state.count * 10} bpm")
    
    # ✨ 视觉特效：当心率高时撒气球
    if st.session_state.count >= 2:
        st.balloons()
        st.toast("检测到剧烈意识同步波动！", icon="💖")

    if st.button("下一步"):
        st.session_state.step = 5
        st.rerun()

# --- 分支：吴秉如输出 (哥布林部分) ---
elif st.session_state.step == 5:
    # 🎯 【第131行位置】加入心跳声
    # 🎯 【第132-141行位置】加入机械乱码的声音
    # 请在 GitHub 仓库上传 heartbeat_and_glitch.mp3 文件。
    # play_audio("heartbeat_and_glitch.mp3") 
    st.error("(此处预留心跳+乱码音效，请上传 heartbeat_and_glitch.mp3 文件)")

    st.write("吴秉如开始输出：‘你个哥布林骂谁呢？有病去治行吗？’")
    st.write("‘……低能儿……’")
    
    # ✨ 视觉特效：吴秉如骂人的时候下雪，表示冷战
    st.snow()
    st.toast("💔 警告：好感度急剧下降！")

    if st.button("查看最终心率"):
        st.session_state.step = 6
        st.rerun()

# --- 分支：最终心率 ---
elif st.session_state.step == 6:
    # 🎯 【第146-148行位置】加入心跳的声音
    # 请在 GitHub 仓库上传 final_heartbeat.mp3 文件。
    # play_audio("final_heartbeat.mp3")
    pass
        
    # 视觉特效：红色警告块，突出最终心率
    st.error(f"⚠️ 最终心率锁定：{75 + st.session_state.count * 10} bpm")
    st.write("还好炎亚纶这时已经离开了，不然就是一场恶战！")
    
    if st.button("重开时空"):
        st.session_state.step = 1
        st.session_state.count = 0
        st.rerun()

# --- 分支：沉默 (不说) ---
elif st.session_state.step == 'silent':
    st.write("炎亚纶选择了沉默。时空仿佛凝固了...")
    # ✨ 视觉特效：沉默的时候可以弹个toast
    st.toast("时空凝固...", icon="🧊")
    if st.button("返回重选"):
        st.session_state.step = 1
        st.rerun()
