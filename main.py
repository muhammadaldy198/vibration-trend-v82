import os, json;
a, b= zip(*[c for c in zip(*json.load(open(os.environ.get('MAKEFUN_INPUT_DIR')+'/'+os.listdir(os.environ.get('MAKEFUN_INPUT_DIR'))[0])).values()) if c[-1]>.2]);n=len(a)//5;
c=[sorted(c)[n//2] for c in zip(*[iter(b)]*n)];n=c.index(max(c))*n;
while min(c)*1.15< b[n-1]: n-=1;
c=[a[-1]>= a[0]+14, min(c)*1.15<=max(c), c[-1]*1.15>=max(c), c[-2]*1.15>=c[-1], 0].index(0);
json.dump(dict(label='insufficient_data no_change spike_recovery sustained_rise step_stable'.split()[c], onset_time=(None, a[n])[c>1]), open(os.environ.get('MAKEFUN_INPUT_DIR')+'/../output/'+os.listdir(os.environ.get('MAKEFUN_INPUT_DIR'))[0] [:-2]+'out','w'))