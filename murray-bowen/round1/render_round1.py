from pathlib import Path
from xml.sax.saxutils import escape
from PIL import Image
import cairosvg, io, csv
ROOT=Path(__file__).resolve().parent
for f in ('svg','preview','tiff'): (ROOT/f).mkdir(exist_ok=True)
W,H=1600,900
NAVY='#243B53'; BLUE='#426D9F'; PALE='#EAF0F6'; TEAL='#397D70'; RED='#A85250'; GREY='#526579'; LINE='#9AAEC2'; WHITE='#FFFFFF'; GOLD='#B58849'
class Art:
 def __init__(self,title,subtitle='',source=''):
  self.a=[]; self.rect(0,0,W,H,WHITE,WHITE,0,0); self.rect(0,0,W,12,BLUE,BLUE,0,0)
  if title:self.text(60,72,title,52,NAVY,True,'start')
  if subtitle:self.text(60,119,subtitle,30,GREY,False,'start')
  if source:self.line(60,842,1540,842,LINE,2); self.text(60,875,source,24,GREY,False,'start')
 def rect(self,x,y,w,h,fill=PALE,stroke=LINE,r=18,sw=2):self.a.append(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{r}" fill="{fill}" stroke="{stroke}" stroke-width="{sw}"/>')
 def text(self,x,y,s,size=38,col=NAVY,b=False,anchor='middle',gap=1.20):
  self.a.append(f'<text x="{x}" y="{y}" font-family="Times New Roman,Tinos,Liberation Serif,serif" font-size="{size}" font-weight="{"bold" if b else "normal"}" text-anchor="{anchor}" fill="{col}">'+''.join(f'<tspan x="{x}" dy="{0 if i==0 else size*gap}">{escape(q)}</tspan>' for i,q in enumerate(s.split('\n')) )+'</text>')
 def line(self,x,y,x2,y2,col=LINE,sw=4,arrow=False,dash=False):self.a.append(f'<line x1="{x}" y1="{y}" x2="{x2}" y2="{y2}" stroke="{col}" stroke-width="{sw}" {('stroke-dasharray='+chr(34)+'12 9'+chr(34)) if dash else ''} {('marker-end='+chr(34)+'url(#arrow)'+chr(34)) if arrow else ''}/>')
 def path(self,d,col=LINE,sw=4,arrow=False,dash=False):self.a.append(f'<path d="{d}" fill="none" stroke="{col}" stroke-width="{sw}" {('stroke-dasharray='+chr(34)+'12 9'+chr(34)) if dash else ''} {('marker-end='+chr(34)+'url(#arrow)'+chr(34)) if arrow else ''}/>')
 def circle(self,x,y,r,fill=PALE,stroke=BLUE,sw=3):self.a.append(f'<circle cx="{x}" cy="{y}" r="{r}" fill="{fill}" stroke="{stroke}" stroke-width="{sw}"/>')
 def box(self,x,y,w,h,head,body='',fill=PALE,headcol=NAVY,hs=39,bs=31):
  self.rect(x,y,w,h,fill,LINE); self.text(x+w/2,y+54,head,hs,headcol,True)
  if body:self.text(x+w/2,y+106,body,bs,NAVY)
 def save(self,name):
  s='<svg xmlns="http://www.w3.org/2000/svg" width="1600" height="900" viewBox="0 0 1600 900"><defs><marker id="arrow" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="8" markerHeight="8" orient="auto-start-reverse"><path d="M0 0L10 5L0 10Z" fill="#426D9F"/></marker></defs>'+''.join(self.a)+'</svg>'
  (ROOT/'svg'/f'{name}.svg').write_text(s,encoding='utf8')
  png=cairosvg.svg2png(bytestring=s.encode(),output_width=4800,output_height=2700)
  im=Image.open(io.BytesIO(png)).convert('RGB'); im.save(ROOT/'tiff'/f'{name}.tiff',compression='tiff_lzw',dpi=(600,600)); im.resize((1600,900),Image.Resampling.LANCZOS).save(ROOT/'preview'/f'{name}.png')
# F01: complete cover, no borrowed image
f=Art('',source=''); f.rect(0,12,1600,888,'#F7FAFC','#F7FAFC',0,0)
for x,y in [(130,190),(125,690),(350,785),(1440,160),(1490,700),(1240,785)]:
 f.line(x,y,800,450,'#D9E5EF',3);f.circle(x,y,26,'#D6E4F0','#D6E4F0',1)
f.rect(160,155,1280,580,WHITE,LINE,28,2); f.text(800,245,'CÁC TIẾP CẬN THAM VẤN TÂM LÝ',34,BLUE,True); f.text(800,365,'LÝ THUYẾT HỆ THỐNG\nGIA ĐÌNH BOWEN',70,NAVY,True); f.text(800,555,'Bowen Family Systems Theory',42,GREY); f.line(570,604,1030,604,LINE,3); f.text(800,666,'Nhóm 6 – Murray Bowen',36,BLUE,True);f.save('F01-Cover')
# F02: 5 cards with all slide ranges
f=Art('Cấu trúc toàn bài','Năm phần theo yêu cầu của thầy')
f.box(480,165,640,115,'Lý thuyết hệ thống gia đình Bowen',hs=39)
f.line(800,280,800,330);f.line(174,330,1426,330)
for i,(head,body) in enumerate([('Tác giả','và bối cảnh\nSlide 3–7'),('Nội dung','cốt lõi\nSlide 8–18'),('Minh chứng','tiêu biểu\nSlide 19–22'),('Ứng dụng','và đánh giá\nSlide 23–26'),('Kỹ thuật','và ví dụ\nSlide 27–30')]):
 x=40+i*313;f.line(x+134,330,x+134,386); f.rect(x,386,268,330,PALE,LINE,18);f.circle(x+134,438,28,BLUE,BLUE);f.text(x+134,450,str(i+1),32,WHITE,True);f.text(x+134,520,head,37,NAVY,True);f.text(x+134,568,body,32,GREY)
f.text(800,804,'Từ nền tảng lý thuyết đến ứng dụng trong tham vấn',33,BLUE,True);f.save('F02-Outline')
# F03
f=Art('Phần 1 – Tác giả và bối cảnh','Bốn nội dung dẫn nhập', 'Nguồn: Sharf (2012), tr. 534–539; Bowen Center.')
f.box(480,157,640,108,'Tác giả và bối cảnh',hs=42);f.path('M800 265 V670 H775');f.path('M800 670 H825');f.path('M800 437 H775');f.path('M800 437 H825')
for x,y,h,b in [(75,342,'01  Tác giả','Bowen và hành trình nghiên cứu'),(825,342,'02  Bối cảnh','Từ tâm thần học cá nhân\nđến gia đình'),(75,575,'03  Tư duy hệ thống','Nhân quả tuyến tính và vòng tròn'),(825,575,'04  Nền tảng lý thuyết','Hệ thống cảm xúc và liên thế hệ')]:f.box(x,y,700,190,h,b,hs=40,bs=34)
f.save('F03-Part-1')
# F04
f=Art('Hành trình nghiên cứu của Bowen','1913–1990 • Bác sĩ tâm thần Hoa Kỳ', 'Nguồn: Sharf (2012), tr. 539; Corey (2024), tr. 506; Bowen Center.')
f.line(200,302,1400,302,BLUE,5)
for i,(year,title,body) in enumerate([('1937–1946','Y khoa – quân đội','Tốt nghiệp bác sĩ;\nchuyển sang tâm thần học'),('1946–1954','Menninger Clinic','Nghiên cứu quan hệ\nbệnh nhân – gia đình'),('1954–1959','NIMH','Quan sát tương tác\ncủa gia đình nội trú'),('1959–1990','Georgetown','Family Center (1975);\nsách quan trọng (1978)')]):
 x=50+i*385;cx=x+172;f.circle(cx,302,14,BLUE if i==2 else WHITE,BLUE,4);f.text(cx,260,year,40,BLUE,True);f.box(x,351,345,245,title,body,fill='#DCECE8' if i==2 else PALE,hs=33,bs=31)
f.rect(180,661,1240,119,'#E9F3F0','#A3C7BD');f.text(800,709,'Bước chuyển: quan sát cả hệ thống gia đình',39,TEAL,True);f.text(800,753,'Không phải bằng chứng gia đình gây tâm thần phân liệt.',31,GREY);f.save('F04-Bowen-timeline')
# F05
f=Art('Bối cảnh hình thành trị liệu gia đình','Hoa Kỳ • giữa thế kỷ XX','Nguồn: Sharf (2012), tr. 534–537, 539.')
for i,(head,body,sub) in enumerate([('1930–1940','Đánh giá cá nhân\nvà hỗ trợ hôn nhân,\ntrẻ em','Trọng tâm: cá nhân'),('Giữa thập niên 1940','Nathan Ackerman\nlàm việc với\ncả gia đình','Mở rộng thực hành'),('Thập niên 1950','Nghiên cứu tương tác\nBateson, Lidz, Wynne\nvà Bowen','Quan hệ trở thành\nđối tượng khảo sát')]):
 x=55+i*500;f.rect(x,193,490,465,PALE,LINE);f.text(x+245,254,head,41,BLUE,True);f.line(x+38,280,x+452,280,LINE,2);f.text(x+245,344,body,38,NAVY);f.text(x+245,554,sub,35,TEAL,True)
f.rect(145,699,1310,98,'#E9F3F0','#A3C7BD');f.text(800,740,'Từ triệu chứng cá nhân đến quá trình quan hệ',42,TEAL,True);f.text(800,778,'Dòng thời gian chuyên môn, không phải chuỗi nguyên nhân lịch sử duy nhất.',27,GREY);f.save('F05-Historical-context')
# F06
f=Art('Nhân quả vòng tròn: ví dụ mẹ – con','Mỗi phản ứng có thể trở thành tác động tiếp theo.','Nguồn: Sharf (2012), tr. 537–539; Corey (2024), tr. 505. Ví dụ minh họa.')
for x,y,h,b in [(560,180,'Mẹ lo lắng','Muốn con an toàn'),(1110,383,'Tăng kiểm soát','Theo dõi nhiều hơn'),(560,604,'Con phản kháng','Chống lại kiểm soát'),(10,383,'Mẹ lo hơn','Cảm nhận thêm bất an')]:f.box(x,y,480,140,h,b,hs=37,bs=30)
f.path('M1040 250 H1350 V378',BLUE,5,True);f.path('M1350 523 V674 H1045',BLUE,5,True);f.path('M560 674 H250 V528',BLUE,5,True);f.path('M490 453 H515 V550 H1085 V453 H1105',BLUE,5,True)
f.circle(800,430,104,WHITE,LINE,3);f.text(800,420,'Vòng lặp\ntương tác',35,BLUE,True)
f.text(800,805,'Thay đổi một phản ứng có thể làm thay đổi vòng lặp.',33,TEAL,True);f.save('F06-Circularity')
# F07
f=Art('Gia đình như một hệ thống cảm xúc','Tương tác hiện tại và ảnh hưởng qua các thế hệ','Nguồn: Sharf (2012), tr. 537–540; Corey (2024), tr. 506; Bowen Center.')
f.rect(55,170,735,625,WHITE,LINE);f.rect(810,170,735,625,WHITE,LINE)
f.text(422,230,'Tương tác và phản hồi',39,BLUE,True);f.text(1177,230,'Góc nhìn liên thế hệ',39,BLUE,True)
for x,y in [(422,320),(235,490),(610,490)]:f.circle(x,y,55,PALE,BLUE);f.text(x,y+11,'TV',32,NAVY,True)
f.path('M381 360 L279 445',BLUE,4,True);f.path('M279 435 L381 345',BLUE,4,True);f.path('M466 360 L567 444',BLUE,4,True);f.path('M555 439 L468 345',BLUE,4,True);f.path('M291 478 H552',BLUE,4,True);f.path('M552 504 H291',BLUE,4,True)
f.text(422,590,'TV = Thành viên gia đình',29,GREY);f.text(422,645,'Phản hồi âm: duy trì ổn định',32,NAVY,True);f.text(422,694,'Phản hồi dương: khuếch đại thay đổi',31,NAVY,True);f.text(422,751,'Ổn định không đồng nghĩa lành mạnh.',28,GREY)
for y,h in [(278,'Ông bà'),(435,'Cha mẹ'),(592,'Con cái')]:f.box(945,y,465,112,h,hs=40)
f.path('M1177 390 V435',LINE,4,False,True);f.path('M1177 547 V592',LINE,4,False,True);f.text(1177,755,'Mô thức cảm xúc và quan hệ có thể tiếp diễn.',29,GREY);f.save('F07-Emotional-system')
with (ROOT/'figure-manifest.csv').open('w',encoding='utf-8-sig',newline='') as h:
 w=csv.writer(h);w.writerow(['figure','slide','word_page','file']);
 for p in sorted((ROOT/'tiff').glob('*.tiff')):
  n=int(p.name[1:3]);w.writerow([p.stem,n,n+2,p.name])
