/* Exact f(n) for n<=N (Erdos 1054 / OEIS A167485):
   f(n)=least m whose increasing divisors have a prefix summing to n, 0 if none found.
   Scans m=1,2,... in order; first time a prefix sum n is seen, m is minimal.
   Stops when every n<=N, n!=2,5 is found; then all values are exact.
   Usage: ./compute N B output.txt   (B = search cap for m) */
#include <stdio.h>
#include <stdlib.h>
int main(int argc,char**argv){
 if(argc!=4){fprintf(stderr,"usage: compute N B out\n");return 2;}
 int N=atoi(argv[1]); int B=atoi(argv[2]);
 int *spf=calloc(B+1,sizeof(int));
 for(int i=2;i<=B;i++) if(!spf[i]){spf[i]=i; if((long long)i*i<=B) for(long long j=1LL*i;j<=B;j+=i) if(!spf[j]) spf[j]=i;}
 spf[1]=1;
 int *f=calloc(N+1,sizeof(int));
 int remaining=N-2; /* n=1..N except 2,5 */
 int divs[8192]; int lastm=0;
 for(int m=1;m<=B && remaining>0;m++){
   int x=m,primes[16],exps[16],np=0;
   while(x>1){int p=spf[x],e=0; while(x%p==0){x/=p;e++;} primes[np]=p;exps[np]=e;np++;}
   int nd=1; divs[0]=1;
   for(int i=0;i<np;i++){int cur=nd; long long mul=1;
     for(int e=1;e<=exps[i];e++){mul*=primes[i]; for(int j=0;j<cur;j++) divs[nd++]=(int)(divs[j]*mul);}}
   for(int i=1;i<nd;i++){int v=divs[i],j=i-1; while(j>=0&&divs[j]>v){divs[j+1]=divs[j];j--;} divs[j+1]=v;}
   long long s=0;
   for(int i=0;i<nd;i++){s+=divs[i]; if(s>N)break; if(!f[s]){f[s]=m;remaining--;lastm=m;}}
 }
 printf("N=%d capB=%d remaining=%d last_m_needed=%d\n",N,B,remaining,lastm);
 if(remaining){printf("INCOMPLETE\n");return 1;}
 FILE*o=fopen(argv[3],"w");
 for(int n=0;n<=N;n++) fprintf(o,"%d %d\n",n,n==0?1:f[n]);
 fclose(o);
 int mx=0,arg=0; double mxr=0; int argr=0;
 for(int n=1;n<=N;n++){if(f[n]>mx){mx=f[n];arg=n;}
   if(n>5&&(double)f[n]/n>mxr){mxr=(double)f[n]/n;argr=n;}}
 printf("max_f=%d at n=%d\nmax_ratio=%.10f at n=%d f=%d\n",mx,arg,mxr,argr,f[argr]);
 for(int p=10;p<=N;p*=10) printf("f(%d)=%d\n",p,f[p]);
 /* ratio records */
 double best=0; printf("ratio_records:");
 for(int n=6;n<=N;n++){double r=(double)f[n]/n; if(r>best){best=r;printf(" %d:%.4f",n,r);}}
 printf("\n");
 return 0;
}
