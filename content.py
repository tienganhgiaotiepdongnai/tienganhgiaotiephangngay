# Sinh bài học thành HTML tĩnh (sửa dữ liệu ở đây rồi chạy build.py)
import re,json,random,pathlib,html
from curriculum import render_curriculum
P=pathlib.Path;e=html.escape
# (cấp, chủ đề, bài đọc: *từ cần điền*, câu hỏi|đáp án, câu luyện nói, đề viết|bài mẫu)
U=[
('A1','Giới thiệu bản thân',"My *name* is Hoa. I am twenty-five years *old*. I *live* in Bien Hoa. I *work* at a shoe factory. I like listening to *music*.","Where does Hoa live?|In Bien Hoa.;Where does she work?|At a shoe factory.","What's your name?|Where do you live?|What do you do?","Viết 5 câu giới thiệu bản thân.|I am Nam. I am thirty. I live in Long Binh. I am a driver. I like football."),
('A1','Một ngày của tôi',"I get up at half past *five*. I eat *breakfast* with my family. I go to work by *motorbike*. I finish work at five in the *afternoon*. I go to bed at *ten*.","How does the writer go to work?|By motorbike.;What time is bedtime?|Ten.","What time do you get up?|How do you go to work?|What do you do after dinner?","Kể lại một ngày của bạn.|I get up at six. I cook breakfast. I work all day. I watch TV at night."),
('A2','Đi chợ',"Yesterday I went to the *market*. I wanted to buy some *fruit*. The mangoes were very *fresh*. The seller gave me a small *discount*. I *paid* in cash.","What did the writer want to buy?|Some fruit.;How did the writer pay?|In cash.","How much is a kilo?|Can you lower the price?|I'll take two kilos.","Viết về lần mua sắm gần đây.|Last Sunday I bought a shirt. It was cheap and nice. I paid by card."),
('A2','Đi khám bệnh',"I had a bad *cough* last week. I went to a *clinic* near my house. The doctor checked my *throat*. She told me to drink warm *water*. I felt *better* after three days.","Where did the writer go?|To a clinic.;When did the writer feel better?|After three days.","I have a sore throat.|How often should I take this?|Can I get a sick note?","Viết tin nhắn xin nghỉ ốm.|Dear Mr. Long, I have a fever today. May I take a day off? Thank you."),
('B1','Ở nhà máy',"Our shift starts with a short *safety* meeting. Everyone must wear a helmet and *gloves*. This morning one machine stopped *suddenly*. I reported the problem to my *supervisor*. The technician *fixed* it within an hour.","What must everyone wear?|A helmet and gloves.;Who fixed the machine?|The technician.","Could you explain the procedure?|The machine has stopped working.|I'll report it right away.","Viết báo cáo sự cố ngắn.|At 8 a.m. machine 3 stopped. I turned off the power and informed my supervisor. It was repaired at 9 a.m."),
('B1','Phỏng vấn xin việc',"I have three years of *experience* in sales. I am good at *solving* problems. I enjoy working in a *team*. My weakness is that I worry about small *details*. I am learning to manage my *time* better.","What is the speaker good at?|Solving problems.;What is the weakness?|Worrying about small details.","Tell me about yourself.|Why do you want this job?|What are your strengths?","Viết email ứng tuyển.|Dear Sir or Madam, I would like to apply for the sales position. I have attached my CV. Best regards, Lan."),
('B2','Làm việc từ xa',"Remote work has changed the way many people *organise* their day. It saves time and reduces travel *costs*. However, some employees feel *isolated*. Clear communication helps teams stay *connected*. A good routine also protects the *boundary* between work and home.","What problem do some employees have?|They feel isolated.;What helps teams?|Clear communication.","In my opinion, remote work is useful because...|On the other hand...|What do you think?","Nêu ý kiến: có nên làm việc ở nhà?|I believe a mixed model works best. It saves travel time while keeping teamwork alive."),
('C1','Đàm phán với khách hàng',"Successful negotiation begins with careful *preparation*. Each side should understand what the other truly *values*. A firm position does not require an *aggressive* tone. Offering alternatives often breaks a *deadlock*. Both parties should confirm the agreement in *writing*.","What often breaks a deadlock?|Offering alternatives.;How should the agreement be confirmed?|In writing.","We could consider an alternative.|Let me make sure I understand your concern.|I'm afraid that is beyond our budget.","Viết email tóm tắt thỏa thuận.|Further to our meeting, I am writing to confirm the agreed price and delivery date. Please let me know if anything is missing.")]
G="""Hiện tại đơn|S + V(s/es)|She works here.
Hiện tại tiếp diễn|S + am/is/are + V-ing|I am studying now.
Hiện tại hoàn thành|S + have/has + V3|I have finished.
Hiện tại hoàn thành tiếp diễn|S + have/has been + V-ing|It has been raining.
Quá khứ đơn|S + V2/ed|We met yesterday.
Quá khứ tiếp diễn|S + was/were + V-ing|I was sleeping.
Quá khứ hoàn thành|S + had + V3|He had left.
Quá khứ hoàn thành tiếp diễn|S + had been + V-ing|They had been waiting.
Tương lai đơn|S + will + V|I will call you.
Tương lai tiếp diễn|S + will be + V-ing|I will be working.
Tương lai hoàn thành|S + will have + V3|I will have finished.
Tương lai hoàn thành tiếp diễn|S + will have been + V-ing|By June, I will have been working here for a year.
Câu hỏi|(Wh-) + trợ động từ + S + V?|Where do you live?
Phủ định|S + trợ động từ + not + V|I don't know.
Giới từ|in (tháng, năm), on (ngày), at (giờ)|at 7, on Monday, in May
Mạo từ|a/an: chưa xác định; the: đã xác định|I saw a dog. The dog was big.
Câu điều kiện 1|If + hiện tại, S + will + V|If it rains, I will stay.
Câu điều kiện 2|If + quá khứ, S + would + V|If I had time, I would travel.
Từ loại|danh, động, tính, trạng từ|work, run, happy, quickly"""
PH="""Nguyên âm dài và ngắn|ship, sheep, full, fool
Âm th|think, this, three, mother
Âm cuối|like, liked, rice, rise
Trọng âm từ|TAble, baNAna, comPUter
Trọng âm câu|I want to GO to the MARket.
Nối âm|check it out, turn it off
Đuôi -ed|worked, played, needed
Ngữ điệu|Are you ready? Where are you going?"""
R=[('A1','Chào hỏi, số, giờ, gia đình','Tự giới thiệu 5 câu'),('A2','Mua sắm, hỏi đường, quá khứ đơn','Kể việc hôm qua trong 1 phút'),('B1','Công việc, thì hoàn thành, email ngắn','Trả lời phỏng vấn cơ bản'),('B2','Nêu ý kiến, câu điều kiện, bài báo','Tranh luận 3 phút có dẫn chứng'),('C1','Đàm phán, thuyết trình, văn trang trọng','Trình bày 10 phút và trả lời hỏi đáp'),('C2','Sắc thái, thành ngữ, biên tập bài viết','Diễn đạt lại ý phức tạp chính xác')]
T="""She ___ to work every day.|goes|go|going
I ___ born in Dong Nai.|was|am|were
How ___ is this shirt?|much|many|long
I have lived here ___ 2020.|since|for|from
If I ___ rich, I would travel.|were|am|will be
He is interested ___ music.|in|on|at
By noon we ___ the report.|will have finished|finish|have finish
Hardly ___ I arrived when it rained.|had|have|did"""
def say(t):return f'<button type="button" class="say" data-say="{e(t)}">🔊</button>'
def ans(a,l='Xem đáp án'):return f'<details><summary>{l}</summary><p>{e(a)}</p></details>'
def tabs(items,k):
    return f'<div class="tg"><div class="chips">'+''.join(f'<button type="button" class="chip{" on" if not i else ""}" data-t="{i}">{e(n)}</button>' for i,(n,_) in enumerate(items))+'</div>'+''.join(f'<div class="pane{" on" if not i else ""}">{b}</div>' for i,(_,b) in enumerate(items))+'</div>'
def box(t,b):return f'<article><h4>{t}</h4>{b}</article>'
def grid(x):return '<div class="phrase-grid">'+''.join(x)+'</div>'
L={k:[] for k in 'nghe nói đọc viết'.split()}
for lv,n,text,qs,sp,wr in U:
    S=re.split(r'(?<=\.) ',text);plain=text.replace('*','');C=[s.replace('*','') for s in S];name=f'{lv} · {n}'
    q=''.join(f'<p>{e(a)} {say(a)}</p>'+ans(b) for a,b in (x.split('|') for x in qs.split(';')))
    fill=lambda s:re.sub(r'\*(\w+)\*',lambda m:f'<input data-a="{m[1]}" size="10" aria-label="Điền từ">',e(s))
    L['nghe'].append((name,grid([box('Nghe cả đoạn',say(plain)+ans(plain,'Xem lời thoại')),box('Nghe hiểu',q),box('Nghe điền từ',''.join(f'<p>{say(c)} {fill(s)}</p>' for s,c in zip(S,C)))])))
    L['nói'].append((name,grid([box('Đọc theo từng câu',''.join(f'<p>{say(c)} {e(c)}</p>' for c in C)),box('Phản xạ và đóng vai: trả lời thành tiếng',''.join(f'<p>{say(x)} {e(x)}</p>' for x in sp.split('|'))),box('Nói 1 phút',f'<p>Không nhìn bài, kể về chủ đề “{e(n)}” bằng ít nhất 5 câu.</p>')])))
    L['đọc'].append((name,grid([box('Bài đọc',f'<p>{e(plain)}</p>'+say(plain)),box('Câu hỏi đọc hiểu',q)])))
    order=[]
    for c in C[:3]:
        w=c[:-1].split();random.Random(c).shuffle(w);order.append(f'<p>{e(" / ".join(w))}</p>'+ans(c))
    task,model=wr.split('|')
    L['viết'].append((name,grid([box('Sắp xếp từ thành câu',''.join(order)),box('Điền từ',''.join(f'<p>{fill(s)}</p>' for s in S)),box('Viết đoạn hoặc email',f'<p>{e(task)}</p><textarea rows="5" aria-label="Bài viết"></textarea>'+ans(model,'Xem bài mẫu'))])))
tests=[]
for i,l in enumerate(T.split('\n')):
    q,*o=l.split('|');a=o[0];random.Random(q).shuffle(o)
    tests.append(box(f'Câu {i+1}',f'<p>{e(q)}</p>'+''.join(f'<button type="button" class="chip" data-ok="{int(x==a)}">{x}</button> ' for x in o)))
rm=grid([box(a,f'<p><b>Học:</b> {b}</p><p><b>Đạt khi:</b> {c}</p>') for a,b,c in R])
main=[(k,tabs(v,k)) for k,v in zip(['🎧 Nghe','🗣️ Nói','📚 Đọc','✍️ Viết'],L.values())]+[
('📐 Ngữ pháp',grid([box(a,f'<p>{e(b)}</p><p>{e(c)} {say(c)}</p>') for a,b,c in (l.split('|') for l in G.split('\n'))])),
('🔤 Phát âm',grid([box(a,f'<p>{e(b)}</p>'+say(b)) for a,b in (l.split('|') for l in PH.split('\n'))])),
('🎮 Trò chơi','<div class="chips">'+''.join(f'<button type="button" class="chip" data-game="{i}">{n}</button>' for i,n in enumerate(['Đoán nghĩa','Nghe chọn đáp án','Ghép nghĩa sang câu','Điền từ','Sắp xếp câu']))+'</div><div id="game"><p>Chọn một trò chơi ở trên.</p></div>'),
('✅ Kiểm tra đầu vào',grid(tests)),('🧭 Lộ trình A1–C2',rm)]
sec='<!--bh--><section class="section" id="lessons"><h2>Kho bài học theo kỹ năng</h2>'+tabs(main,'m')+'</section><!--/bh-->\n'
h=P('app-index.html').read_text('utf-8')
h=re.sub(r'<!--bh-->.*?<!--/bh-->\n','',h,flags=re.S)
h=re.sub(r'<section class="section curriculum-section" id="curriculum".*?</section>\n?','',h,flags=re.S)
h=h.replace('<section class="section" id="phrases">',sec+render_curriculum()+'<section class="section" id="phrases">')
# mẫu câu: ghi sẵn vào HTML
ph=''.join(f'<article><h3>{n}</h3>'+''.join('<button type="button" class="phrase"><b>{}</b><span>{}</span></button>'.format(*r.split('|')) for r in b.split(';'))+'</article>' for n,b in re.findall(r"^'([^']+)':`([^`]+)`",P('extra.js').read_text('utf-8'),re.M))
h=re.sub(r'(<div class="phrase-grid" id="phraseList">).*?(</div>)',lambda m:m[1]+ph+m[2],h,count=1,flags=re.S)
if 'href="#lessons"' not in h:h=h.replace('<a href="#learn">','<a href="#lessons">Kho bài học</a><a href="#learn">',1)
P('app-index.html').write_text(h,'utf-8')
# chương trình chi tiết cho trang Khóa học
c=json.loads(P('seo.json').read_text('utf-8'))
for p in c['trang']:
    if p['slug']=='khoa-hoc':
        p['body']=p['body'].split('<!--ct-->')[0]+'<!--ct--><h2>Chương trình tự học theo cấp độ</h2>'+''.join(f'<h3>Cấp {a}</h3><p>Nội dung: {b}. Hoàn thành khi: {d.lower()}.</p>' for a,b,d in R)
P('seo.json').write_text(json.dumps(c,ensure_ascii=False,indent=1),'utf-8')
