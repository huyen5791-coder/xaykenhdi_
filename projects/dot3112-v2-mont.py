# Đợt 31/12: 10 video không về AI dựng lại (bản v2) bằng clip mới. Ghép clip → work/src3/mont/vNN.mp4, rồi chạy projects/NN-*/compose.py work/src3/mont/vNN.mp4 work/v2/NN.mp4
# gp/ = album Google Photos (China), ip/ = Drive 1ljou1t3G6ABmmBRHR-88AtEYjJw1YX1H, dj/ = Drive 1IrEisaNCAp6AjU8M-CgspukbC8xVOsnL
import subprocess,sys
S='/home/user/xaykenhdi_/work/src3/'
# (video, dur, [(file, start, len)])
J={54:(17.5,[('ip/IMG_7640.MOV',0,19)]),
56:(12.5,[('dj/0310.MP4',0,6),('dj/0308.MP4',0,7.5)]),
57:(14.5,[('dj/0318.MP4',0,4.5),('dj/0319.MP4',0,4),('dj/0330.MP4',3,5.3)]),
59:(29,[('gp/g06.mp4',0,16),('gp/g07.mp4',0,14)]),
62:(17.5,[('gp/g17.mp4',0,9),('gp/g16.mp4',0,6.7),('gp/g05.mp4',0,3)]),
64:(13,[('ip/IMG_7592.MOV',0,14)]),
66:(17.5,[('dj/0286.MP4',0,10),('dj/0287.MP4',0,8.5)]),
73:(13,[('ip/IMG_7542.MOV',0,7),('ip/IMG_7543.MOV',4,7)]),
76:(13,[('gp/g15.mp4',0,7),('gp/g14.mp4',2,7)]),
78:(12.5,[('ip/IMG_7639.MOV',3,7),('ip/IMG_7641.MOV',0,6.5)])}
for v in map(int,sys.argv[1:]) or J:
    d,segs=J[v]; ins=[];f=''
    for i,(fn,st,ln) in enumerate(segs):
        ins+=['-ss',str(st),'-t',str(ln),'-i',S+fn]
        f+=f'[{i}:v]scale=1080:1920:force_original_aspect_ratio=increase,crop=1080:1920,setsar=1,fps=30,format=yuv420p[v{i}];'
    f+=''.join(f'[v{i}]' for i in range(len(segs)))+f'concat=n={len(segs)}:v=1:a=0[o]'
    subprocess.run(['ffmpeg','-v','error','-y']+ins+['-filter_complex',f,'-map','[o]','-an','-c:v','libx264','-crf','18','-preset','fast',S+f'mont/v{v}.mp4'],check=True)
    print(v,'ok')
