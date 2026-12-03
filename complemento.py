import subprocess,json,pathlib,csv,re,time,hashlib
import numpy as np
from PIL import Image,ImageDraw
BASE=pathlib.Path(__file__).resolve().parents[2]
OUT=BASE/'outputs/Lab07_complemento';OUT.mkdir(exist_ok=True)
TMP=BASE/'work/lab7';SRC=TMP/'foa.MTS'
FF='C:/Users/andre/Documents/Codex/Entregas/Peralta-teste-pacote/PeraltaStudio-0.3/bin/ffmpeg.exe'
FP=str(pathlib.Path(FF).with_name('ffprobe.exe'))
commands=[]
def run(args):
 commands.append(args);r=subprocess.run(args,capture_output=True)
 if r.returncode:raise RuntimeError(r.stderr.decode(errors='replace')[-3000:])
 return r.stdout
def probe(p):return json.loads(run([FP,'-v','error','-select_streams','v:0','-show_frames','-show_entries','frame=pict_type,pkt_size','-of','json',str(p)]))['frames']
selection=json.loads((TMP/'selecao.json').read_text())['selected']
results=[];frame_rows=[]
configs=[('H261','h261','avi'),('H263','h263','avi'),('H264_Base','libx264','mp4'),('H264_Main','libx264','mp4'),('H265','libx265','mp4')]
for idx,sel in enumerate(selection):
 label=['lento','medio','rapido'][idx];start=sel['start'];ref=TMP/f'{label}.y4m'
 vf='yadif=mode=send_frame:parity=auto:deint=all,scale=1920:1080,setsar=1,scale=352:198:flags=lanczos,pad=352:288:0:45:black,setsar=1,fps=30000/1001,format=yuv420p'
 run([FF,'-v','error','-y','-ss',str(start),'-i',str(SRC),'-map','0:v:0','-t','8','-vf',vf,'-an','-f','yuv4mpegpipe',str(ref)])
 run([FF,'-v','error','-y','-i',str(ref),'-an','-c:v','libx264','-qp','0',str(OUT/f'{label}_referencia.mp4')])
 for codec,encoder,ext in configs:
  for mode in ['br400','qp']:
   dest=OUT/f'{label}_{codec}_{mode}.{ext}';args=[FF,'-v','error','-y','-i',str(ref),'-an','-c:v',encoder]
   if encoder in ['h261','h263']:args+=['-g','12']+(['-b:v','400k'] if mode=='br400' else ['-q:v','8'])
   elif encoder=='libx264':args+=['-profile:v','baseline' if codec.endswith('Base') else 'main','-preset','medium','-g','60','-bf','0' if codec.endswith('Base') else '2','-x264-params','ref=1:keyint=60:min-keyint=1:scenecut=40']+(['-b:v','400k'] if mode=='br400' else ['-qp','28'])
   else:args+=['-preset','medium','-g','60','-bf','2','-x265-params','ref=1:keyint=60:min-keyint=1:scenecut=40:open-gop=0:log-level=error']+(['-b:v','400k'] if mode=='br400' else ['-qp','28'])
   t=time.perf_counter();run(args+[str(dest)]);elapsed=time.perf_counter()-t
   frames=probe(dest);n=len(frames); sizes=[int(x.get('pkt_size',0)) for x in frames];types=[x.get('pict_type','?') for x in frames]
   log=OUT/f'{label}_{codec}_{mode}_psnr.log'
   run([FF,'-v','error','-y','-i',str(dest),'-i',str(ref),'-filter_complex',f'[0:v]settb=AVTB,setpts=PTS-STARTPTS[a];[1:v]settb=AVTB,setpts=PTS-STARTPTS[b];[a][b]psnr=stats_file={log.name}','-f','null','-']) if False else None
   # Relative log path avoids Windows drive colon in filter syntax.
   psnrlog=(pathlib.Path.cwd()/f'psnr_{label}_{codec}_{mode}.log')
   run([FF,'-v','error','-i',str(dest),'-i',str(ref),'-filter_complex',f'[0:v]settb=AVTB,setpts=PTS-STARTPTS[a];[1:v]settb=AVTB,setpts=PTS-STARTPTS[b];[a][b]psnr=stats_file={psnrlog.name}','-f','null','-'])
   txt=psnrlog.read_text();log.write_text(txt);psnrlog.unlink()
   mse=[float(x) for x in re.findall(r'mse_avg:([\d.]+)',txt)];ps=[float(x) for x in re.findall(r'psnr_avg:([\d.]+)',txt)]
   assert len(mse)==n,(len(mse),n)
   avg=float(10*np.log10(255**2/np.mean(mse)));duration=n/(30000/1001);kbps=sum(sizes)*8/1000/duration
   row={'trecho':label,'inicio_s':start,'duracao_s':duration,'MAD_selecao':sel['mad'],'codec':codec,'modo':mode,'quadros':n,'PSNR_dB':avg,'PSNR_min_dB':min(ps),'kbps':kbps,'razao':n*352*288*1.5/sum(sizes),'tempo_s':elapsed,'I':types.count('I'),'P':types.count('P'),'B':types.count('B'),'desconhecidos':types.count('?')}
   for typ in ['I','P','B']:
    v=[s for s,t in zip(sizes,types) if t==typ];row[f'{typ}_kB']=sum(v)/len(v)/1000 if v else None;row[f'{typ}_PSNR']=float(np.mean([v for v,t in zip(ps,types) if t==typ])) if v else None
   results.append(row)
   for k,(typ,size,v) in enumerate(zip(types,sizes,ps)):frame_rows.append({'trecho':label,'codec':codec,'modo':mode,'quadro':k,'tipo':typ,'bytes':size,'PSNR_dB':v})
   if mode=='br400':
    for typ in ['I','P','B']:
     if typ not in types:continue
     k=types.index(typ);imgs=[]
     for source in [ref,dest]:
      raw=run([FF,'-v','error','-i',str(source),'-vf',f'select=eq(n\\,{k})','-frames:v','1','-f','rawvideo','-pix_fmt','rgb24','-'])
      imgs.append(Image.frombytes('RGB',(352,288),raw))
     pair=Image.new('RGB',(704,316),'white');d=ImageDraw.Draw(pair);d.text((8,6),f'Referencia | {label} {codec} {typ} quadro {k}',fill='black');pair.paste(imgs[0],(0,28));pair.paste(imgs[1],(352,28));pair.save(OUT/f'{label}_{codec}_{typ}_par.png')
   print(label,codec,mode,round(avg,2),round(kbps,2),flush=True)
for name,rows in [('resultados.csv',results),('quadros.csv',frame_rows)]:
 with (OUT/name).open('w',newline='',encoding='utf-8-sig') as f:w=csv.DictWriter(f,fieldnames=list(rows[0]));w.writeheader();w.writerows(rows)
(OUT/'resultados.json').write_text(json.dumps(results,indent=2),encoding='utf8')
(OUT/'comandos.json').write_text(json.dumps(commands,indent=2),encoding='utf8')
(OUT/'selecao.json').write_text(json.dumps(selection,indent=2))
(OUT/'origem_sha256.txt').write_text(hashlib.sha256(SRC.read_bytes()).hexdigest()+'  foa.MTS\n')
(OUT/'ffmpeg_version.txt').write_bytes(run([FF,'-version']))
print('CONCLUIDO',flush=True)
