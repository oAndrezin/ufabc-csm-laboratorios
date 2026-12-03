"""Verificações complementares dos Labs 1–4. Não realiza testes perceptivos.

Uso: python verificar_labs.py --lab 1 --entrada originais --saida resultados
Lab 2: entrada = Lab2_arquivos.zip; Lab 4: entrada = pasta dos CSVs.
Dependências: numpy, scipy e Pillow. Os originais nunca são sobrescritos.
"""
import argparse, csv, hashlib, io, json, pathlib, warnings, zipfile
import numpy as np
from PIL import Image
from scipy.io import wavfile

def sha(b): return hashlib.sha256(b).hexdigest()
def entropy(a):
    _, n = np.unique(a, return_counts=True)
    p = n / n.sum()
    return float(-np.sum(p*np.log2(p)))

def audio(name, raw):
    with warnings.catch_warnings(record=True) as caught:
        fs, x = wavfile.read(io.BytesIO(raw))
    if x.ndim == 1: x = x[:, None]
    if x.dtype.kind == 'i':
        scale = 2**(np.iinfo(x.dtype).bits-1)
        y = x.astype(np.float64)/scale
        rail = np.sum((x == np.iinfo(x.dtype).min) | (x == np.iinfo(x.dtype).max), axis=0).tolist()
    elif x.dtype.kind == 'u':
        y = (x.astype(np.float64)-128)/128
        rail = np.sum((x == 0) | (x == 255), axis=0).tolist()
    else:
        y = x.astype(np.float64)
        rail = None
    rms = np.sqrt(np.mean(y*y,axis=0)); peaks = np.max(abs(y),axis=0)
    def db(a): return [float(20*np.log10(v)) if v>0 else None for v in a]
    result = dict(arquivo=name,sha256=sha(raw),bytes=len(raw),fs=int(fs),quadros=len(x),canais=x.shape[1],dtype_scipy=str(x.dtype),duracao_s=len(x)/fs,rms_dbfs=db(rms),pico_amostra_dbfs=db(peaks),amostras_nos_limites=rail,avisos=[str(w.message) for w in caught])
    if x.dtype.kind in 'iu':
        z=x.astype(np.int64); pred=np.zeros_like(z); pred[1:]=z[:-1]; e=z-pred
        restored=np.cumsum(e,axis=0)
        result.update(entropia_original_bit_amostra=entropy(z),entropia_residual_bit_amostra=entropy(e),reconstrucao_exata=bool(np.array_equal(z,restored)))
    return result

def paeth(x):
    a=np.zeros_like(x); b=a.copy(); c=a.copy()
    a[:,1:]=x[:,:-1]; b[1:]=x[:-1]; c[1:,1:]=x[:-1,:-1]
    p=a+b-c; pa=abs(p-a); pb=abs(p-b); pc=abs(p-c)
    return np.where((pa<=pb)&(pa<=pc),a,np.where(pb<=pc,b,c))

def image_stats(name,raw):
    x=np.asarray(Image.open(io.BytesIO(raw)))
    bgr=x[...,::-1] if x.ndim==3 and x.shape[-1]==3 else x
    return dict(arquivo=name,sha256=sha(raw),bytes=len(raw),shape=list(x.shape),dtype=str(x.dtype),pixel_topo_bgr=bgr[0,0].tolist(),pixel_centro_bgr=bgr[x.shape[0]//2,x.shape[1]//2].tolist())

def main():
    ap=argparse.ArgumentParser();ap.add_argument('--lab',type=int,choices=[1,2,3,4],required=True);ap.add_argument('--entrada',type=pathlib.Path,required=True);ap.add_argument('--saida',type=pathlib.Path,default=pathlib.Path('resultados'));args=ap.parse_args()
    out={'laboratorio':args.lab,'metodo':'Verificação numérica complementar; nenhuma nota de ouvinte gerada.'}
    if args.lab in [1,3]:
        out['audios']=[audio(f.name,f.read_bytes()) for f in sorted(args.entrada.glob('*.wav'))]
        if args.lab==1:
            pics=[f for f in sorted(args.entrada.iterdir()) if f.suffix.lower() in ['.png','.bmp','.ppm']]
            out['imagens']=[image_stats(f.name,f.read_bytes()) for f in pics]
            out['igualdade_bmp_ppm']={f.stem:bool(np.array_equal(np.array(Image.open(f)),np.array(Image.open(f.with_suffix('.ppm'))))) for f in pics if f.suffix=='.bmp' and f.with_suffix('.ppm').exists()}
            out['modelo_pcm16']={'passo':2/65536,'erro_maximo':1/65536,'erro_rms_uniforme':2/65536/np.sqrt(12),'amostras_por_periodo':{'440Hz_44100':44100/440,'440Hz_8000':8000/440,'1000Hz_8000':8},'observacao':'Limites teóricos; o erro de quantização real requer referência anterior ao quantizador.'}
    elif args.lab==2:
        z=zipfile.ZipFile(args.entrada)
        out['audios']=[audio(n,z.read('Lab2_arquivos/audios/'+n)) for n in ['21_flautaSolo.wav','22_HeavyMetal.wav']]
        out['imagens']=[]
        for name in ['23_desenhovetorial.png','24_floresta.png','73_pixelimg.png','74_ruido.png']:
            raw=z.read('Lab2_arquivos/imagens/'+name);x=np.asarray(Image.open(io.BytesIO(raw))); integer=x.astype(np.int32); ef= x.astype(np.float32)/255
            e=integer-paeth(integer); f=ef-paeth(ef)
            r=image_stats(name,raw);r.update(entropia_residual_float32=entropy(f),entropia_original_inteiros=entropy(integer),entropia_residual_inteiros=entropy(e),residuos_nulos_pct=float(100*np.mean(e==0)),verificacao_algebrica=bool(np.array_equal(e+paeth(integer),integer)))
            # A verificação acima não substitui decodificação causal independente.
            out['imagens'].append(r)
    else:
        rows=list(csv.DictReader((args.entrada/'Lab04_medidas_imagem.csv').open(encoding='utf8')))
        out['medidas_imagem']=[]
        for r in rows:
            calc=100*(1-int(r['bytes_jpeg'])/int(r['bytes_original']))
            out['medidas_imagem'].append(dict(r,reducao_recalculada=calc,arredondamento_confere=abs(calc-float(r['reducao_pct']))<=0.0051))
        notes=list(csv.DictReader((args.entrada/'Lab04_notas_A1.csv').open(encoding='utf8')))
        key={r['par']:r for r in csv.DictReader((args.entrada/'Lab04_gabarito_G4.csv').open(encoding='utf8'))}
        out['avaliacao_G4']=[dict(r,q_ffmpeg=key[r['par']]['q_ffmpeg'],original_lado=key[r['par']]['original_lado']) for r in notes]
        out['limites']='Uma resposta A1 por par. CSVs individuais de áudio não disponíveis; estatísticas de áudio do site não foram recalculadas.'
    args.saida.mkdir(parents=True,exist_ok=True)
    target=args.saida/f'Lab{args.lab:02d}_verificacao.json';target.write_text(json.dumps(out,ensure_ascii=False,indent=2,allow_nan=False),encoding='utf8');print(target)
if __name__=='__main__':main()
