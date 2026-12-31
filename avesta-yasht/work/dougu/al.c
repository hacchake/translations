#include <stdlib.h>
#include <string.h>
// affine global alignment; X=ocr Y=text. gap in X (text supplied) cheap extension. unc: uncertain X
int al(int n,int m,const int*x,const int*y,const int*wild,int*mp,int freeend){
 int W=m+1; int*M=malloc(W*4),*I=malloc(W*4),*D=malloc(W*4),*M2=malloc(W*4),*I2=malloc(W*4),*D2=malloc(W*4);
 unsigned char*T=malloc((size_t)(n+1)*W); const int NEG=-100000000;
 #define MX(a,b) ((a)>(b)?(a):(b))
 for(int j=0;j<=m;j++){M[j]=j?NEG:0;I[j]=j?-60:NEG;D[j]=NEG;T[j]=1|(j>1?4:0);} T[0]=0;
 int bi=0,bj=0,bs=NEG;
 for(int i=1;i<=n;i++){ unsigned char*t=T+(size_t)i*W;
  M2[0]=NEG;I2[0]=NEG;D2[0]=-20-6*i;t[0]=2|8;
  for(int j=1;j<=m;j++){
   int p=MX(M[j-1],MX(I[j-1],D[j-1])); int fr=p==M[j-1]?0:(p==I[j-1]?1:2);
   int s=wild[i-1]?-2:(x[i-1]==y[j-1]?10:-12);
   M2[j]=p+s; unsigned char c=fr<<4;
   int a=MX(M2[j-1],D2[j-1])-25,b=I2[j-1]-(j%1?0:0)-0; // extension free
   int fa=M2[j-1]>=D2[j-1]?0:2;
   if(b-1>=a){I2[j]=b-1+1;c|=4;}else{I2[j]=a;c|=0;} c|=(fa==2)?64:0;
   int d0=MX(M[j],I[j])-(wild[i-1]?3:14),d1=D[j]-(wild[i-1]?2:8);
   if(d1>=d0){D2[j]=d1;c|=8;}else D2[j]=d0; if(I[j]>M[j])c|=128;
   t[j]=c;}
  int*q=M;M=M2;M2=q;q=I;I=I2;I2=q;q=D;D=D2;D2=q;
  if(i==n){ if(freeend){for(int j=0;j<=m;j++){int v=MX(M[j],D[j]);if(v>bs){bs=v;bj=j;}}} else {bj=m;bs=MX(M[m],MX(I[m],D[m]));} }
 }
 int i=n,j=bj,st=(bs==M[bj])?0:(bs==I[bj]?1:2);
 for(int k=0;k<n;k++)mp[k]=-1;
 while(i>0||j>0){ if(j==0){i--;continue;} if(i==0){j--;continue;} unsigned char c=T[(size_t)i*W+j];
  if(st==0){mp[i-1]=j-1;st=(c>>4)&3;i--;j--;}
  else if(st==1){int e=c&4;st=e?1:((c&64)?2:0);j--;}
  else{int e=c&8;st=e?2:((c&128)?1:0);i--;}}
 free(T);free(M);free(I);free(D);free(M2);free(I2);free(D2);return bj;}
