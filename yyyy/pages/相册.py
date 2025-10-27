import streamlit as st

st.set_page_config(page_title='图片展示', page_icon='📸')
st.title("📸图片展示")
images = [
    {'url':'https://wallpapers.com/images/hd/cute-white-cinnamoroll-sxn6nmaq1ce7rstj.jpg',
     'parm':'玉桂狗'
     },
    {
     'url':'https://vignette.wikia.nocookie.net/xyy/images/0/06/Weslie_new_style.png/revision/latest?cb=20190208173916',
     'parm':'喜羊羊'
     },
    {
     'url':'https://s3.amazonaws.com/cdn-origin-etr.akc.org/wp-content/uploads/2022/03/15085347/Miniature-Poodles-head-portrait-outdoors-1.jpg',
     'parm':'狗'
     },
    {
     'url':'https://holdenfg.org/wp-content/uploads/2021/04/Blue-Morpho-Butterfly-543564610-scaled.jpg',
     'parm':'蝴蝶'
     },
    {
     'url':'https://www.outdoorguide.com/img/gallery/how-to-tell-if-a-fox-is-going-to-attack-and-what-to-do/l-intro-1703785734.jpg',
     'parm':'狐狸'
     }
    ]

if'ind'not in st.session_state:
    st.session_state['ind']=0


def nextImg():
    st.session_state['ind']=(st.session_state['ind']-1)%len(images)
def nextimg():
    st.session_state['ind']=(st.session_state['ind']+1)%len(images)
st.image(images[st.session_state['ind']]['url'],caption=images[st.session_state['ind']]['parm'])


c1,c2 = st.columns(2)
with c1:
    st.button('上一张',on_click=nextImg,use_container_width=True)
with c2:
    st.button('下一张',on_click=nextimg,use_container_width=True)
