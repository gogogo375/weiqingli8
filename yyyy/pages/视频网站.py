import streamlit as st
st.set_page_config(page_title='观看视频', page_icon='📺')
videos=[{
    'url':'https://upos-sz-mirrorcosov.bilivideo.com/upgcxcode/12/54/28788195412/28788195412-1-192.mp4?e=ig8euxZM2rNcNbRVhwdVhwdlhWdVhwdVhoNvNC8BqJIzNbfq9rVEuxTEnE8L5F6VnEsSTx0vkX8fqJeYTj_lta53NCM=&oi=771356656&platform=html5&trid=2e75235d1fa243a99e10c3c4569c4fch&deadline=1761559905&mid=0&gen=playurlv3&og=ali&nbs=1&uipk=5&os=cosovbv&upsig=ce0eb24ec02c7dfebc54a5ef45af54dc&uparams=e,oi,platform,trid,deadline,mid,gen,og,nbs,uipk,os&bvc=vod&nettype=0&bw=626581&dl=0&f=h_0_0&agrr=1&buvid=&build=0&orderid=0,1',
    'title':'📺🍬甜心格格第一季',
    'episode':'1集',
    'photo':'https://p1.music.126.net/9lRVB03GVEjEL2jnarIG7w==/109951170309515139.jpg?param=130y130',
    'name':'甜心格格',
    'jieshao':'流落民间的丝丝格格回到皇宫后，她乐观好玩的性格感染了整个皇宫，严肃的皇宫顿时变得朝气 勃勃。丝丝跟同窗柔柔、华伦和武状元建立了深厚的友谊，一同学习、玩耍，共同面对宫中各种奇人异事。',
    'renwu':'''甜丝丝：
为皇上宠爱的格格，乐天派、性格单纯、有爱心、乐于助人、充满好奇心，但同时也很贪睡、贪玩、古怪，能惟妙惟肖地模仿一些物件、动植物和人；馊主意甚多，经常无意打破宫中的规矩，为皇宫带来新面貌。第三季开始成了校长的女儿。
一举一动都令宫中大臣（年级主任）王坤感到非常头疼，因为他的每一次奸计总是被丝丝无意破坏。
专长：轻功高强，跑得快跳得高，经常跳到高处；拥有与动物沟通的能力，可以借助动物们的帮助来解决困难。
小动作：兴奋、撒娇或装傻时会变成猫猫，常常把手放在嘴边。觉得麻烦或无聊没事干的时候会扮章鱼手，会模仿很多东西。家里养了只叫小咪的猫。'''


    },
        {
    'url':'https://upos-sz-mirrorcosov.bilivideo.com/upgcxcode/67/00/29072100067/29072100067-1-192.mp4?e=ig8euxZM2rNcNbRVhwdVhwdlhWdVhwdVhoNvNC8BqJIzNbfq9rVEuxTEnE8L5F6VnEsSTx0vkX8fqJeYTj_lta53NCM=&oi=771356656&platform=html5&trid=b2f1b20511324d17aa9a45de2c43a66h&deadline=1761560013&nbs=1&os=cosovbv&mid=0&uipk=5&gen=playurlv3&og=hw&upsig=d3e2fc49f0294bc82c9474166090a659&uparams=e,oi,platform,trid,deadline,nbs,os,mid,uipk,gen,og&bvc=vod&nettype=0&bw=598377&agrr=1&buvid=&build=0&dl=0&f=h_0_0&orderid=0,1',
    'title':'📺🍬甜心格格第一季',
    'episode':'2集',
    'photo':'https://p1.music.126.net/C9a9UHefgVn0aOCh_m6Xqg==/109951167361386565.jpg?param=130y130',
    'name':'柔柔 丝丝',
    'jieshao':'皇太子在一次民间出巡，邂逅了一位民间女子。这位女子为皇太子诞下一名女儿。适逢盗贼作乱，皇太子与母女俩失散。数年后，皇太子已登基成为皇上，并寻回失散的女儿──甜丝丝。丝丝在民间流落多年，沾染了民间的市井习气，加上生性懒散，皇上为之头疼。皇上为了让丝丝成为一个高贵的格格，于是把她送进尚书房学习。甜丝丝格格那顽皮、爱捣蛋的可爱性格为皇宫带来了新冲击。此后，甜丝丝认识了尚书房班长心柔柔、从西洋归来的华伦以及后备武状元白米饭。这四位好友与讨厌小朋友的大臣王坤，在皇宫发生连串趣事。',
    'renwu':'''心柔柔：
甜丝丝的好闺蜜。思想成熟，责任心强，有点自恋。高傲、自尊心重，极度爱美，很重视别人对自己的看法，渴望被他人称赞。
视自己的父亲风将军（风老师）为偶像，也会要求别人以及自己每时每刻都严守规矩。
经常对破坏规矩的丝丝动气，却又常被丝丝说服，帮助她完成馊主意。
有些傲娇。作为尚书房的班长，总是试着靠自己一个人扛下所有工作。
专长：狮吼功、打扮、做衣服和背课文。
小动作：高傲时会拨弄前额头发，生气时会使出狮吼功。经常随身携带书本，或拿小镜子照照自己。'''


    },
        {
    'url':'https://upos-sz-mirrorcosov.bilivideo.com/upgcxcode/45/09/25747390945/25747390945-1-192.mp4?e=ig8euxZM2rNcNbRVhwdVhwdlhWdVhwdVhoNvNC8BqJIzNbfq9rVEuxTEnE8L5F6VnEsSTx0vkX8fqJeYTj_lta53NCM=&uipk=5&deadline=1761560060&gen=playurlv3&os=cosovbv&og=hw&nbs=1&oi=771356656&platform=html5&trid=6d63ed44f80947858d572bf80c8d08ch&mid=0&upsig=0877c784c34e707a66aef091ddd25a51&uparams=e,uipk,deadline,gen,os,og,nbs,oi,platform,trid,mid&bvc=vod&nettype=0&bw=713233&agrr=1&buvid=&build=0&dl=0&f=h_0_0&orderid=0,1',
    'title':'📺🍬甜心格格第一季',
    'episode':'3集',
    'photo':'https://p2.music.126.net/o4GMQRUTsTTglEegEXPBQA==/109951168847447260.jpg?param=130y130',
    'name':'甜心格格',
    'jieshao':'紫殿学院校长皇尚跟亲生女儿甜丝丝失散多年，日夕思念，终在机缘巧合下重遇丝丝，皇尚大为安慰。久别重逢，皇尚对丝丝宠爱有加，事事以丝丝的喜好为大前提。丝丝可爱聪颖，活泼天真，惟自小缺乏严父的督促，加尚在下层的生活环境影响下，沾染了不少恶习，有欠淑女的风范。皇尚决心把丝丝重新教导成一个品学兼优、高贵优雅的淑女。丝丝天性好玩，而且早已习惯自由自在的生活，于必须规行矩步的校园中做出不少捣蛋搞笑的行为，为严肃的校园带来了新气象。丝丝在学校认识了三位好友心柔柔、华伦和武状元，好友们的性格各有特色，亦各有长短，四个小孩走在一起，一同学习，为平淡的校园生活添加了不少欢笑。',
     'renwu':'''华伦：
外交大臣华尔兹之子，文质彬彬，重视新潮，喜欢在朋友面前耍帅。在父亲面前却是一个很爱撒娇的小孩子。
喜欢炫耀父亲从西洋带回来一些新奇物品，如水枪、滑板和溜溜球等。第三季开始更会动手制作一些发明。
爱玩各种玩具，尤其是遥控飞机。
对丝丝的馊主意多表赞同，还会引用外国的例子来支持她。
专长：知识渊博，懂得不少英语单词。
小动作：烦恼或思考时，会垂下头，并用右手食指和中指揉额头。爱摆有型姿势，如把右手食指和中指指着右边眉梢，然后把手指往外扬。言语间会夹杂些英语，向别人炫耀自己的外语水平'''
    }]
if'ind'not in st.session_state:
    st.session_state['ind']=0

st.title(videos[st.session_state['ind']]['title']+'-第'+videos[st.session_state['ind']]['episode'])
st.video(videos[st.session_state['ind']]['url'])


c1,c2 ,c3= st.columns(3)
def play(arg):
    st.session_state['ind']=(int(arg))

for i in range (len(videos)):
    st.button('第'+str(i+1)+'集',on_click=play,args=([i]),use_container_width=True)

st.image(videos[st.session_state['ind']]['photo'],caption=videos[st.session_state['ind']]['name'])
st.text(videos[st.session_state['ind']]['jieshao'])
st.text(videos[st.session_state['ind']]['renwu'])
