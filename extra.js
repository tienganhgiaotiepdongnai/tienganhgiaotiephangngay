(()=>{'use strict';
const P={
'Chào hỏi':`Nice to meet you.|Rất vui được gặp bạn.;How have you been?|Dạo này bạn thế nào?;What do you do?|Bạn làm nghề gì?;Where are you from?|Bạn quê ở đâu?;Long time no see!|Lâu quá không gặp!;Have a nice day.|Chúc một ngày tốt lành.`,
'Gia đình':`How many people are in your family?|Nhà bạn có mấy người?;I live with my parents.|Tôi sống với bố mẹ.;Do you have any children?|Bạn có con chưa?;My son is in grade three.|Con trai tôi học lớp ba.;We eat dinner together.|Chúng tôi ăn tối cùng nhau.;I take after my mother.|Tôi giống mẹ.`,
'Đi chợ, mua sắm':`How much is this?|Cái này bao nhiêu tiền?;That's too expensive.|Đắt quá.;Can you give me a discount?|Bớt cho tôi được không?;Can I try it on?|Tôi mặc thử được không?;Do you have a smaller size?|Có cỡ nhỏ hơn không?;Can I pay by card?|Tôi trả bằng thẻ được không?`,
'Ăn uống':`A table for two, please.|Cho bàn hai người.;Can I see the menu?|Cho tôi xem thực đơn.;I'll have the chicken rice.|Cho tôi cơm gà.;Not too spicy, please.|Đừng cay quá nhé.;This is delicious.|Món này ngon quá.;Can we have the bill?|Tính tiền giúp chúng tôi.`,
'Hỏi đường':`Where is the bus stop?|Trạm xe buýt ở đâu?;Go straight ahead.|Đi thẳng.;Turn left at the lights.|Rẽ trái ở đèn giao thông.;It's next to the bank.|Nó ở cạnh ngân hàng.;How far is it?|Cách đây bao xa?;I think I'm lost.|Tôi nghĩ mình bị lạc.`,
'Đi lại':`Please take me to this address.|Đưa tôi đến địa chỉ này.;How long does it take?|Đi mất bao lâu?;Please stop here.|Dừng ở đây giúp tôi.;The traffic is terrible.|Kẹt xe quá.;I need to fill up the tank.|Tôi cần đổ đầy bình.;When is the next bus?|Chuyến xe sau lúc mấy giờ?`,
'Công ty, nhà máy':`What time does the shift start?|Ca làm bắt đầu lúc mấy giờ?;Please wear your safety gear.|Hãy mặc đồ bảo hộ.;The machine is not working.|Máy không chạy.;I'll check and report back.|Tôi sẽ kiểm tra rồi báo lại.;Could you show me how?|Chỉ tôi cách làm được không?;I'd like to take a day off.|Tôi xin nghỉ một ngày.`,
'Điện thoại':`May I speak to Lan?|Cho tôi gặp Lan.;Who's calling, please?|Ai đang gọi vậy ạ?;Please hold on.|Xin giữ máy.;Can I take a message?|Bạn cần nhắn gì không?;I'll call you back.|Tôi sẽ gọi lại.;The line is breaking up.|Sóng chập chờn quá.`,
'Sức khỏe':`I don't feel well.|Tôi thấy không khỏe.;I have a headache.|Tôi bị đau đầu.;Where is the nearest pharmacy?|Hiệu thuốc gần nhất ở đâu?;I need to see a doctor.|Tôi cần đi khám.;Please call an ambulance.|Gọi xe cấp cứu giúp.;Get well soon.|Mau khỏe nhé.`,
'Trường học':`May I come in?|Em xin phép vào lớp.;Could you say that again?|Thầy nói lại được không?;How do you spell it?|Từ đó đánh vần thế nào?;What does this mean?|Cái này nghĩa là gì?;I've finished my homework.|Em làm xong bài rồi.;I have a question.|Em có câu hỏi.`,
'Thời gian, thời tiết':`What time is it?|Mấy giờ rồi?;It's half past seven.|Bảy giờ rưỡi.;See you on Monday.|Hẹn gặp thứ Hai.;It looks like rain.|Trời có vẻ sắp mưa.;It's so hot today.|Hôm nay nóng quá.;Don't forget your raincoat.|Đừng quên áo mưa.`,
'Cảm ơn, xin lỗi':`Thanks for your help.|Cảm ơn bạn đã giúp.;You're welcome.|Không có chi.;I'm sorry I'm late.|Xin lỗi tôi đến trễ.;No problem.|Không sao đâu.;Excuse me.|Xin lỗi, cho hỏi.;I really appreciate it.|Tôi rất biết ơn.`};
const $=s=>document.querySelector(s),btn=(t,f)=>{const b=document.createElement('button');b.type='button';b.className='chip';b.textContent=t;b.onclick=()=>f(b);return b};
const names=Object.keys(P),out=$('#phraseList');
function show(k){out.innerHTML=(k?[k]:names).map(n=>`<article><h3>${n}</h3>${P[n].split(';').map(r=>{const[a,v]=r.split('|');return `<button type="button" class="phrase"><b>${a}</b><span>${v}</span></button>`}).join('')}</article>`).join('')}
['',...names].forEach(n=>$('#phraseChips').append(btn(n||'Tất cả',b=>{$('#phraseChips .on')?.classList.remove('on');b.classList.add('on');show(n)})));
$('#phraseChips .chip').classList.add('on');show('');
out.onclick=e=>{const p=e.target.closest('.phrase');if(p&&window.speechSynthesis){speechSynthesis.cancel();const u=new SpeechSynthesisUtterance(p.querySelector('b').textContent);u.lang='en-US';u.rate=.88;speechSynthesis.speak(u)}};
for(const id of ['vocabTopic','vocabSort','dialogueTopic']){const s=$('#'+id),box=document.createElement('div');box.className='chips';s.closest('.filters').after(box);s.hidden=true;
const draw=()=>box.replaceChildren(...[...s.options].map(o=>{const b=btn(o.text,()=>{s.value=o.value;s.dispatchEvent(new Event('change'));draw()});if(o.value===s.value)b.classList.add('on');return b}));
new MutationObserver(draw).observe(s,{childList:true});draw()}
const all=document.createElement('div');all.className='skills-all';$('#skillContent').after(all);$('#skillSwitch').hidden=$('#skillContent').hidden=true;
const skills=l=>{const d=window.LEARNING_DATA.levels[l].skills;all.innerHTML=[['listening','🎧 Nghe'],['speaking','🗣️ Nói'],['reading','📚 Đọc'],['writing','✍️ Viết']].map(([k,t])=>`<article><h4>${t}: ${d[k].title}</h4><p>${d[k].goal}</p><ol>${d[k].tasks.map(x=>`<li>${x}</li>`).join('')}</ol></article>`).join('')};
document.querySelectorAll('.level-card').forEach(b=>b.addEventListener('click',()=>skills(b.dataset.level)));skills('beginner');
})();
(()=>{
const say=t=>{if(!window.speechSynthesis)return;speechSynthesis.cancel();const u=new SpeechSynthesisUtterance(t);u.lang='en-US';u.rate=.85;speechSynthesis.speak(u)};
const mix=a=>a.sort(()=>Math.random()-.5);
function game(k){
const all=[...document.querySelectorAll('#phraseList .phrase')].map(p=>[p.querySelector('b').textContent,p.querySelector('span').textContent]);
const [en,vi]=mix(all.slice())[0],box=document.querySelector('#game');
const opts=i=>mix([[en,vi][i],...mix(all.filter(x=>x[0]!==en)).slice(0,3).map(x=>x[i])]).map(o=>`<button type="button" class="chip" data-ok="${+(o===[en,vi][i])}">${o}</button>`).join(' ');
const words=en.split(' '),w=words[words.length-1].replace(/[^a-z']/gi,'');
box.innerHTML=[`<p><b>${en}</b></p>${opts(1)}`,`<button type="button" class="say" data-say="${en}">🔊 Nghe</button><p></p>${opts(0)}`,`<p><b>${vi}</b></p>${opts(0)}`,`<p>${vi}</p><p>${en.replace(w,`<input data-a="${w}" aria-label="Điền từ">`)}</p>`,`<p>${vi}</p><p>${mix(words.slice()).join(' / ')}</p><details><summary>Xem đáp án</summary><p>${en}</p></details>`][k]+`<p><button type="button" class="chip on" data-game="${k}">Câu tiếp theo</button></p>`}
document.addEventListener('click',ev=>{const b=ev.target.closest('button');if(!b)return;const d=b.dataset;
if(d.say)say(d.say);
if(d.game)game(+d.game);
if(d.ok)b.style.background=d.ok==='1'?'#b9efc5':'#ffc9c9';
if(d.t){const g=b.closest('.tg'),kids=[...g.children];[...kids[0].children].forEach(x=>x.classList.toggle('on',x===b));kids.slice(1).forEach((x,i)=>x.classList.toggle('on',i===+d.t))}});
document.addEventListener('input',ev=>{const i=ev.target;if(i.dataset.a)i.style.background=i.value.trim().toLowerCase()===i.dataset.a.toLowerCase()?'#b9efc5':''});
})();
