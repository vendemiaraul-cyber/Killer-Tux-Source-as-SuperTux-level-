import numpy as np, subprocess, mido
from scipy.io import wavfile
M='/home/claude/ny3/addon/music/mission-ny/'
for f,n,t,a in(('d_map08','fight','Syntax Error','Lola \\"BlueWorrior\\" Harvey'),('d_e2m9','roof','Nightstorm','Korp'),('d_inter','end','YOU LIVE!!!!','Stratos')):
    r,x=wavfile.read(f'/home/claude/fd/wav/{f}.wav'); x=np.vstack([x.astype(float)/32768,np.zeros((r*8,2))]); L=int(mido.MidiFile(f'/home/claude/fd/freedoom/musics/{f}.mid',clip=True).length*r); T=4*r
    y=np.vstack([x[:L],x[:T]+x[L:L+T]]); y*=.125/np.sqrt((y**2).mean()); wavfile.write(f'/home/claude/fd/wav/{n}.wav',r,(y.clip(-1,1)*32767).astype(np.int16)); subprocess.run(['ffmpeg','-v','error','-y','-i',f'/home/claude/fd/wav/{n}.wav','-c:a','libvorbis','-q:a','3',M+n+'.ogg'],check=True); print(n,'peak',np.abs(y).max().round(2))
    open(M+n+'.music','w').write(f'(supertux-music (file "{n}.ogg") (title "{t}") (authors "{a}") (license "BSD-3-Clause, from Freedoom") (loop-begin {T/r:.4f}) (loop-at {(L+T)/r:.4f}))\n')
