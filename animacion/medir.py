# Mide un video terminado: python3 medir.py ../videos/nombre.mp4  (cortes, movimiento, palabras/min, silencios, volumen; la transcripción gasta créditos)
import subprocess,sys,json,numpy as np
import os,tempfile
f=os.path.abspath(sys.argv[1]);os.chdir(tempfile.mkdtemp());k=os.path.splitext(os.path.basename(f))[0];run=lambda *a:subprocess.run(a,capture_output=True)
d=float(run('ffprobe','-v','error','-show_entries','format=duration','-of','csv=p=0',f).stdout)
i=run('ffprobe','-v','error','-show_entries','stream=codec_name,width,height,r_frame_rate,bit_rate','-of','csv=p=0',f).stdout.decode().split()
r=run('ffmpeg','-v','error','-i',f,'-vf','fps=15,scale=90:160,format=gray','-f','rawvideo','-').stdout;v=np.frombuffer(r,np.uint8).reshape(-1,160,90).astype(float)
df=np.abs(np.diff(v,axis=0)).mean((1,2))
def corr(a,b):
    a=np.histogram(a,32,(0,255))[0];b=np.histogram(b,32,(0,255))[0];return np.corrcoef(a,b)[0,1]
cuts=[n+1 for n in range(1,len(df)-1) if df[n]>22 and df[n]>2.2*max(np.median(df[max(0,n-6):n+7]),2)]
c2=[]
for n in cuts:
    if not c2 or n-c2[-1]>4:c2.append(n)
mask=np.ones(len(df),bool)
for n in c2:mask[max(0,n-2):n+2]=False
a=run('ffmpeg','-v','error','-i',f,'-vn','-ac','1','-ar','16000','-f','s16le','-').stdout;x=np.frombuffer(a,np.int16)/32768
e=run('ffmpeg','-hide_banner','-i',f,'-vn','-af','ebur128','-f','null','-').stderr.decode().split('Summary:')[-1]
run('ffmpeg','-v','error','-y','-i',f,'-vn','-ac','1','-b:a','64k',k+'.mp3')
t=json.loads(run('curl','-s','https://api.elevenlabs.io/v1/speech-to-text','-F','model_id=scribe_v1','-F',f'file=@{k}.mp3').stdout);w=[z for z in t.get('words',[]) if z['type']=='word']
gaps=[w[n+1]['start']-w[n]['end'] for n in range(len(w)-1)]
print(k,i,'dur',round(d,1),'\ncortes',len(c2),'plano medio',round(d/(len(c2)+1),2),[round(n/15,1) for n in c2],'\nmovimiento dentro de plano: media',round(df[mask].mean(),2),'mediana',round(np.median(df[mask]),2),'% casi quieto(<1)',round((df[mask]<1).mean()*100))
print('palabras',len(w),'ppm',round(len(w)/d*60),'pausa máx',round(max(gaps),2),'silencio total',round(sum(g for g in gaps if g>.3),1),' '.join(z.strip() for z in e.split('\n') if 'I:' in z or 'LRA:' in z));print(t.get('text'),'\n')
run('ffmpeg','-v','error','-y','-i',f,'-vf',f'fps=36/{d},scale=200:-2,tile=12x3','-frames:v','1',k+'.png')
