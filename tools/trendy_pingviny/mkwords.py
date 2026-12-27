import json,re
script="""Почему пингвины не отмораживают лапы? Целый день на льду — и ни шерсти, ни носков! Секрет — в живом теплообменнике. Тёплая кровь бежит от сердца к лапам, а вплотную рядом течёт обратно холодная. Тёплая отдаёт ей своё тепло, и оно возвращается в тело. И вот поворот: лапы пингвина холодные специально! Почти ледяные лапы почти не отдают тепло льду. А чтобы они не замёрзли совсем, тело в мороз подкачивает в них чуть больше тёплой крови. Такой же трюк у уток и чаек. А у нас с тобой эта система слабенькая — поэтому пальцы на морозе и мёрзнут. А у тебя зимой мёрзнут ноги? Пиши в комментариях!"""
sw=[w for w in json.load(open('scribe.json'))['words'] if w['type']=='word' and w['text'] not in ('-','—')]
toks=script.split()
n=lambda s: re.sub(r'[^а-яa-z]','',s.lower().replace('ё','е'))
out=[];i=0
for tk in toks:
    if tk=='—':
        out.append({'text':'—','type':'word','start':out[-1]['end'],'end':out[-1]['end']}); continue
    w=sw[i]; assert n(w['text'])==n(tk),(w['text'],tk); i+=1
    out.append({'text':tk,'type':'word','start':w['start'],'end':w['end']})
assert i==len(sw)
json.dump({'words':out},open('words.json','w'),ensure_ascii=False,indent=1); print('ok',len(out),out[-1])
