# Paso 2 del filtro de guiones: python3 medir_guion.py guion.txt   (una frase por línea: "Personaje: texto"; "# Lugar" cambia de lugar; "@dato: valor" y "(acción)" no se cuentan)
import re,sys
def medir(texto):
    L=[];lug=[]
    for l in texto.splitlines():
        l=l.strip()
        if l.startswith(('@','(')):continue
        if l.startswith('#'):lug.append(l[1:].strip().lower())
        elif ':' in l:q,t=l.split(':',1);L.append((q.strip().lower(),len(re.findall(r'\w+',re.sub(r'\[[^\]]*\]|\([^)]*\)','',t)))))
    if not L:return [('Tiene diálogos',0,False)]
    w=[n for _,n in L];q={a for a,_ in L}-{'narrador'}
    return [('Palabras (65 a 90)',sum(w),65<=sum(w)<=90),('Primera frase (máx. 8, o 12 con narrador)',w[0],w[0]<=(12 if L[0][0]=='narrador' else 8)),('Promedio por frase (máx. 6)',round(sum(w)/len(w),1),sum(w)/len(w)<=6),('Frases de más de 10 (máx. 1)',sum(x>10 for x in w),sum(x>10 for x in w)<=1),('Personajes que hablan (máx. 3)',len(q),len(q)<=3),('Lugares (mín. 3)',len(set(lug)),len(set(lug))>=3)]
if __name__=='__main__':
    for n,v,ok in medir(open(sys.argv[1],encoding='utf8').read()):print('✅' if ok else '❌',n,v)
