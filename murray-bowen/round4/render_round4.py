from pathlib import Path
from xml.sax.saxutils import escape
from PIL import Image
import cairosvg, io, csv

ROOT=Path(__file__).resolve().parent
for f in ('svg','preview','tiff'): (ROOT/f).mkdir(exist_ok=True)
W,H=1600,900
NAVY='#243B53'; BLUE='#426D9F'; PALE='#EAF0F6'; TEAL='#397D70'; RED='#B14E52'; GREY='#526579'; LINE='#9AAEC2'; WHITE='#FFFFFF'; GREEN='#DCECE8'; SAND='#F3E8D5'; LIGHTRED='#F6E0E1'; LAV='#ECE6F7'

class Art:
    def __init__(self,title,subtitle='',source=''):
        self.a=[]
        self.rect(0,0,W,H,WHITE,WHITE,0,0)
        self.rect(0,0,W,12,BLUE,BLUE,0,0)
        if title: self.text(60,72,title,52,NAVY,True,'start')
        if subtitle: self.text(60,119,subtitle,30,GREY,False,'start')
        if source:
            self.line(60,842,1540,842,LINE,2)
            self.text(60,875,source,24,GREY,False,'start')
    def rect(self,x,y,w,h,fill=PALE,stroke=LINE,r=18,sw=2):
        self.a.append(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{r}" fill="{fill}" stroke="{stroke}" stroke-width="{sw}"/>')
    def text(self,x,y,s,size=38,col=NAVY,b=False,anchor='middle',gap=1.2):
        parts=''.join(f'<tspan x="{x}" dy="{0 if i==0 else size*gap}">{escape(q)}</tspan>' for i,q in enumerate(str(s).split('\n')))
        self.a.append(f'<text x="{x}" y="{y}" font-family="Times New Roman,Tinos,Liberation Serif,serif" font-size="{size}" font-weight="{"bold" if b else "normal"}" text-anchor="{anchor}" fill="{col}">{parts}</text>')
    def line(self,x,y,x2,y2,col=LINE,sw=4,arrow=False,dash=False):
        extra=''
        if dash: extra += ' stroke-dasharray="12 9"'
        if arrow: extra += ' marker-end="url(#arrow)"'
        self.a.append(f'<line x1="{x}" y1="{y}" x2="{x2}" y2="{y2}" stroke="{col}" stroke-width="{sw}"{extra}/>')
    def path(self,d,col=LINE,sw=4,arrow=False,dash=False):
        extra=''
        if dash: extra += ' stroke-dasharray="12 9"'
        if arrow: extra += ' marker-end="url(#arrow)"'
        self.a.append(f'<path d="{d}" fill="none" stroke="{col}" stroke-width="{sw}"{extra}/>' )
    def circle(self,x,y,r,fill=PALE,stroke=BLUE,sw=3):
        self.a.append(f'<circle cx="{x}" cy="{y}" r="{r}" fill="{fill}" stroke="{stroke}" stroke-width="{sw}"/>')
    def box(self,x,y,w,h,head,body='',fill=PALE,headcol=NAVY,hs=39,bs=31):
        self.rect(x,y,w,h,fill,LINE)
        self.text(x+w/2,y+52,head,hs,headcol,True)
        if body: self.text(x+w/2,y+102,body,bs,NAVY)
    def save(self,name):
        s='<svg xmlns="http://www.w3.org/2000/svg" width="1600" height="900" viewBox="0 0 1600 900"><defs><marker id="arrow" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="8" markerHeight="8" orient="auto-start-reverse"><path d="M0 0L10 5L0 10Z" fill="#426D9F"/></marker></defs>'+''.join(self.a)+'</svg>'
        (ROOT/'svg'/f'{name}.svg').write_text(s,encoding='utf8')
        png=cairosvg.svg2png(bytestring=s.encode(),output_width=4800,output_height=2700)
        im=Image.open(io.BytesIO(png)).convert('RGB')
        im.save(ROOT/'tiff'/f'{name}.tiff',compression='tiff_lzw',dpi=(600,600))
        im.resize((1600,900),Image.Resampling.LANCZOS).save(ROOT/'preview'/f'{name}.png')

# F19 — evidence types, not sequential stages
f=Art('Phần 3 – Minh chứng tiêu biểu','Ba cách xem xét lý thuyết Bowen','Nguồn: Sharf (2012), tr. 544–545, 569–570; Murdock & Gore (2004); Miller (2004); Calatrava và cs. (2022).')
f.box(420,163,760,103,'Minh chứng về lý thuyết Bowen',hs=40)
f.path('M800 266 V315 M300 315 H1300 M300 315 V359 M800 315 V359 M1300 315 V359',BLUE,4)
for x,title,author,question,fill in [(65,'Quan sát lâm sàng','Gia đình Ann','Nhà trị liệu vận dụng\nlý thuyết như thế nào?',PALE),(565,'Kiểm định giả thuyết','Murdock & Gore (2004)','Biệt hóa điều tiết\nmối liên hệ nào?',GREEN),(1065,'Tổng hợp bằng chứng','Miller; Calatrava và cs.','Bằng chứng hỗ trợ\nvà giới hạn ở đâu?',SAND)]:
 f.rect(x,360,470,340,fill,LINE); f.text(x+235,425,title,39,BLUE,True); f.text(x+235,488,author,33,NAVY,True); f.line(x+50,520,x+420,520,LINE,2); f.text(x+235,575,question,33)
f.text(800,774,'Ba loại bằng chứng khác nhau, không phải ba bước chứng minh hiệu quả điều trị.',30,GREY)
f.save('F19-Part-3')
# F20 — three generations, adopted children, relationship overlay
f=Art('Gia đình Ann – Minh họa lâm sàng','Mô thức ưu ái và tam giác Bà ngoại – Ann – Richie','Nguồn: Sharf (2012), tr. 544–545, dẫn Guerin & Guerin (1976), tr. 105–106.')
ORANGE='#B77A35'
# kinship and marriage lines first; descent from grandmother with unspecified other parent
f.path('M540 220 V275 H960 M540 275 V325 M960 275 V325',GREY,3)
f.line(584,370,786,370,GREY,3)
f.path('M685 370 V465 H1120 M330 465 H685',GREY,3)
for x in (330,725,1120): f.line(x,465,x,545,GREY,3,False,True)
# reported favouritism (separate from descent and adoption)
f.path('M509 197 C220 250 260 340 495 367',ORANGE,5,False,True)
f.path('M501 183 C135 203 140 540 285 588',ORANGE,5,False,True)
f.text(180,320,'Ưu ái',27,ORANGE,True)
f.text(172,352,'được kể lại',25,ORANGE)
# symbols and labels
f.circle(540,179,40,SAND,ORANGE); f.text(610,188,'Bà ngoại',33,NAVY,True,'start')
f.circle(540,370,44,SAND,ORANGE); f.text(540,433,'Ann',31,NAVY,True)
f.rect(786,326,88,88,PALE,BLUE,0,3); f.text(830,433,'Chồng',30)
f.circle(960,370,44,PALE,BLUE); f.text(1009,380,'Chị/em gái của Ann',29,NAVY,False,'start')
for x,name,kind in [(330,'Richie','m'),(725,'Eddie','m'),(1120,'Susan','f')]:
 if kind=='m': f.rect(x-44,545,88,88,SAND if name=='Richie' else PALE,ORANGE if name=='Richie' else BLUE,0,3)
 else: f.circle(x,589,44,PALE,BLUE)
 f.text(x,676,name,32,NAVY,True)
f.text(725,715,'Ba người con nuôi của Ann và chồng',29,GREY)
f.rect(60,735,1480,88,WHITE,LINE,10);f.line(90,767,160,767,GREY,3,False,True);f.text(176,777,'Quan hệ nuôi con',26,NAVY,False,'start');f.line(500,767,570,767,ORANGE,4,False,True);f.text(588,777,'Ưu ái được kể lại',26,NAVY,False,'start');f.text(1470,778,'Ba nút viền cam: tam giác minh họa',26,ORANGE,True,'end')
f.text(150,705,'□ Nam   ○ Nữ',25,GREY,False,'start')
f.save('F20-Ann-genogram')
# F21 — moderation, no coefficients
f=Art('Kiểm định giả thuyết điều tiết','Murdock & Gore (2004) • nghiên cứu quan sát trên 119 sinh viên','Nguồn: Murdock & Gore (2004), DOI: 10.1023/B:COFT.0000037918.53929.18; Sharf (2012), tr. 569.')
f.box(515,175,570,140,'Biệt hóa bản thân','Biến điều tiết',fill=GREEN,hs=42,bs=30)
f.box(80,450,490,170,'Căng thẳng cảm nhận','Biến được khảo sát',hs=39,bs=30)
f.box(1030,450,490,170,'Khó khăn tâm lý','Kết quả được khảo sát',hs=39,bs=30)
f.line(570,535,1030,535,BLUE,4);f.text(800,580,'Mối liên hệ',30,BLUE,True);f.line(800,315,800,532,TEAL,4,True);f.text(824,407,'Điều tiết',31,TEAL,True,'start')
f.rect(540,655,520,81,PALE,LINE);f.text(800,705,'Ứng phó: đã xét trong phân tích',32,NAVY,True)
f.text(800,795,'Sơ đồ giả thuyết được kiểm định; không biểu diễn hệ số hay quan hệ nhân quả.',29,GREY)
f.save('F21-Moderation-model')
# F22 — same data in individual panels and combined version
A=[('Cắt ngang',250),('Nghiên cứu dọc',33),('Một nhóm đo lặp',7),('Bán thực nghiệm',4),('Ngẫu nhiên có đối chứng',1)]
B=[('Ủng hộ',67),('Kết quả hỗn hợp',29),('Không ủng hộ',5)]
source='Nguồn: Calatrava và cs. (2022), mục 3.3–3.4, Bảng 3; DOI: 10.1016/j.cpr.2021.102101.'
def bars(f,rows,total,x,y,width,step,labelw,fontsize=32,colors=None):
 for i,(label,n) in enumerate(rows):
  yy=y+i*step; col=colors[i] if colors else BLUE
  f.text(x,yy+24,label,fontsize,NAVY,False,'start'); bx=x+labelw; bw=width-labelw-155
  f.rect(bx,yy,bw,30,'#E9EFF5','#E9EFF5',4,0);f.rect(bx,yy,bw*n/total,30,col,col,3,0)
  f.text(x+width,yy+24,f'{n} ({n/total*100:.1f}%)'.replace('.',','),fontsize-2,NAVY,True,'end')
f=Art('A. Thiết kế nghiên cứu','295 nghiên cứu gốc trong tổng quan phạm vi',source)
bars(f,A,295,90,215,1420,99,480,36)
f.text(800,785,'250/295 nghiên cứu cắt ngang; chỉ 1 nghiên cứu ngẫu nhiên có đối chứng.',32,BLUE,True)
f.text(800,821,'Đây là phân bố thiết kế, không phải tỷ lệ thành công của trị liệu.',26,GREY)
f.save('F22A-Research-designs')
f=Art('B. Giả thuyết về sức khỏe tâm lý','101 nghiên cứu kiểm định mối liên hệ với biệt hóa bản thân',source)
bars(f,B,101,90,248,1420,140,405,38,[TEAL,'#BD9550',RED])
f.text(800,735,'67/101 nghiên cứu ủng hộ giả thuyết; 29 cho kết quả hỗn hợp.',32,BLUE,True)
f.text(800,795,'Số nghiên cứu ủng hộ giả thuyết ≠ tỷ lệ thân chủ trị liệu thành công.',29,GREY)
f.save('F22B-Psychological-health')
f=Art('Bằng chứng tích lũy và giới hạn','Hai mẫu số khác nhau – hai câu hỏi nghiên cứu khác nhau',source)
f.rect(45,165,745,573,WHITE,LINE);f.rect(810,165,745,573,WHITE,LINE)
f.text(70,218,'A. Thiết kế nghiên cứu',38,BLUE,True,'start');f.text(70,258,'n = 295 nghiên cứu',30,GREY,False,'start')
f.text(835,218,'B. Giả thuyết sức khỏe tâm lý',35,BLUE,True,'start');f.text(835,258,'n = 101 nghiên cứu',30,GREY,False,'start')
bars(f,A,295,70,303,690,76,300,26)
bars(f,B,101,835,303,690,108,265,29,[TEAL,'#BD9550',RED])
f.text(417,706,'Chủ yếu là thiết kế cắt ngang.',29,BLUE,True)
f.text(1182,675,'Có bằng chứng về mối liên hệ,',29,TEAL,True);f.text(1182,710,'chưa xác lập hiệu quả can thiệp.',29,TEAL,True)
f.text(800,792,'Tỷ lệ được tính trên số nghiên cứu, không phải số thân chủ hoặc tỷ lệ trị liệu thành công.',29,GREY)
f.save('F22-Evidence-summary')
with (ROOT/'figure-manifest.csv').open('w',encoding='utf-8-sig',newline='') as h:
 w=csv.writer(h);w.writerow(['figure','slide','word_page','file']);
 for p in sorted((ROOT/'tiff').glob('*.tiff')):
  n=int(p.name[1:3]);w.writerow([p.stem,n,n+2,p.name])
