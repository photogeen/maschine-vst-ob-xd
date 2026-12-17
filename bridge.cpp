#include "upstream/dsp/obxd_plugin.cpp"
#include "src/ids.h"
extern "C" {
void* ob_new(){
 auto p=new obxd_instance_t{};
 p->synth=new SynthEngine();
 p->synth->setSampleRate(44100);
 p->synth->procEconomyMode(1);
 p->synth->setPlayHead(120,0);
 return p;
}
void ob_drop(obxd_instance_t* p){delete p->synth;delete p;}
void ob_rate(obxd_instance_t* p,double rate){p->synth->setSampleRate(rate);p->synth->procEconomyMode(1);}
void ob_set(obxd_instance_t* p,int i,float x){
 if(i<0||i>=80||targets[i]<0)return;
 v2_apply_param_direct(p,targets[i],i==2?x*7.f/31.f:x);
}
void ob_midi(obxd_instance_t* p,const uint8_t* m){
 if(m[0]==176 && m[1]==123){p->synth->sustainOff();p->synth->allNotesOff();return;}
 v2_on_midi(p,m,3,2);
}
void ob_song(obxd_instance_t* p,double beat,double bpm,int playing){
 if(playing && bpm>0)p->synth->setPlayHead(bpm,beat*60.0/bpm);
}
void ob_render(obxd_instance_t* p,float* l,float* r,int n){
 for(int i=0;i<n;++i){float a=0,b=0;p->synth->processSample(&a,&b);l[i]=a*.5f;r[i]=b*.5f;}
}
}
