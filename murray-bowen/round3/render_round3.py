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

# F14
f=Art('Cắt đứt cảm xúc','Hai hình thức tạo khoảng cách để quản lý căng thẳng chưa được giải quyết','Nguồn: Sharf (2012), tr. 541; Bowen Center, Emotional Cutoff.')
for x,head,body in [(90,'Xa về địa lý','Ít trở về, giảm gặp mặt'),(850,'Gần về địa lý','Vẫn gặp nhưng né chủ đề nhạy cảm')]:
    f.rect(x,178,660,205,PALE,LINE);f.text(x+330,230,head,40,BLUE,True);f.text(x+330,295,body,33)
    f.line(x+330,383,x+330,415,BLUE,3)
f.line(420,415,1180,415,BLUE,3);f.line(800,415,800,448,BLUE,3,True)
f.box(350,460,900,100,'Có thể giảm căng thẳng trước mắt',fill=GREEN,hs=39)
f.text(800,611,'Gắn bó chưa giải quyết có thể tiếp tục ảnh hưởng đến quan hệ mới.',33,NAVY)
f.rect(90,645,1420,135,WHITE,LINE)
f.text(130,685,'Ví dụ: Linh ít liên lạc – vì sao?',35,BLUE,True,'start');f.text(130,730,'Chưa biết động cơ; cần hỏi thêm về công việc, khoảng cách và an toàn.',31,NAVY,False,'start')
f.text(800,817,'Khoảng cách không tự chứng minh mức biệt hóa; tái kết nối không phải yêu cầu bắt buộc.',27,GREY)
f.save('F14-Emotional-cutoff')
# F15
f=Art('Truyền tải qua nhiều thế hệ','Hai lớp: cơ chế giả thuyết và dữ kiện trong tình huống Thảo','Nguồn: Sharf (2012), tr. 541; Bowen Center, Multigenerational Transmission Process.')
f.rect(60,155,1480,354,PALE,LINE);f.text(90,196,'A. Cơ chế theo Bowen (giả định, không gán điểm)',32,BLUE,True,'start')
# family branches with distinct levels described without scores
for x,y,w,h,label in [(585,220,430,60,'Cha mẹ – thế hệ 1'),(235,320,500,62,'Con A – biệt hóa tương đối cao hơn'),(865,320,500,62,'Con B – biệt hóa tương đối thấp hơn'),(170,427,500,57,'Nhánh A – mô thức có thể khác'),(930,427,500,57,'Nhánh B – mô thức có thể khác')]:
    f.rect(x,y,w,h,WHITE,LINE,10);f.text(x+w/2,y+39,label,26,NAVY,True)
f.path('M800 280 V300 H485 V315 M800 300 H1115 V315',BLUE,3,False,True)
f.path('M485 382 V405 H420 V422 M1115 382 V405 H1180 V422',BLUE,3,False,True)
f.rect(60,530,1480,260,WHITE,LINE);f.text(90,572,'B. Dữ kiện trong tình huống Thảo',32,BLUE,True,'start')
for x,h,b in [(85,'Bà ngoại','Góa chồng sớm'),(570,'Mẹ','Bỏ học để nuôi em'),(1055,'Thảo','Từ 12 tuổi chăm em\nvà hỗ trợ mẹ')]:
    f.rect(x,600,460,125,PALE,LINE);f.text(x+230,640,h,33,BLUE,True);f.text(x+230,683,b,29)
f.line(545,662,565,662,BLUE,3,False,True);f.line(1030,662,1050,662,BLUE,3,False,True)
f.text(800,763,'Mô thức trách nhiệm lặp lại ≠ bằng chứng mức biệt hóa giảm qua các thế hệ.',29,GREY)
f.text(800,821,'Nét đứt: liên hệ cần khảo sát, không phải quan hệ nhân quả đã được chứng minh.',27,GREY)
f.save('F15-Multigenerational-transmission')
# F16
f=Art('Vị trí anh chị em','Thứ tự sinh là điểm khởi đầu; vai trò thực tế cần được tìm hiểu','Nguồn: Sharf (2012), tr. 541–542; Bowen Center, Sibling Position; tình huống Thảo.')
f.box(555,155,490,90,'Cha mẹ',hs=39)
f.path('M800 245 V290 M300 290 H1300 M300 290 V329 M800 290 V329 M1300 290 V329',BLUE,3)
for x,h,b in [(65,'Thảo (34 tuổi)','Chị cả\nTừng chăm em, hỗ trợ mẹ'),(565,'Linh (31 tuổi)','Con giữa\nÍt liên lạc với gia đình'),(1065,'Khoa (28 tuổi)','Em út\nỞ cùng cha mẹ,\nthường được mẹ bênh vực')]:
    f.rect(x,330,470,245,PALE,LINE);f.text(x+235,382,h,39,BLUE,True);f.text(x+235,440,b,31)
f.rect(100,620,1400,165,GREEN,'#A3C7BD');f.text(140,664,'Ví dụ khác: chức năng không luôn trùng thứ tự sinh',35,TEAL,True,'start')
f.text(140,711,'Con thứ có thể đảm nhận việc chăm sóc các em khi anh/chị không thể đảm nhận.',30,NAVY,False,'start')
f.text(140,752,'Cần xem xét hoàn cảnh và trách nhiệm thực tế, không gán tính cách cố định.',29,NAVY,False,'start')
f.text(800,821,'Các thông tin trên là dữ kiện tình huống, không phải chẩn đoán tính cách.',27,GREY)
f.save('F16-Sibling-position')
# F17
f=Art('Quá trình cảm xúc xã hội','Hai cách một tổ chức có thể ứng phó với áp lực kéo dài','Nguồn: Sharf (2012), tr. 542; Bowen Center, Societal Emotional Process.')
for x,head,steps,fill,col in [(55,'Phản ứng tức thời',['Áp lực kéo dài','Giải pháp tức thời','Mất phối hợp','Thêm áp lực'],LIGHTRED,RED),(825,'Ứng xử theo nguyên tắc',['Áp lực kéo dài','Xem xét dữ kiện','Quyết định theo nguyên tắc','Đánh giá lại'],GREEN,TEAL)]:
    f.rect(x,160,720,610,WHITE,LINE);f.text(x+360,210,head,39,col,True)
    for i,t in enumerate(steps):
        y=245+i*115;f.rect(x+80,y,560,76,fill,LINE,12);f.text(x+360,y+49,t,33,NAVY,True)
        if i<3:f.line(x+360,y+76,x+360,y+110,BLUE,3,True)
    f.path(f'M{x+640} 628 H{x+680} V283 H{x+645}',BLUE,3,True)
    f.text(x+360,720,'Vòng lặp có thể làm tăng căng thẳng' if x==55 else 'Điều chỉnh dựa trên kết quả đánh giá',28,col)
f.text(800,820,'Minh họa theo Bowen; không thay thế phân tích nguồn lực, văn hóa và quyền lực.',27,GREY)
f.save('F17-Societal-emotional-process')
# F18
f=Art('Tổng hợp lý thuyết: tình huống Thảo','Dữ kiện quan sát và giả thuyết định hình trường hợp','Nguồn: Sharf (2012), tr. 539–542; Bowen Center; tình huống Thảo.')
f.rect(55,158,605,515,WHITE,LINE);f.rect(940,158,605,515,WHITE,LINE)
for x,h,body,hy in [(55,'Gia đình gốc','Cha phá sản, uống rượu\nMẹ chia sẻ căng thẳng với Thảo\nThảo chăm các em','Tam giác cha – mẹ – Thảo?\nMô thức trách nhiệm liên thế hệ?'),(940,'Gia đình hiện tại','Thảo khó để Quân làm theo cách riêng\nQuân thường nhường\nThảo quá tải, mất ngủ','Vòng kiểm soát – nhường nhịn?\nKhả năng tự chủ trước áp lực?')]:
    f.text(x+302,211,h,40,BLUE,True);f.rect(x+25,240,555,170,WHITE,LINE);f.text(x+302,281,'Dữ kiện',31,BLUE,True);f.text(x+302,325,body,28,NAVY)
    f.a.append(f'<rect x="{x+25}" y="438" width="555" height="185" rx="18" fill="{PALE}" stroke="{BLUE}" stroke-width="3" stroke-dasharray="12 8"/>');f.text(x+302,483,'Giả thuyết cần khảo sát',32,BLUE,True);f.text(x+302,533,hy,28,NAVY)
f.line(660,400,700,400,BLUE,4);f.line(900,400,940,400,BLUE,4);f.circle(800,400,100,GREEN,TEAL,4);f.text(800,388,'Thảo',46,TEAL,True);f.text(800,435,'Lo âu – tự chủ',26,NAVY)
f.rect(55,700,1490,96,SAND,LINE);f.text(800,738,'Bối cảnh và câu hỏi mở',33,BLUE,True);f.text(800,778,'Động cơ Linh ít liên hệ • Cách cha mẹ phản ứng với từng con • Nguồn hỗ trợ xã hội',28,NAVY)
f.text(800,824,'Không đủ căn cứ áp cả tám khái niệm vào một ca; không suy luận nhân quả một chiều.',26,GREY)
f.save('F18-Thao-case-integration')
with (ROOT/'figure-manifest.csv').open('w',encoding='utf-8-sig',newline='') as h:
    w=csv.writer(h);w.writerow(['figure','slide','word_page','file'])
    for p in sorted((ROOT/'tiff').glob('*.tiff')):
        n=int(p.name[1:3]);w.writerow([p.stem,n,n+2,p.name])
