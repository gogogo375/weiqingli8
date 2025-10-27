import streamlit as st   # 导入Streamlit并用st代表它
import pandas as pd    # 导入Pandas并用pd代替
import time
st.title('😀学生 韦清丽-数字档案')
st.header('🏁基础信息')    #输入标题信息
st.text("ID:23031310125")    #输入文本信息
st.markdown("**注册时间**: `2025/10/20` | **精神状态**: ✅ 良好")

st.markdown("**当前教室**: `实训楼204` | **安全等级**: `绝密`")
st.header('👋动物王国')      #输入章节信息
st.title('🐕🐈🐒')        #输入标题信息

# 定义数据,以便创建数据框
data = {
    '旺旺乐园🐕':[568, 868, 670, 884, 144],
    '邪恶喵喵🐈':[820, 884, 768, 524, 709],
    '吗喽王国🐒':[577, 532, 996, 929, 694],
}
# 定义数据框所用的索引
index = pd.Series(['01月', '02月', '03月', '04月', '05月'], name='月份')
# 根据上面创建的data和index，创建数据框
df = pd.DataFrame(data, index=index)

st.dataframe(df)

# 定义数据,以便创建数据框
data = {
    '旺旺乐园🐕':[565, 891, 670, 884, 144],
    '邪恶喵喵🐈':[820, 884, 746, 524, 899],
    '吗喽王国🐒':[999, 888, 987, 897, 789],
}
# 定义数据框所用的索引
index = pd.Series(['06月', '07月', '08月', '09月', '10月'], name='月份')
# 根据上面创建的data和index，创建数据框
df = pd.DataFrame(data, index=index)

st.dataframe(df)

st.header("📊 技能矩阵")

col1, col2, col3 = st.columns(3)

col1.metric("C语言", "95%", "2%", help="近期训练提升") 

col2.metric("Python", "87%", "-1%")

col3.metric("Java", "68%", "-10%", help="用则进废则退")
st.subheader('💰收入情况')    #输入子章节标题信息
st.metric(label="当日收入", value="1500", delta="100")

st.subheader('🌤天气情况')     #输入子章节标题信息
# 定义列布局，分成3列
c1, c2, c3 = st.columns(3)
c1.metric(label="温度", value="32℃", delta="-1.5℃")
c2.metric(label="湿度", value="76%", delta="6%")
c3.metric(label="风速", value=None, delta="0", delta_color="off")

st.subheader('🧑员工情况')     #输入子章节标题信息
st.metric(label="员工人数", value="320", delta="10", label_visibility='hidden')

st.subheader("Streamlit课程进度")

st.progress(28, text="Streamlit课程进度")

# 动态信息流

st.write("---")

st.write("`>> SYSTEM MESSAGE:` 下一个任务目标已解锁...")

st.write("`>> TARGET:` 课程管理系统")



# 终端效果

st.markdown("""

系统状态: 在线

连接状态: 已加密

""")



