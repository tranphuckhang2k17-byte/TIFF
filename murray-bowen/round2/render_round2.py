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

# F08
f=Art('Phần 2 – Tám khái niệm cốt lõi','Từ cá nhân trong quan hệ đến thế hệ và xã hội','Nguồn: Sharf (2012), tr. 539–542; Bowen Center.')
f.box(485,165,630,105,'Hệ thống cảm xúc gia đình',hs=41)
f.path('M800 270 V320 M290 320 H1310 M290 320 V355 M800 320 V355 M1310 320 V355',BLUE,3)
for x,h,lines,c in [(50,'Cá nhân trong quan hệ','10. Biệt hóa bản thân\n14. Cắt đứt cảm xúc',PALE),(560,'Hệ thống gia đình','11. Tam giác quan hệ\n12. Cảm xúc gia đình hạt nhân\n13. Phóng chiếu gia đình',GREEN),(1070,'Thế hệ và xã hội','15. Truyền tải nhiều thế hệ\n16. Vị trí anh chị em\n17. Quá trình cảm xúc xã hội',SAND)]:
    f.rect(x,355,480,310,c,LINE);f.text(x+240,413,h,34,BLUE,True);f.text(x+240,480,lines,29,NAVY,False,gap=1.55)
f.rect(110,703,1380,85,WHITE,LINE);f.text(800,755,'Cách tổ chức bài học, không phải phân loại chính thức của Bowen.',32,GREY)
f.save('F08-Part-2')
# F09
f=Art('Tám khái niệm liên kết','Tám góc nhìn vào cùng một hệ thống cảm xúc gia đình','Nguồn: Sharf (2012), tr. 539–542; Bowen Center.')
nodes=[(800,210,'Biệt hóa bản thân',PALE),(1210,300,'Tam giác quan hệ',GREEN),(1320,475,'Quá trình cảm xúc\ngia đình hạt nhân',GREEN),(1210,650,'Phóng chiếu gia đình',GREEN),(800,735,'Cắt đứt cảm xúc',PALE),(390,650,'Truyền tải qua\nnhiều thế hệ',SAND),(280,475,'Vị trí anh chị em',SAND),(390,300,'Quá trình\ncảm xúc xã hội',SAND)]
for x,y,t,c in nodes: f.line(800,475,x,y,LINE,3)
f.circle(800,475,140,WHITE,TEAL,5);f.text(800,422,'Hệ thống\ncảm xúc gia đình',32,TEAL,True);f.text(800,515,'Lo âu – tự chủ\n– gắn kết',26,GREY)
for x,y,t,c in nodes:
    f.rect(x-155,y-47,310,94,c,BLUE,14,3);f.text(x,y+(-4 if '\n' in t else 10),t,29,NAVY,True)
f.text(800,814,'Các khái niệm liên hệ với nhau, không phải tám bước tuần tự.',28,GREY)
f.save('F09-Eight-concepts')
# F10
f=Art('Biệt hóa bản thân','Cùng một áp lực, ba cách phản ứng có thể xảy ra','Nguồn: Sharf (2012), tr. 539–540; Corey (2024), tr. 506, 517.')
f.rect(120,155,1360,85,GREEN,LINE);f.text(800,208,'Tình huống: Mẹ yêu cầu hỗ trợ khi con đang quá tải',37,TEAL,True)
for x,h,b,foot,c in [(55,'Chiều theo','Nhận lời dù quá tải\nvì sợ mẹ thất vọng.','Phản ứng lệ thuộc',LIGHTRED),(555,'Chống đối phản ứng','Từ chối ngay để thoát\náp lực, không cân nhắc.','Phản ứng lệ thuộc',LIGHTRED),(1055,'Biệt hóa tốt hơn','Cân nhắc khả năng,\nbày tỏ giới hạn và\ngiữ kết nối với mẹ.','Tự chủ trong kết nối',GREEN)]:
    f.rect(x,290,490,420,c,LINE);f.text(x+245,350,h,39,BLUE,True);f.text(x+245,430,b,33,NAVY,False,gap=1.4);f.rect(x+25,600,440,75,WHITE,LINE,12);f.text(x+245,648,foot,31,NAVY,True)
f.text(800,784,'Ví dụ về cách phản ứng, không phải đánh giá mức biệt hóa cố định của một cá nhân.',29,GREY)
f.save('F10-Differentiation')
# F11
f=Art('Tam giác quan hệ','Căng thẳng và vị trí gần gũi có thể dịch chuyển giữa ba người','Nguồn: Sharf (2012), tr. 540; Bowen Center, Triangles.')
for off,title in [(0,'A – B căng thẳng; C đứng ngoài'),(800,'A gần C hơn; B đứng ngoài')]:
    f.text(off+400,188,title,35,BLUE,True)
    coords=[(off+190,330),(off+610,330),(off+400,625)]
    a,b,c=coords
    f.line(*a,*b,RED if off==0 else LINE,5,dash=off==0)
    f.line(*a,*c,LINE if off==0 else BLUE,4 if off==0 else 8)
    f.line(*b,*c,LINE if off==0 else RED,4 if off==0 else 5,dash=off!=0)
    for (x,y),n in zip(coords,'ABC'):f.circle(x,y,62,PALE,BLUE,3);f.text(x,y+13,n,42,NAVY,True)
f.line(100,725,180,725,RED,5,dash=True);f.text(200,735,'Căng thẳng',30,RED,False,'start');f.line(540,725,620,725,BLUE,8);f.text(640,735,'Gần gũi',30,BLUE,False,'start');f.line(940,725,1020,725,LINE,4);f.text(1040,735,'Quan hệ khác',30,GREY,False,'start')
f.text(800,804,'Có thể giảm căng thẳng tạm thời; không đồng nghĩa mâu thuẫn được giải quyết.',29,GREY)
f.save('F11-Triangles')
# F12
f=Art('Quá trình cảm xúc gia đình hạt nhân','Bốn mô thức có thể xuất hiện đồng thời, không phải bốn giai đoạn','Nguồn: Sharf (2012), tr. 540–541; Bowen Center. Ví dụ Thảo–Quân là giả thuyết.')
for x,y,h,b in [(55,172,'Xung đột hôn nhân','Hai người tập trung vào lỗi của nhau.'),(815,172,'Suy giảm chức năng ở người phối ngẫu','Một người thích nghi quá mức.'),(55,340,'Khó khăn ở một hoặc nhiều người con','Lo âu của cha mẹ tập trung vào con.'),(815,340,'Xa cách cảm xúc','Giảm gần gũi để hạn chế căng thẳng.')]:
    f.rect(x,y,730,143,PALE,LINE);f.text(x+365,y+52,h,32,BLUE,True);f.text(x+365,y+103,b,29)
f.text(800,542,'Ví dụ giả thuyết: vòng tương tác Thảo – Quân',34,BLUE,True)
for i,t in enumerate(['Thảo kiểm soát','Quân nhường','Thảo thất vọng','Tăng kiểm soát']):
    x=65+i*385; f.rect(x,585,315,100,GREEN,LINE,12);f.text(x+157,645,t,31,NAVY,True)
    if i<3:f.line(x+315,635,x+380,635,BLUE,3,True)
f.path('M1377 685 V738 H222 V690',BLUE,3,True,dash=True);f.text(800,787,'Ví dụ minh họa quá trình duy trì căng thẳng, không phải kết luận về ca.',28,GREY)
f.save('F12-Nuclear-family-process')
# F13
f=Art('Phóng chiếu gia đình','Ba bước có thể tạo thành vòng lặp tự xác nhận','Nguồn: Sharf (2012), tr. 541; Bowen Center, Family Projection Process.')
for x,y,h,b,c in [(65,190,'1. Lo lắng','Lo con không tự làm được',PALE),(565,190,'2. Diễn giải','Xem khó khăn là bằng chứng\ncon không tự làm được',PALE),(1065,190,'3. Phản ứng','Làm thay cho con',PALE),(565,530,'Hệ quả có thể xảy ra','Con ít cơ hội tự làm',SAND)]:
    f.rect(x,y,470,220,c,LINE);f.text(x+235,y+62,h,38,BLUE,True);f.text(x+235,y+132,b,31)
f.line(535,300,560,300,BLUE,3,True);f.line(1035,300,1060,300,BLUE,3,True);f.path('M1300 410 V640 H1040',BLUE,3,True);f.path('M565 640 H300 V415',BLUE,3,True);f.text(800,800,'Có thể củng cố nỗi lo ban đầu; không phải kết quả chắc chắn.',29,GREY)
f.save('F13-Family-projection')
with (ROOT/'figure-manifest.csv').open('w',encoding='utf-8-sig',newline='') as h:
    w=csv.writer(h);w.writerow(['figure','slide','word_page','file'])
    for p in sorted((ROOT/'tiff').glob('*.tiff')):
        n=int(p.name[1:3]);w.writerow([p.stem,n,n+2,p.name])
