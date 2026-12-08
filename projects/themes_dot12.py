# Cấu hình dựng đợt tháng 12 (#28–36): kiểu dòng, màu, bộ màu, câu chốt, thời lượng trang. Chạy file này để (tạo lại) compose.py từng video.
import glob, re, os
T={
28:('note',"dict(text=(59,44,94),badge=[(228,243,90)],badge_fg=(59,44,94),accent=(59,44,94))",
    "dict(hookA=(255,255,255),hookA_fg=(59,44,94),hookA_tape=(228,243,90),hookB=(59,44,94),hookB_fg=(255,255,255),hookB_hl=(150,120,215),sub=(228,243,90),sub_fg=(59,44,94),label_bg=(59,44,94),label_fg=(228,243,90),label_sh=(150,130,200),title_fg=(59,44,94),tape=[(228,243,90),(255,255,255)],out=(236,229,250),out_fg=(59,44,94),out_hl=(228,243,90),doodle=(59,44,94),dots=(59,44,94))",
    "[((217,204,242),'plain'),((255,255,255),'plain')]",('warning','check-mark-button'),('Chia sẻ để kết nối,','không phải để lộ hết','không phải để lộ hết'),140,[3,3,3,3]),
29:('circle',"dict(text=(30,28,26),badge=[(30,28,26)],badge_fg=(236,232,222),accent=(170,50,62))",
    "dict(hookA=(236,232,222),hookA_fg=(30,28,26),hookA_tape=(170,50,62),hookB=(30,28,26),hookB_fg=(236,232,222),hookB_hl=(170,50,62),sub=(255,228,92),sub_fg=(30,28,26),label_bg=(30,28,26),label_fg=(255,228,92),label_sh=(170,50,62),title_fg=(30,28,26),tape=[(240,236,226)],header_rule=(30,28,26),out=(236,232,222),out_fg=(30,28,26),out_hl=(255,228,92),doodle=(170,50,62),dots=(30,28,26))",
    "[((236,232,222),'plain'),((226,221,208),'plain')]",('spiral-calendar','check-mark-button'),('Năm mới không cần làm nhiều hơn,','chỉ cần làm đúng hơn','làm đúng hơn'),160,[3,3,3]),
30:('calendar',"dict(text=(90,55,40),badge=[(58,110,165)],accent=(58,110,165))",
    "dict(hookA=(255,252,247),hookA_fg=(90,55,40),hookA_tape=(58,110,165),hookB=(58,110,165),hookB_fg=(255,252,247),hookB_hl=(240,150,110),sub=(255,211,182),sub_fg=(90,55,40),label_bg=(58,110,165),label_fg=(255,252,247),label_sh=(90,55,40),title_fg=(90,55,40),tape=[(58,110,165),(255,211,182)],out=(255,252,247),out_fg=(90,55,40),out_hl=(255,211,182),doodle=(58,110,165),dots=(90,55,40))",
    "[((255,211,182),'plain'),((255,252,247),'plain')]",('spiral-calendar','check-mark-button'),('Đúng bài mà sai giai đoạn','thì vẫn không ai mua','sai giai đoạn'),150,[3,3,3]),
31:('swatch',"dict(text=(47,74,58),badge=[(255,127,110),(47,74,58)],badge_fg=(255,255,255),accent=(255,127,110))",
    "dict(hookA=(255,255,255),hookA_fg=(47,74,58),hookA_tape=(255,127,110),hookB=(191,232,214),hookB_fg=(47,74,58),hookB_hl=(255,127,110),sub=(255,127,110),sub_fg=(255,255,255),label_bg=(255,127,110),label_fg=(255,255,255),label_sh=(47,74,58),title_fg=(47,74,58),tape=[(255,127,110),(191,232,214)],out=(255,255,255),out_fg=(47,74,58),out_hl=(191,232,214),doodle=(255,127,110),dots=(47,74,58))",
    "[((222,244,234),'plain'),((255,255,255),'plain')]",('bookmark','check-mark-button'),('Trên Instagram,','bài được lưu mới là bài có giá trị','được lưu'),150,[3,3,3]),
32:('circle',"dict(text=(250,244,228),badge=[(255,200,70)],badge_fg=(31,42,68),accent=(255,200,70))",
    "dict(hookA=(31,42,68),hookA_fg=(250,244,228),hookA_tape=(255,200,70),hookB=(255,200,70),hookB_fg=(31,42,68),hookB_hl=(255,255,255),sub=(255,255,255),sub_fg=(31,42,68),label_bg=(255,200,70),label_fg=(31,42,68),label_sh=(10,16,30),title_fg=(250,244,228),tape=[(255,200,70),(255,255,255)],out=(31,42,68),out_fg=(250,244,228),out_hl=(120,100,30),doodle=(255,200,70),dots=(250,244,228))",
    "[((31,42,68),'plain'),((44,58,92),'plain')]",('megaphone','check-mark-button'),('TikTok không khó,','chỉ cần làm đúng thứ tự','đúng thứ tự'),150,[3,3,3]),
33:('box',"dict(text=(28,48,92),badge=[(28,48,92)],badge_fg=(255,214,64),accent=(190,45,55))",
    "dict(hookA=(250,250,244),hookA_fg=(28,48,92),hookA_tape=(80,120,190),hookB=(28,48,92),hookB_fg=(250,250,244),hookB_hl=(190,45,55),sub=(255,214,64),sub_fg=(28,48,92),label_bg=(28,48,92),label_fg=(255,214,64),label_sh=(80,120,190),title_fg=(28,48,92),tape=[(255,214,64),(80,120,190)],out=(250,250,244),out_fg=(28,48,92),out_hl=(255,214,64),doodle=(190,45,55),dots=(80,120,190),keep_kind=True)",
    "[((250,250,244),'grid'),((250,250,244),'grid')]",('spiral-calendar','check-mark-button'),('Lịch tốt là','lịch mình giữ được','giữ được'),150,[3.5,4,3]),
34:('stamp',"dict(text=(62,40,28),badge=[(246,237,221)],badge_fg=(62,40,28),accent=(217,119,59))",
    "dict(hookA=(204,168,128),hookA_fg=(62,40,28),hookA_tape=(246,237,221),hookB=(246,237,221),hookB_fg=(62,40,28),hookB_hl=(217,119,59),sub=(217,119,59),sub_fg=(246,237,221),label_bg=(62,40,28),label_fg=(246,237,221),label_sh=(217,119,59),title_fg=(62,40,28),tape=[(246,237,221),(217,119,59)],out=(246,237,221),out_fg=(62,40,28),out_hl=(240,190,140),doodle=(217,119,59),dots=(62,40,28))",
    "[((246,237,221),'plain'),((204,168,128),'plain')]",('writing-hand','bookmark'),('Không lộ mặt vẫn được nhớ,','nếu có dấu ấn riêng','dấu ấn riêng'),150,[3,3,3,3]),
35:('lens',"dict(text=(252,244,230),badge=[(255,214,90)],accent=(255,214,90))",
    "dict(hookA=(47,74,58),hookA_fg=(252,244,230),hookA_tape=(201,123,107),hookB=(201,123,107),hookB_fg=(252,244,230),hookB_hl=(47,74,58),sub=(255,214,90),sub_fg=(47,74,58),label_bg=(255,214,90),label_fg=(47,74,58),label_sh=(30,45,36),title_fg=(252,244,230),tape=[(255,214,90),(252,244,230)],out=(252,244,230),out_fg=(47,74,58),out_hl=(255,214,90),doodle=(255,214,90),dots=(252,244,230))",
    "[((201,123,107),'plain'),((47,74,58),'plain')]",('light-bulb','bookmark'),('Thương hiệu không cần to tiếng,','cần nhất quán','nhất quán'),140,[3,3]),
36:('circle',"dict(text=(79,60,53),badge=[(241,160,214),(205,253,132)],badge_fg=(79,60,53),accent=(79,60,53))",
    "dict()","[((251,248,237),'plain'),((241,160,214),'plain'),((205,253,132),'plain'),((255,253,96),'plain')]",('writing-hand','bookmark'),('Mỗi tối 15 phút,','cả năm là một kênh','15 phút'),150,[3,3,3,3]),
}
BREAK={'20 ĐIỀU KHÔNG NÊN ĐĂNG':'20 ĐIỀU\nKHÔNG NÊN ĐĂNG','NGƯỜI HƯỚNG NỘI LÀM KÊNH':'NGƯỜI HƯỚNG NỘI\nLÀM KÊNH','NGƯỜI HƯỚNG NỘI XÂY KÊNH':'NGƯỜI HƯỚNG NỘI\nXÂY KÊNH','NGƯỜI ĐI LÀM XÂY KÊNH':'NGƯỜI ĐI LÀM\nXÂY KÊNH',
       'LỘ TRÌNH FANPAGE 2027':'LỘ TRÌNH\nFANPAGE 2027','LỘ TRÌNH INSTAGRAM 2027':'LỘ TRÌNH\nINSTAGRAM 2027','LỘ TRÌNH TIKTOK 2027':'LỘ TRÌNH\nTIKTOK 2027',
       '10 cách xây thương hiệu cá nhân không ồn ào':'10 cách xây thương hiệu\ncá nhân không ồn ào'}
HERE=os.path.dirname(os.path.abspath(__file__))
for n,(st,C,TH,STY,EM,OUT,BS,PD) in T.items():
    d=glob.glob(f'{HERE}/{n}-*')[0]; md=open(d+'/noi-dung.md').read()
    big=re.search(r'Dòng lớn \(IN HOA\): (.+)',md).group(1).strip()
    acc,hl=re.search(r'Dòng nhấn \(nghiêng\): (.+?)   ← chữ được tô nổi: "(.+?)"',md).groups()
    sub=re.search(r'Dòng phụ: (.+)',md).group(1).strip()
    big=BREAK.get(big,big); acc=BREAK.get(acc,acc)
    code=f'''# Video {n} — listvid + rowstyles ('{st}'). Cấu hình ở projects/themes_dot12.py. Chạy: python3 compose.py <clip.mov | none> <ra.mp4> [preview]
import sys, os
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.abspath(os.path.join(HERE, '..', '..')))
from listvid import *
import rowstyles
MD = open(os.path.join(HERE, 'noi-dung.md'), encoding='utf-8').read()
prepare, draw_row = rowstyles.make('{st}', {C}{', wrap=True' if n == 33 else ''})
run(dict(num={n}, src=sys.argv[1], out=sys.argv[2], preview=len(sys.argv) > 3, dur={3+sum(PD)+2.5}, page_durs={PD}, rstep=0.12, rowh={(140, 160) if n == 33 else (112, 134)},
         page_low=True, hook_y=[1450, 1790, 2010], big_size={BS},
         theme={TH}, styles={STY},
         hook=({big!r}, {acc!r}, {hl!r}, {sub!r}),
         outro={OUT!r}, emojis={EM!r},
         pages=parse_pages(MD), prepare=prepare, draw_row=draw_row))
'''
    open(d+'/compose.py','w').write(code)
print('ok')
