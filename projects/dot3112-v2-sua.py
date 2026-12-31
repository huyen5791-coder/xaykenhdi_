# Đợt 31/12 bản sửa: chọn khoảnh khắc đang diễn, đẩy mặt lên trên vùng hook (zoom + face_y). Video 59/62/76 không có chủ kênh: HOOK_PERSON=work/src3/ai/cut/aNN.png (ảnh AI tách nền bằng rembg isnet-general-use; a26→59, a03→62, a20→76).
import subprocess,sys
S='/home/user/xaykenhdi_/work/src3/'
# seg: (file, start, end, zoom, face_y) ; face_y = vị trí mặt (tỉ lệ chiều cao khung dọc) để đẩy mặt lên trên vùng hook
J={
54:dict(slow=1.25,segs=[('ip/IMG_7640.MOV',7,10.5),('ip/IMG_7639.MOV',12.2,13.6),('ip/IMG_7640.MOV',15.5,18.4),('ip/IMG_7639.MOV',6.4,7.5),('ip/IMG_7641.MOV',6.0,7.3),('ip/IMG_7640.MOV',0.5,2)]),
56:dict(segs=[('ip/IMG_7592.MOV',18.5,26.5),('dj/0310.MP4',1.5,5.6)]),
57:dict(segs=[('dj/0317.MP4',0.5,4.6),('dj/0308.MP4',2.8,5.0),('dj/0287.MP4',9.5,11.6,1.3,0.42),('dj/0317.MP4',6.3,8.8),('dj/0286.MP4',11.5,13.8,1.15,0.36)]),
78:dict(segs=[('dj/0318.MP4',0,4.6,1.4,0.55),('dj/0319.MP4',0.2,4.4,1.35,0.5),('ip/IMG_7641.MOV',6.0,7.4,1.25,0.47),('dj/0330.MP4',5.5,8.1,1.3,0.45)]),
}
for v in map(int,sys.argv[1:]):
    cfg=J[v]; ins=[];f=''
    for i,sg in enumerate(cfg['segs']):
        fn,a,b=sg[:3]; z=sg[3] if len(sg)>3 else 1.0; fy=sg[4] if len(sg)>4 else 0.3
        ins+=['-ss',str(a),'-t',str(b-a),'-i',S+fn]
        hz=int(1920*z)//2*2; oy=int(max(0,min(hz-1920, fy*hz-0.33*1920)))
        sp=f",setpts={cfg.get('slow',1)}*PTS" if cfg.get('slow') else ''
        f+=f'[{i}:v]scale=-2:{hz}:force_original_aspect_ratio=increase,scale=max(iw\\,1080):-2,crop=1080:1920:(iw-1080)/2:{oy},setsar=1{sp},fps=30,format=yuv420p[v{i}];'
    n=len(cfg['segs'])
    f+=''.join(f'[v{i}]' for i in range(n))+f'concat=n={n}:v=1:a=0[o]'
    subprocess.run(['ffmpeg','-v','error','-y']+ins+['-filter_complex',f,'-map','[o]','-an','-c:v','libx264','-crf','18','-preset','fast',S+f'mont/v{v}.mp4'],check=True)
    print(v, subprocess.run(['ffprobe','-v','error','-show_entries','format=duration','-of','csv=p=0',S+f'mont/v{v}.mp4'],capture_output=True,text=True).stdout.strip())
