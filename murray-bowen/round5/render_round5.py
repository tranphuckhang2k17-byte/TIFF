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

# F23
f=Art('Phần 4 – Ứng dụng và đánh giá','Từ phạm vi vận dụng đến giới hạn của lý thuyết','Nguồn: Sharf (2012), tr. 542, 569–576.')
f.box(435,165,730,104,'Ứng dụng và đánh giá',hs=44)
f.path('M800 269 V320 M300 320 H1300 M300 320 V365 M800 320 V365 M1300 320 V365',BLUE,4)
for x,head,body,fill in [(65,'Phạm vi vận dụng','Làm việc với ai?\nHướng đến thay đổi gì?',PALE),(565,'Giá trị lý thuyết','Góc nhìn hệ thống\nbổ sung điều gì?',GREEN),(1065,'Giới hạn và lưu ý','Bằng chứng, văn hóa,\ngiới và an toàn',SAND)]:
 f.rect(x,365,470,300,fill,LINE);f.text(x+235,431,head,40,BLUE,True);f.line(x+45,465,x+425,465,LINE,2);f.text(x+235,525,body,35)
f.text(800,773,'Đánh giá giá trị vận dụng không đồng nghĩa khẳng định hiệu quả cho mọi rối loạn.',29,GREY)
f.save('F23-Part-4')
# F24
f=Art('Ứng dụng trong tham vấn','Ba phạm vi, cùng mục tiêu tự chủ trong kết nối','Nguồn: Sharf (2012), tr. 542–543, 575–576; Corey (2024), tr. 505–506, 517.')
for x,head,obs,goal,fill in [(55,'Cá nhân','Mô thức gia đình gốc;\náp lực kỳ vọng hiện tại','Giữ lập trường;\nlựa chọn có chủ đích',PALE),(555,'Cặp đôi','Vòng lặp kiểm soát –\nnhường nhịn; gia đình hai bên','Thay đổi phần phản ứng\ncủa chính mình',GREEN),(1055,'Gia đình','Tam giác; lo âu\ntập trung vào con','Giảm kéo con vào xung đột;\ntạo cơ hội tự chủ',SAND)]:
 f.rect(x,180,490,500,fill,LINE);f.text(x+245,243,head,46,BLUE,True);f.line(x+40,272,x+450,272,LINE,2);f.text(x+245,322,'Mô thức cần khảo sát',32,NAVY,True);f.text(x+245,370,obs,31);f.line(x+40,455,x+450,455,LINE,2);f.text(x+245,506,'Đích thay đổi',32,TEAL,True);f.text(x+245,553,goal,31)
f.rect(135,713,1330,93,GREEN,'#A3C7BD');f.text(800,751,'Tự chủ trong kết nối • Giảm phản ứng theo lo âu',37,TEAL,True);f.text(800,787,'Có thể bắt đầu với một thành viên sẵn sàng thay đổi.',27,GREY)
f.save('F24-Applications')
# F25
f=Art('Bốn đóng góp của lý thuyết Bowen','Giá trị đối với định hình trường hợp và lựa chọn điểm can thiệp','Nguồn: Sharf (2012), tr. 539–545, 575–576.')
for x,y,n,head,body,fill in [(60,175,'01','Mô thức hiện tại','Mở rộng đánh giá từ triệu chứng\nsang vòng lặp tương tác.',PALE),(820,175,'02','Lịch sử liên thế hệ','So sánh cách các thế hệ ứng phó;\nsự lặp lại gợi ý câu hỏi.',SAND),(60,488,'03','Điểm can thiệp cá nhân','Một thành viên có thể thử\nthay đổi phần phản ứng của mình.',GREEN),(820,488,'04','Tự chủ trong kết nối','Giữ lập trường đã cân nhắc\nđồng thời duy trì gắn kết.',PALE)]:
 f.rect(x,y,720,265,fill,LINE);f.circle(x+61,y+61,34,BLUE,BLUE);f.text(x+61,y+73,n,31,WHITE,True);f.text(x+117,y+72,head,39,NAVY,True,'start');f.text(x+360,y+151,body,35)
f.text(800,801,'Các đóng góp về cách hiểu và thực hành, không phải bốn kết quả trị liệu đã được chứng minh.',27,GREY)
f.save('F25-Contributions')
# F26
f=Art('Hạn chế và lưu ý khi vận dụng','Bốn điểm kiểm tra trước khi đưa ra nhận định hoặc can thiệp','Nguồn: Sharf (2012), tr. 569–570, 572–575; Calatrava và cs. (2022). Liên hệ Việt Nam: nhóm.')
for x,y,head,risk,rule,fill in [(60,165,'Bằng chứng','Tương quan ≠ nhân quả','Không suy rộng sang hiệu quả trị liệu.',PALE),(820,165,'Định hình ca','Thiếu dữ kiện gia đình gốc','Đánh giá thêm sức khỏe và bối cảnh.',PALE),(60,440,'Văn hóa và giới','Hiếu thảo ≠ thiếu biệt hóa','Xem xét tự nguyện, quyền và nguồn lực.',SAND),(820,440,'An toàn và trách nhiệm','Tương tác ≠ trách nhiệm ngang nhau','Không ép tiếp xúc khi có nguy cơ bạo lực.',LIGHTRED)]:
 f.rect(x,y,720,245,fill,LINE);f.text(x+360,y+55,head,42,BLUE,True);f.text(x+360,y+111,risk,34,NAVY,True);f.line(x+45,y+142,x+675,y+142,LINE,2);f.text(x+360,y+190,rule,29)
f.rect(220,727,1160,77,GREEN,'#A3C7BD');f.text(800,777,'Gắn kết tự nguyện ≠ phụ thuộc cảm xúc',40,TEAL,True)
f.save('F26-Limitations')
# F27
f=Art('Phần 5 – Kỹ thuật và ví dụ','Nhận diện mô thức, chuẩn bị thay đổi và vận dụng vào ca','Nguồn: Sharf (2012), tr. 542–545; tình huống Thảo.')
for x,head,body,fill in [(60,'Nhận diện mô thức','Phỏng vấn đánh giá\nGenogram\nDiễn giải',PALE),(565,'Chuẩn bị thay đổi','Coaching\nI-position\nTháo gỡ tam giác',GREEN),(1070,'Vận dụng vào ca','Định hình trường hợp\nCan thiệp minh họa\nTheo dõi thay đổi',SAND)]:
 f.rect(x,245,470,340,fill,LINE);f.text(x+235,308,head,39,BLUE,True);f.line(x+45,337,x+425,337,LINE,2);f.text(x+235,403,body,35,gap=1.4)
f.line(530,412,561,412,BLUE,4,True);f.line(1035,412,1066,412,BLUE,4,True)
f.path('M1305 585 V705 H295 V590',TEAL,4,True);f.text(800,680,'Đánh giá lại và cập nhật giả thuyết',34,TEAL,True)
f.text(800,799,'Sơ đồ tổ chức bài học, không phải phác đồ trị liệu cố định của Bowen.',29,GREY)
f.save('F27-Part-5')
# F28
f=Art('Ba kỹ thuật hỗ trợ nhận diện mô thức','Thu thập dữ kiện và đối chiếu giả thuyết cùng thân chủ','Nguồn: Sharf (2012), tr. 542–543; Corey (2024), tr. 518. Ví dụ minh họa.')
for x,head,eng,body,example,fill in [(55,'Phỏng vấn đánh giá','Evaluation interview','Hỏi về sự kiện và\ntrình tự phản ứng','Mẹ gọi nhờ hỗ trợ;\nchị đáp thế nào?',PALE),(555,'Sơ đồ gia đình','Genogram','Ghi dữ kiện, biến cố\nvà quan hệ qua thế hệ','Mẹ và Thảo đều\ntừng chăm các em.',GREEN),(1055,'Diễn giải','Interpretation','Đối chiếu mô thức;\nkhông áp đặt nguyên nhân','Trải nghiệm của chị\ngiống và khác mẹ ra sao?',SAND)]:
 f.rect(x,190,490,478,fill,LINE);f.text(x+245,253,head,39,BLUE,True);f.text(x+245,298,eng,31,GREY);f.line(x+40,330,x+450,330,LINE,2);f.text(x+245,386,body,34);f.line(x+40,479,x+450,479,LINE,2);f.text(x+245,525,'Ví dụ',30,TEAL,True);f.text(x+245,573,example,30)
f.line(545,420,551,420,BLUE,3,True);f.line(1045,420,1051,420,BLUE,3,True)
f.rect(200,709,1200,87,GREEN,'#A3C7BD');f.text(800,762,'Ba kỹ thuật hỗ trợ lẫn nhau, không phải ba bước bắt buộc.',35,TEAL,True)
f.save('F28-Assessment-techniques')
# F29
f=Art('Tháo gỡ tam giác và I-position','Thay đổi phần tham gia của thân chủ, không giả định người khác đã thay đổi','Nguồn: Sharf (2012), tr. 542–545; Bowen Center, Coaching. Ví dụ minh họa.')
for x,head in [(60,'Mô thức cần khảo sát'),(820,'Mục tiêu can thiệp')]:
 f.rect(x,160,720,470,WHITE,LINE);f.text(x+360,217,head,39,BLUE,True)
 a=x+155;b=x+565;c=x+360
 f.line(a+55,335,b-55,335,RED,4,False,True);f.text(c,310,'Căng thẳng cha mẹ',27,RED,True)
 f.line(a+30,382,c-26,480,BLUE,6 if x==60 else 3);f.line(b-30,382,c+26,480,GREY,3)
 for xx,yy,label in [(a,335,'Mẹ'),(b,335,'Cha'),(c,525,'Thảo')]:
  f.circle(xx,yy,51,GREEN if label=='Thảo' else PALE,BLUE,3);f.text(xx,yy+11,label,32,NAVY,True)
 if x==60:f.text(x+100,465,'Chia sẻ\nnỗi khổ',27,BLUE,True)
 else:f.text(x+100,465,'Giữ\nliên hệ',27,TEAL,True)
 f.text(c,607,'Có thể bị kéo vào mâu thuẫn' if x==60 else 'Không giải quyết thay cha mẹ',28,GREY)
f.rect(65,650,1470,145,GREEN,'#A3C7BD');f.text(800,694,'I-position: lập trường cá nhân được cân nhắc',34,TEAL,True);f.text(800,739,'“Con muốn hỗ trợ ba mẹ, nhưng tháng này con chỉ có thể góp trong khả năng của mình.”',31,NAVY);f.text(800,777,'Nét đứt: căng thẳng vẫn có thể tồn tại. Duy trì liên hệ chỉ khi an toàn.',26,GREY)
f.save('F29-Detriangulation')
# F30
f=Art('Genogram gia đình Thảo','Bốn thế hệ – dữ kiện quan hệ từ tình huống học tập','Nguồn: Case study Thảo (SIU); ký hiệu theo Sharf (2012), tr. 543; Corey (2024), tr. 518.')
# family structure: descent from the maternal couple to Mother only; spouse Quan is not a sibling
for y,n in [(198,'Thế hệ 1'),(356,'Thế hệ 2'),(524,'Thế hệ 3'),(687,'Thế hệ 4')]:f.text(55,y,n,28,GREY,True,'start')
f.rect(230,145,1020,620,WHITE,'#D4DEE9',14,2)
f.line(780,200,980,200,GREY,4);f.line(880,200,880,315,GREY,4)
f.line(665,360,835,360,GREY,4);f.path('M750 360 V433 M335 433 H1160 M335 433 V486 M960 433 V486 M1160 433 V486',GREY,4)
f.line(385,530,620,530,GREY,4);f.path('M502.5 530 V648',GREY,4)
# symbols are drawn after connectors
f.rect(690,155,90,90,PALE,BLUE,0,3);f.path('M690 155 L780 245 M780 155 L690 245',GREY,3);f.circle(1025,200,45,PALE,BLUE);f.text(735,279,'Ông ngoại',29,NAVY);f.text(1025,279,'Bà ngoại',29,NAVY)
f.rect(575,315,90,90,PALE,BLUE,0,3);f.circle(880,360,45,PALE,BLUE);f.text(620,420,'Cha',28,NAVY);f.text(880,420,'Mẹ',28,NAVY)
f.circle(335,530,44,GREEN,BLUE);f.circle(335,530,50,'none',TEAL,3);f.text(335,540,'34',32,NAVY,True);f.text(335,600,'Thảo',32,TEAL,True)
f.rect(620,486,88,88,PALE,BLUE,0,3);f.text(664,600,'Quân',30)
f.circle(960,530,44,PALE,BLUE);f.text(960,540,'31',31,NAVY,True);f.text(960,600,'Linh',30)
f.rect(1116,486,88,88,PALE,BLUE,0,3);f.text(1160,540,'28',31,NAVY,True);f.text(1160,600,'Khoa',30)
f.rect(458.5,648,88,88,PALE,BLUE,0,3);f.text(502.5,702,'3',31,NAVY,True);f.text(502.5,755,'Bin',29)
f.rect(1275,145,280,620,SAND,LINE,12);f.text(1415,194,'Chú giải',35,BLUE,True)
f.rect(1300,225,42,42,WHITE,BLUE,0,3);f.text(1360,255,'Nam',28,NAVY,False,'start');f.circle(1321,306,21,WHITE,BLUE);f.text(1360,316,'Nữ',28,NAVY,False,'start');f.circle(1321,370,19,WHITE,BLUE);f.circle(1321,370,24,'none',TEAL,3);f.text(1360,380,'Thân chủ',27,NAVY,False,'start');f.rect(1300,414,42,42,WHITE,BLUE,0,3);f.path('M1300 414 L1342 456 M1342 414 L1300 456',GREY,3);f.text(1360,445,'Đã mất',27,NAVY,False,'start')
f.line(1300,493,1342,493,GREY,3);f.text(1360,503,'Quan hệ',27,NAVY,False,'start');f.text(1415,557,'Tuổi chưa biết\nđể trống.',27,GREY);f.line(1300,609,1530,609,LINE,2);f.text(1415,657,'Giả thuyết cần\nkhảo sát thêm:\ntam giác; mô thức\nliên thế hệ.',25,NAVY)
f.text(800,808,'Chỉ thể hiện các quan hệ được nêu trong tình huống; không suy ra mức biệt hóa.',29,GREY)
f.save('F30-Thao-genogram')
with (ROOT/'figure-manifest.csv').open('w',encoding='utf-8-sig',newline='') as h:
 w=csv.writer(h);w.writerow(['figure','slide','word_page','file']);
 for p in sorted((ROOT/'tiff').glob('*.tiff')):
  n=int(p.name[1:3]);w.writerow([p.stem,n,n+2,p.name])
