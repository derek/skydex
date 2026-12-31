
// MACHO tile scanner: stdin = one tile's csv; finds single bumps seen in both colours. argv: field tile outprefix
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <math.h>
#define NM 6000
static double T[NM]; static float M[2][NM],E[2][NM]; static short Q[NM][4]; static int N;
static double T2[NM]; static float M2[2][NM],E2[2][NM];
static int cmpf(const void*a,const void*b){float x=*(float*)a,y=*(float*)b;return (x>y)-(x<y);}
static float med(float*v,int n){qsort(v,n,sizeof(float),cmpf);return n%2?v[n/2]:.5f*(v[n/2-1]+v[n/2]);}
static double fa(const char*p){int g=0;double v=0;if(*p=='-'){g=1;p++;}while(*p>='0'&&*p<='9')v=v*10+(*p++-'0');if(*p=='.'){p++;double k=.1;while(*p>='0'&&*p<='9'){v+=k*(*p++-'0');k*=.1;}}if(*p=='e'||*p=='E')v*=pow(10,atoi(p+1));return g?-v:v;}
typedef struct{float base[2],sc[2],S1,S2,Sb,Sr,ta,tb,out[2];int n[2],npk;}Res;
typedef struct{double t;float z;int b;}P;
static int cmpp(const void*a,const void*b){double x=((P*)a)->t,y=((P*)b)->t;return (x>y)-(x<y);}
static int scan(double*t,float m[2][NM],float e[2][NM],int N,Res*r){
  static float v[NM],z[2][NM];static P p[2*NM];int np=0;memset(r,0,sizeof*r);
  for(int b=0;b<2;b++){int n=0;for(int i=0;i<N;i++)if(e[b][i]>0&&e[b][i]<.7)v[n++]=m[b][i];r->n[b]=n;if(n<60)return 0;r->base[b]=med(v,n);
    n=0;for(int i=0;i<N;i++)if(e[b][i]>0&&e[b][i]<.7){float s=sqrtf(1.96f*e[b][i]*e[b][i]+.0002f);float d=1-powf(10,.4f*(r->base[b]-m[b][i]));d=-d;z[b][i]=d/(s*.921f*(d>0?1+d:1));v[n++]=fabsf(z[b][i]);}
    r->sc[b]=1.4826f*med(v,n);if(r->sc[b]<.7)r->sc[b]=.7;
    for(int i=0;i<N;i++)if(e[b][i]>0&&e[b][i]<.7){p[np].t=t[i];p[np].z=z[b][i]/r->sc[b];p[np].b=b;np++;}}
  qsort(p,np,sizeof(P),cmpp);
  // runs of high points; up to 2 low points in a row tolerated
  float bS=0,b2=0;int bi=-1,bj=-1;float bB=0,bR=0;int bn=0;
  static int I[2*NM],J[2*NM];static float SS[2*NM];int nr=0;
  int i=0;while(i<np){if(p[i].z<2){i++;continue;}int j=i,last=i,low=0;float s[2]={0,0};int hi=0;int hb[2]={0,0};
    while(j<np&&low<=2){float zz=p[j].z>12?12:p[j].z;if(p[j].z>1.5){last=j;low=0;}else low++; if(low==0){s[p[j].b]+=zz;if(p[j].z>3){hi++;hb[p[j].b]++;}} j++;}
    if(hb[0]>=2&&hb[1]>=2&&hi>=5){float S=s[0]+s[1];I[nr]=i;J[nr]=last;SS[nr]=S;nr++;if(S>bS){bS=S;bi=i;bj=last;bB=s[1];bR=s[0];bn=hi;}}
    i=last+1;}
  if(bi<0)return 0;
  r->S1=bS;r->Sb=bB;r->Sr=bR;r->npk=bn;r->ta=p[bi].t;r->tb=p[bj].t;double w=r->tb-r->ta;if(w<10)w=10;double lo=r->ta-1.5*w,hi2=r->tb+1.5*w;
  for(int k=0;k<nr;k++){if(p[J[k]].t<lo||p[I[k]].t>hi2)if(SS[k]>b2)b2=SS[k];}
  r->S2=b2;int no[2]={0,0};float so[2]={0,0};for(int k=0;k<np;k++)if(p[k].t<lo||p[k].t>hi2){float q=p[k].z;if(fabsf(q)>4)q=4;so[p[k].b]+=q*q;no[p[k].b]++;}
  for(int b=0;b<2;b++)r->out[b]=no[b]?so[b]/no[b]:99;
  return no[0]>40&&no[1]>40&&bS>45&&bB>12&&bR>12&&b2<.35*bS;
}
static unsigned long long rs;static double U(){rs^=rs<<13;rs^=rs>>7;rs^=rs<<17;return (rs>>11)/9007199254740992.0;}
int main(int c,char**a){int F=atoi(a[1]),TL=atoi(a[2]);char fn[500];sprintf(fn,"%s.bin",a[3]);FILE*o=fopen(fn,"wb");sprintf(fn,"%s.pl",a[3]);FILE*pl=fopen(fn,"w");
  static char L[4000];int cur=-1;long ns=0,nc=0,nl=0,np=0,ng=0;int more=1;
  while(more){more=fgets(L,sizeof L,stdin)!=0;int sid=-1;char*f[45];int k=0;if(more){nl++;char*q=L;f[k++]=q;while(*q&&k<40){if(*q==';'){*q=0;f[k++]=q+1;}q++;}if(k<39)continue;sid=atoi(f[3]);}
    if(sid!=cur){ if(cur>=0&&N>80){ns++;Res r;
        for(int pass=0;pass<2;pass++){double te=0,u0=0,t0=0;double*tt=T;float(*mm)[NM]=M;
          if(pass){rs=(unsigned long long)F*1000003ULL*TL+cur*7919ULL+88172645463325252ULL;for(int i=0;i<5;i++)U();if(U()>.025)break;
            te=exp(log(4)+U()*log(400/4.));u0=U();t0=T[0]+U()*(T[N-1]-T[0]);for(int i=0;i<N;i++){double u=sqrt(u0*u0+pow((T[i]-t0)/te,2));double A=(u*u+2)/(u*sqrt(u*u+4));for(int b=0;b<2;b++){M2[b][i]=M[b][i]-2.5*log10(A);E2[b][i]=(E[b][i]>0&&E[b][i]<2)?E[b][i]/sqrt(A):E[b][i];}}mm=M2;}
          float(*ee)[NM]=pass?E2:E;int ok=scan(tt,mm,ee,N,&r);if(!pass&&r.n[0]>=60&&r.n[1]>=60)ng++;
          if(pass){np++;fprintf(pl,"%d,%d,%d,%.3f,%.4f,%.3f,%.3f,%.3f,%d,%d,%.1f,%.1f,%.2f,%.2f\n",F,TL,cur,te,u0,t0,r.base[0],r.base[1],r.n[1],ok,r.S1,r.S2,r.out[0],r.out[1]);}
          if(ok){int h[6]={F,TL,cur,N,pass,0};float tr[3]={te,u0,t0};fwrite(h,4,6,o);fwrite(tr,4,3,o);fwrite(&r,sizeof r,1,o);fwrite(T,8,N,o);for(int b=0;b<2;b++){fwrite(mm[b],4,N,o);fwrite(ee[b],4,N,o);}fwrite(Q,2,4*N,o);if(!pass)nc++;}
        }}
      cur=sid;N=0;}
    if(!more)break;
    if(N<NM){T[N]=fa(f[4]);M[0][N]=fa(f[9]);E[0][N]=fa(f[10]);M[1][N]=fa(f[24]);E[1][N]=fa(f[25]);Q[N][0]=f[6][0]=='W';Q[N][1]=(short)(100*fa(f[21]));Q[N][2]=(short)atoi(f[14]);Q[N][3]=(short)atoi(f[29]);N++;}
  }
  fclose(o);fclose(pl);printf("%d,%d,%ld,%ld,%ld,%ld,%ld\n",F,TL,nl,ns,ng,nc,np);return 0;}
