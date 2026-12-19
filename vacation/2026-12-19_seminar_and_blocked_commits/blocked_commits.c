/* blocked_commits.c -- blocked-commit gravity test (NOTE Section 3 + Amendment 1).
 * Hexagonal lattice, L x L rhombic torus, axial coords (i,j).
 * Cartesian: X = i + j/2, Y = j*sqrt(3)/2.  Norm of offset (a,b) = a^2 + a*b + b^2.
 * A source (disc or ring) is committed first. Then commits aim at uniform random
 * sites; an occupied target sends the commit to a uniformly random free site on the
 * smallest-norm shell around it that has one (search up to norm 64^2).
 * Output, at fill 10/30/50%: per log bin of the AIMED site's distance r from the
 * source centre: sum of radial bump component, count, sum of bump length; and
 * occupancy of sites per bin, plus the far band 400 < r < 480.
 * Usage: blocked_commits <shape: disc|ring> <seed> <L>
 */
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <math.h>
#include <stdint.h>

#define NBIN 24
#define RMIN 32.0
#define RMAX 320.0
#define MAXN (64*64)

static uint64_t rs;
static inline uint64_t rnd(void){ rs ^= rs>>12; rs ^= rs<<25; rs ^= rs>>27; return rs*2685821657736338717ULL; }
static inline uint32_t rndu(uint32_t n){ return (uint32_t)(((rnd()>>32) * (uint64_t)n) >> 32); }

typedef struct { int a,b,n; } Off;
static int cmpoff(const void*x,const void*y){ return ((Off*)x)->n - ((Off*)y)->n; }

static int L;
static inline int wrap(int v){ v%=L; return v<0?v+L:v; }

/* minimum-image Cartesian displacement from (ci,cj) to (i,j) on the rhombic torus */
static void disp(int i,int j,int ci,int cj,double*X,double*Y){
  int di=i-ci, dj=j-cj; double best=1e300,bx=0,by=0;
  di = ((di%L)+L)%L; dj=((dj%L)+L)%L;
  if(di>=L/2) di-=L; if(dj>=L/2) dj-=L;
  for(int s=-1;s<=1;s++) for(int t=-1;t<=1;t++){
    int a=di+s*L, b=dj+t*L; double x=a+0.5*b, y=b*0.8660254037844386, d=x*x+y*y;
    if(d<best){best=d;bx=x;by=y;}
  }
  *X=bx;*Y=by;
}

static int binof(double r){
  if(r<RMIN||r>=RMAX) return -1;
  int k=(int)floor(NBIN*log10(r/RMIN)/log10(RMAX/RMIN)); return k<0?-1:(k>=NBIN?-1:k);
}

int main(int argc,char**argv){
  if(argc<4){fprintf(stderr,"usage: %s disc|ring seed L\n",argv[0]);return 1;}
  int ring = strcmp(argv[1],"ring")==0; uint64_t seed=strtoull(argv[2],0,10); L=atoi(argv[3]);
  rs = 0x9E3779B97F4A7C15ULL ^ (seed*0xD1B54A32D192ED03ULL); for(int k=0;k<20;k++) rnd();
  long N=(long)L*L; unsigned char*occ=calloc(N,1); float*rad=malloc(N*sizeof(float));
  int ci=L/2,cj=L/2;
  for(int i=0;i<L;i++) for(int j=0;j<L;j++){ double X,Y; disp(i,j,ci,cj,&X,&Y); rad[(long)i*L+j]=(float)sqrt(X*X+Y*Y); }
  /* source */
  long nsrc=0;
  if(!ring){ for(long s=0;s<N;s++) if(rad[s]<16.0f){occ[s]=1;nsrc++;} }
  else {
    long ndisc=0; for(long s=0;s<N;s++) if(rad[s]<16.0f) ndisc++;
    /* exactly ndisc sites: the nearest ones at r >= 32 (ties broken by index) */
    while(nsrc<ndisc){ long best=-1; float br=1e30f;
      for(long s=0;s<N;s++) if(!occ[s]&&rad[s]>=32.0f&&rad[s]<br){br=rad[s];best=s;}
      occ[best]=1; nsrc++; }
    fprintf(stderr,"ring count=%ld disc=%ld\n",nsrc,ndisc);
  }
  /* offsets sorted by norm */
  int R=64, no=0; Off*off=malloc(sizeof(Off)*(4*R+1)*(4*R+1));
  for(int a=-2*R;a<=2*R;a++) for(int b=-2*R;b<=2*R;b++){ int n=a*a+a*b+b*b; if(n>0&&n<=MAXN){off[no].a=a;off[no].b=b;off[no].n=n;no++;} }
  qsort(off,no,sizeof(Off),cmpoff);
  double sF[NBIN]={0},sD[NBIN]={0}; long cF[NBIN]={0};
  long occn=nsrc, dropped=0, commits=0; double fills[3]={0.10,0.30,0.50}; int fi=0;
  long*cand=malloc(sizeof(long)*512);
  printf("# shape=%s seed=%llu L=%d nsrc=%ld\n",argv[1],(unsigned long long)seed,L,nsrc);
  while(fi<3){
    uint32_t ai=rndu(L), aj=rndu(L); long as=(long)ai*L+aj; long land=as; int li=ai,lj=aj;
    if(occ[as]){
      int k=0, found=0; land=-1;
      while(k<no && !found){
        int n=off[k].n, nc=0, k0=k;
        while(k<no && off[k].n==n){ int ii=wrap(ai+off[k].a), jj=wrap(aj+off[k].b); long s=(long)ii*L+jj; if(!occ[s]) cand[nc++]=k; k++; }
        if(nc){ int pick=cand[rndu(nc)]; li=wrap(ai+off[pick].a); lj=wrap(aj+off[pick].b); land=(long)li*L+lj; found=1; }
        (void)k0;
      }
      if(!found){ dropped++; continue; }
    }
    occ[land]=1; occn++; commits++;
    int b=binof(rad[as]);
    if(b>=0){
      double ax,ay,lx,ly; disp(ai,aj,ci,cj,&ax,&ay); disp(li,lj,ci,cj,&lx,&ly);
      double bx=lx-ax, by=ly-ay, r=sqrt(ax*ax+ay*ay);
      sF[b]+= (bx*ax+by*ay)/r; sD[b]+=sqrt(bx*bx+by*by); cF[b]++;
    }
    if(occn >= fills[fi]*N){
      long oc[NBIN]={0},tot[NBIN]={0}, ofar=0,tfar=0;
      for(long s=0;s<N;s++){ int bb=binof(rad[s]); if(bb>=0){tot[bb]++; oc[bb]+=occ[s];} if(rad[s]>400&&rad[s]<480){tfar++;ofar+=occ[s];} }
      printf("FILL %.2f commits %ld dropped %ld far %.6f\n",fills[fi],commits,dropped,(double)ofar/tfar);
      for(int k=0;k<NBIN;k++){
        double rc=RMIN*pow(RMAX/RMIN,(k+0.5)/NBIN);
        printf("BIN %d %.3f %.10g %ld %.10g %ld %ld\n",k,rc,sF[k],cF[k],sD[k],oc[k],tot[k]);
      }
      fi++;
    }
  }
  return 0;
}
