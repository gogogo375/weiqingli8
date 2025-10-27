import streamlit as st
st.set_page_config(page_title='超级好听的音乐鉴赏', page_icon='🎵')
# 读取音频URL
st.title('🎵简易音乐播放器')
st.text('使用Streamlit制作的简单音乐播放器，支持切歌和基本播放控制')
audios = [
    {
     'url':'https://music.163.com/song/media/outer/url?id=150411.mp3',
     'name':'普通朋友',
     'author':'歌手：陶喆',
     'photo':'https://p1.music.126.net/K05FL1BmwrJXeoxctQILjA==/109951171530792491.jpg?param=280y280',
     'time':'时长：4:36',
     'zhuanji':'所属专辑：I am OK',
    'geci':'''作词 : 陶喆/娃娃
作曲 : 陶喆
编曲 : 陶喆
制作人 : 陶喆

等待
我随时随地在等待
做你感情上的依赖
我没有任何的疑问
这是爱
我猜
你早就想要说明白
我觉得自己好失败
从天堂掉落到深渊
多无奈
我愿意改变 (what can I do)
（我能做什么呢？）
重新再来一遍(just give me a chance)
（只求再给我一次机会）
我无法只是普通朋友
感情已那么深
叫我怎么能放手
但你说 I
I only wanna be your friend
我只是想做你的朋友
做个朋友
我在
你心中只是just a friend
你心中只是一个普通朋友
不是情人
我感激你对我这样的坦白
但我给你的爱暂时收不回来
So I
所以我
我不能只是be your friend
我不能只是做你的朋友
I just can't be your friend
我不能只是做你的朋友
我猜
你早就想要说明白
我觉得自己好失败
从天堂掉落到深渊
多无奈
我愿意改变 (what can I do?)
（我能做什么呢？）
重新再来一遍(just give me a chance)
（只求再给我一次机会）
我无法只是普通朋友
感情已那么深
叫我怎么能放手
但你说 I
I only wanna be your friend
我只是想做你的朋友
做个朋友
我在
你心中只是just a friend
你心中只是一个普通朋友
不是情人
我感激你对我这样的坦白
但我给你的爱暂时收不回来
So I
所以我
我不能只是be your friend
我不能只是做你的朋友
I just can't be your friend
我不能只是做你的朋友
no,no,no,
不不不，
不能只是做你的朋友
不能做普通朋友'''
     },
    {
     'url':'https://music.163.com/song/media/outer/url?id=150405.mp3',
     'name':'Melody',
     'author':'歌手：陶喆',
     'photo':'https://p1.music.126.net/oEYlvhY2fWzdnKhoL1hTFg==/109951171937682081.jpg?param=280y280',
     'time':'时长：5:03',
      'zhuanji':'所属专辑：黑色柳丁 - (Black Tangerine)',
      'geci':'''作词 : 陶喆/娃娃
作曲 : 陶喆
编曲 : 陶喆
制作人 : 陶喆
终于明白你已变成回忆
没有言语能够说明 当别人问起
谱了一段旋律没有句点 也无法再继续
像埋伏在街头的某种气息
无意间经过把往日笑与泪勾起
忽然心痛的无法再压抑
原来从未忘记

Melody
脑海中的旋律转个不停
爱过你
有太多话忘了要告诉你
Melody
无数动人音符在我生命
爱过你
失去你我才知道要珍惜

Yeah yeah

Oh melody

当时无法为你写的那首歌
却是我永远的遗憾 当爱逝去
如果所有的错重来一次 能否改变结局
终于落下休止符的那首歌
我听着每一个音符流过的回忆
为什么在那么多年以后
还不能说再见

Melody
脑海中的旋律如此熟悉
爱过你
在我心里只能轻轻叹息
Melody
无数动人音符在我生命
爱过你
失去你我才知道要珍惜

Melody oh melody
我永远不能忘记（永远不会忘记）
你是多么的美丽
让这音乐一直不停响起（不停响起）
Melody oh melody
我舍不得去忘记
我们快乐的过去（我们快乐的过去）
请别让我从这梦境清醒（从这梦境清醒）

Melody
脑海中的旋律如此熟悉
爱着你
求你听我唱完这一段旋律
请不要离去
Melody
你是在我脑海不停的旋律
爱过你
我的心里只能无言叹息
Melody
无数动人音符在生命里
爱过你
失去后我才知道要珍惜你'''
     },
    {
     'url':'https://music.163.com/song/media/outer/url?id=150405.mp3',
     'name':'流沙',
     'author':'歌手：陶喆',
     'photo':'https://p1.music.126.net/FLIHPqpkfUBimQZB370agQ==/109951169237251638.jpg?param=280y280',
     'time':'时长：5:03',
     'zhuanji':'所属专辑：Power Of Live 影音记录珍藏盘',
     'geci':'''作词 : 娃娃
作曲 : 陶喆
编曲 : 陶喆

.. 昨天晚上的事 ..
.. 没什么好谈的了 ..
.. 我看就这样吧 ..

Oh~ Yeah~
Oh~

并不是真的路过而已
也不是真的不会想你
全都不是真的 是骗自己
其实还爱你 爱着你
我以为我早想清楚
不由自主恍恍惚惚又走回头路
再看一眼有过的幸福

爱情好像流沙
我不挣扎
随它去吧 我不害怕
爱情好像流沙
心里的牵挂
不愿放下 Oh Baby
让我这样吧

Oh~ Yeah~
My mind

并不是真的路过而已
也不是真的不会想你
全都不是真的 是骗自己
其实还爱你 爱着你
我以为我早想清楚
不由自主恍恍惚惚又走回头路
再看一眼有过的幸福

爱情好像流沙
我不说话
等待黑暗 泪能落下
爱情好像流沙
明知该躲它
无法自拔 Oh Baby
是我太傻

是一再的做一再的错
不由我
我一步一步一步一步
慢慢走向流沙

爱情好像流沙
我不挣扎 随它去吧
我不害怕
爱情好像流沙
心里的牵挂
不愿放下 Oh Baby
让我这样吧

Oh~ Yeah~
My mind

不能做普通朋友'''}
    ]

if'ind'not in st.session_state:
    st.session_state['ind']=0

def upaudio():
    st.session_state['ind']=(st.session_state['ind']-1)%len(audios)
def nextaudio():
    st.session_state['ind']=(st.session_state['ind']+1)%len(audios)
    
b1,b2=st.columns([1,2])
with b1:
    st.image(audios[st.session_state['ind']]['photo'],caption=audios[st.session_state['ind']]['zhuanji'])
    
with b2:
    st.header(audios[st.session_state['ind']]['name'])
    st.subheader(audios[st.session_state['ind']]['author'])
    st.subheader(audios[st.session_state['ind']]['time'])
    st.text(audios[st.session_state['ind']]['geci'])




c1,c2 = st.columns(2)
with c1:
    st.button('⏮上一首',on_click=upaudio,use_container_width=True)
with c2:
    st.button('⏭下一首',on_click=nextaudio,use_container_width=True)



st.audio(audios[st.session_state['ind']]['url'])
    
