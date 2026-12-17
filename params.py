from pathlib import Path
import re,json,xml.etree.ElementTree as ET
params=json.load(open('upstream/params.json'))['params'][:66]
def par(k,n,o=[]):return dict(key=k,name=n,options=o)
params += [par('bank','BANK',['Factory A','Factory B']),par('patch','PATCH',[str(i+1) for i in range(64)])]
params += [par('pan_'+str(i),'VOICE '+str(i)) for i in range(1,9)]
params += [par('octave','OCTAVE',['-2','-1','0','+1','+2']),par('pitch','BEND'),par('mod','MOD WHEEL'),par('hold','SUSTAIN',['OFF','ON'])]
params[2]['options']=list(map(str,range(1,9)))
pages=[('PLAY',[66,67,0,1,2,5,6,7]),('CONTROL',[3,4,8,9,76,77,78,79]),('OSCILLATORS',[22,23,24,39,25,26,27,40]),('WAVE SHAPE',[28,29,36,34,31,30,32,33]),('FILTER',list(range(42,50))),('ENVELOPES',[51,52,53,54,56,57,58,59]),('MODULATION',[10,11,12,13,14,15,19,61]),('ROUTING',[16,17,18,20,21,37,38,50]),('VARIATION',[41,35,55,60,62,63,64,65]),('STEREO',list(range(68,76)))]
ids=sum([row for _,row in pages],[])
assert sorted(ids)==list(range(80))
src=Path('upstream/dsp/obxd_plugin.cpp').read_text()
mapping=dict(re.findall(r'\{"(\w+)",\s*"[^"]+",\s*PARAM_TYPE_\w+,\s*(\w+),',src))
enum=Path('upstream/dsp/Engine/ParamsEnum.h').read_bytes().decode('latin1').split('enum ObxdParameters')[1].split('}')[0]
names=re.findall(r'\w+',enum)
assert names.index('PARAM_COUNT')==80
indices=[names.index(mapping[p['key']]) if p['key'] in mapping else -1 for p in params]
assert indices.count(-1)==5
fxb=Path('upstream/factory.fxb').read_bytes()
programs=ET.fromstring(fxb[fxb.index(b'<?xml'):fxb.index(b'</discoDSP>')+11]).find('programs')
presets=[];labels=[]
for j,p in enumerate(programs):
 values=[]
 for i in ids:
  x={66:j//64,67:(j%64)/63,77:.5,78:0,79:0}.get(i,float(p.get('Val_'+str(indices[i]),'0')))
  x=min(1.,max(0.,x))
  if i==2:x=min(7,int(31*x+.5))/7
  elif params[i].get('options'):
   n=len(params[i]['options'])-1;x=int(n*x+.5)/n
  values.append(float(x))
 presets.append(values);labels.append(p.get('programName','').strip() or f'Program {j+1}')
assert len(presets)==128
if __name__=='__main__':
 Path('src/ids.h').write_text('static const int targets[] = {'+','.join(map(str,indices))+'};\n')
 with open('src/bank.rs','w') as f:
  print('const N:usize=80;\nstatic IDS:[i32;N]=',ids,';\nstatic SPECS:[Spec;N]=[',file=f)
  for i in ids:
   p=params[i];o=p.get('options',[])
   print('Spec{key:"%s",name:"%s",lo:0.,hi:%d.,options:&%s},'%(p['key'],p['name'],len(o)-1 if o else 100,json.dumps(o)),file=f)
  print('];\nstatic BANK:[[f64;N];128]=',presets,';',file=f)
  print('static PATCH:[bool;N]=',json.dumps([indices[i]>=0 for i in ids]),';',file=f)
  print('static NAMES:[&str;128]=',json.dumps(labels,ensure_ascii=False),';',file=f)
