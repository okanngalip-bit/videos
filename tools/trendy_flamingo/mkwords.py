import json,re
script="""Знаешь, какого цвета рождается фламинго? Серого! Птенец вылупляется пушистым серым комочком. Розовым его делает еда. Фламинго цедят воду клювом и ловят крошечных рачков и водоросли. В них есть пигменты — каротиноиды, те же, что красят морковку. Печень превращает их в краску, и за несколько лет она оседает в перьях. Нет такой еды — птица бледнеет. Поэтому в зоопарках фламинго дают особый корм. А теперь поворот. Птенца кормят оба родителя — птичьим молоком прямо из горла. И вместе с молоком к малышу уходит их краска. Пока растят птенца, мама и папа заметно бледнеют. Бледный фламинго — это заботливый родитель. А ты знал? Пиши в комментариях!"""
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
