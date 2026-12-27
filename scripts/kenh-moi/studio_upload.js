// Studio upload helper for the 4 new channels. Paste in a studio.youtube.com tab after setting window.R (raw base at a commit).
(async()=>{
const CH={hd:'hieu-doi',dtv:'doi-co-gi-hay',mct:'mot-chut-tri-thuc',mm:'mo-mang'};
const sl=ms=>new Promise(r=>setTimeout(r,ms));
window.__sl=sl;
window.__load=async(id)=>{const ch=CH[id.split('-')[0]];const m=(await (await fetch(R+'media/kenh-moi/'+ch+'/meta.json')).json())[id];
 const v=await (await fetch(R+'media/kenh-moi/'+ch+'/'+m.file)).blob();
 const tp=id.includes('-s')?m.thumb.replace('.jpg','_doc.jpg'):m.thumb;
 const t=await (await fetch(R+'media/kenh-moi/'+ch+'/'+tp)).blob();
 window.F=window.F||{};F[id]={m,v:new File([v],m.file,{type:'video/mp4'}),t:new File([t],tp.split('/').pop(),{type:'image/jpeg'})};return [id,v.size,t.size];};
window.__setf=(inp,f)=>{const dt=new DataTransfer();dt.items.add(f);inp.files=dt.files;inp.dispatchEvent(new Event('input',{bubbles:true}));inp.dispatchEvent(new Event('change',{bubbles:true}));};
window.__open=async(id)=>{(document.querySelector('ytcp-button.ytcpAppHeaderCreateIcon')||document.querySelector('#create-icon')).click();await sl(1200);
 const it=[...document.querySelectorAll('tp-yt-paper-item')].find(e=>/Tải video lên|Upload video/.test(e.innerText));if(!it)return 'noitem';it.click();await sl(3000);
 const inp=document.querySelector('ytcp-uploads-file-picker input[type=file]');if(!inp)return 'noinput';__setf(inp,F[id].v);return 'ok';};
window.__txt=(el,t)=>{el.focus();document.execCommand('selectAll');document.execCommand('insertText',false,t);};
window.__fill=async(id,thumb)=>{const d=document.querySelector('ytcp-uploads-dialog');
 const tt=d.querySelector('#title-textarea #textbox');const de=d.querySelector('#description-textarea #textbox');if(!tt)return 'notitle';
 __txt(tt,F[id].m.title);await sl(300);__txt(de,F[id].m.desc);await sl(300);
 const nk=d.querySelector('tp-yt-paper-radio-button[name="VIDEO_MADE_FOR_KIDS_NOT_MFK"]');nk&&nk.click();
 let th='skip';if(thumb){const fl=d.querySelector('input#file-loader');if(fl){__setf(fl,F[id].t);th='set';}else th='nofl';}
 return [tt.innerText.slice(0,40),th];};
window.__nx=async(n)=>{for(let i=0;i<n;i++){document.querySelector('ytcp-uploads-dialog #next-button').click();await sl(1500);}
 const b=document.querySelector('ytcp-uploads-dialog #second-container-expand-button');b&&b.click();await sl(800);
 const a=[...document.querySelectorAll('ytcp-uploads-dialog a')].map(a=>a.href).filter(h=>/youtu\.be|shorts\//.test(h));return a;};
return 'helpers ok';
})()
