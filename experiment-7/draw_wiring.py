# -*- coding: utf-8 -*-
import cairosvg
FONT="WenQuanYi Zen Hei"
W,H=1180,860
e=[]
def add(s): e.append(s)
def text(x,y,s,size=20,col="#111",anchor="middle",weight="normal"):
    add(f'<text x="{x}" y="{y}" font-family="{FONT}" font-size="{size}" fill="{col}" '
        f'text-anchor="{anchor}" font-weight="{weight}">{s}</text>')
def line(x1,y1,x2,y2,col,w=3):
    add(f'<line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" stroke="{col}" stroke-width="{w}" stroke-linecap="round"/>')
def poly(pts,col,w=3):
    p=" ".join(f"{x},{y}" for x,y in pts)
    add(f'<polyline points="{p}" fill="none" stroke="{col}" stroke-width="{w}" stroke-linejoin="round" stroke-linecap="round"/>')
def dot(x,y,col="#111",r=5): add(f'<circle cx="{x}" cy="{y}" r="{r}" fill="{col}"/>')
def qbar(x,y,size,col,anchor="middle",weight="normal"):
    text(x,y,"Q",size,col,anchor=anchor,weight=weight)
    bw=size*0.62
    if anchor=="middle": x0,x1=x-bw/2,x+bw/2
    elif anchor=="start": x0,x1=x,x+bw
    else: x0,x1=x-bw,x
    line(x0,y-size*0.80,x1,y-size*0.80,col,max(2,size*0.09))

RED="#d11";BLK="#111";BLUE="#1565c0";GRN="#2e7d32";ORG="#e8730c";PUR="#7b1fa2"
add(f'<rect width="{W}" height="{H}" fill="#fbfbf7"/>')
text(W/2,46,"实验七  触发器 —— 实验内容①：用 74LS00 构成 RS 触发器",26,"#000",weight="bold")
text(W/2,78,"图 7.1  RS 触发器测试接线图（实际接线模拟图）",19,"#444")

# rails
vcc_y=150; gnd_y=790
line(250,vcc_y,1010,vcc_y,RED,4); text(238,vcc_y+6,"+5V",20,RED,anchor="end",weight="bold")
line(250,gnd_y,1010,gnd_y,BLK,4); text(238,gnd_y+6,"GND",20,BLK,anchor="end",weight="bold")

# chip
bx0,bx1,by0,by1=450,650,360,480
add(f'<rect x="{bx0}" y="{by0}" width="{bx1-bx0}" height="{by1-by0}" rx="6" fill="#2b2b2b" stroke="#000" stroke-width="2"/>')
add(f'<path d="M {(bx0+bx1)/2-14} {by0} a14,14 0 0 0 28,0" fill="#111"/>')
text((bx0+bx1)/2,418,"74LS00",22,"#fff",weight="bold")
text((bx0+bx1)/2,444,"四 2 输入与非门",13,"#bbb")
bpins=[472,498,524,550,576,602,628]; tip_b=502; tip_t=338
for i,x in enumerate(bpins):
    line(x,by1,x,tip_b,"#888",6); text(x,by1-6,str(i+1),12,"#fff")
    line(x,by0,x,tip_t,"#888",6); text(x,by0+14,str(14-i),12,"#fff")
p1,p2,p3,p4,p5,p6,p7=bpins; p14=bpins[0]

# components
def switch(cx,cy,label,col):
    add(f'<rect x="{cx-34}" y="{cy-20}" width="68" height="40" rx="6" fill="#eee" stroke="#333" stroke-width="2"/>')
    dot(cx-18,cy,"#333",4); dot(cx+18,cy,"#333",4); line(cx-18,cy,cx+14,cy-12,"#333",4)
    text(cx,cy-30,label,18,col,weight="bold"); text(cx,cy+40,"电平开关",14,"#555")
def led(cx,cy,label,col):
    add(f'<circle cx="{cx}" cy="{cy}" r="18" fill="#fff3b0" stroke="#caa400" stroke-width="3"/>')
    add(f'<circle cx="{cx}" cy="{cy}" r="7" fill="{col}"/>')
    text(cx,cy-28,label,18,col,weight="bold"); text(cx,cy+42,"指示灯",14,"#555")
K1=(210,560);K2=(210,680);L0=(980,560);L1=(980,680)
switch(*K1,"K1",BLUE); switch(*K2,"K2",GRN); led(*L0,"L0",ORG); led(*L1,"L1",PUR)

# wiring
poly([(p14,tip_t),(p14,vcc_y)],RED,3); dot(p14,vcc_y,RED)
poly([(p7,tip_b),(p7,gnd_y)],BLK,3); dot(p7,gnd_y,BLK)
poly([(p1,tip_b),(p1,560),(K1[0]+34,560)],BLUE,3)
poly([(p4,tip_b),(p4,680),(K2[0]+34,680)],GRN,3)
poly([(p3,tip_b),(p3,560),(L0[0]-18,560)],ORG,3); dot(p3,560,ORG)
poly([(p5,tip_b),(p5,560)],ORG,3); dot(p5,560,ORG)
poly([(p6,tip_b),(p6,680),(L1[0]-18,680)],PUR,3); dot(p6,680,PUR)
fb=525; poly([(p2,tip_b),(p2,fb),(p6,fb)],PUR,3); dot(p6,fb,PUR)
text(p1-8,548,"R",15,BLUE,anchor="end",weight="bold")
text(p4-8,668,"S",15,GRN,anchor="end",weight="bold")
text(720,552,"Q",16,ORG,weight="bold")
qbar(720,672,16,PUR,weight="bold")
text(p2+14,fb-8,"反馈",11,PUR)

# inset logic
ix,iy=770,108
add(f'<rect x="{ix}" y="{iy}" width="330" height="160" rx="8" fill="#fff" stroke="#bbb" stroke-width="1.5"/>')
text(ix+165,iy+26,"逻辑等效：两个与非门交叉耦合",15,"#333")
def nand(x,y):
    w,h=46,40
    add(f'<path d="M {x} {y} h {w*0.55} a {h/2} {h/2} 0 0 1 0 {h} h {-w*0.55} z" fill="#eef" stroke="#333" stroke-width="2"/>')
    add(f'<circle cx="{x+w*0.55+h/2+5}" cy="{y+h/2}" r="5" fill="#fff" stroke="#333" stroke-width="2"/>')
    return (x,y+h*0.28),(x,y+h*0.72),(x+w*0.55+h/2+10,y+h/2)
g1i1,g1i2,g1o=nand(ix+70,iy+50)
g2i1,g2i2,g2o=nand(ix+70,iy+100)
text(ix+50,g1i1[1]+4,"R",13,BLUE,anchor="end")
text(ix+50,g2i2[1]+8,"S",13,GRN,anchor="end")
text(g1o[0]+26,g1o[1]+4,"Q",13,ORG,anchor="start")
qbar(g2o[0]+30,g2o[1]+8,13,PUR,anchor="start")
line(g1i1[0],g1i1[1],g1i1[0]-26,g1i1[1],BLUE,2)
line(g2i2[0],g2i2[1],g2i2[0]-26,g2i2[1],GRN,2)
line(g1o[0],g1o[1],g1o[0]+22,g1o[1],ORG,2)
line(g2o[0],g2o[1],g2o[0]+22,g2o[1],PUR,2)
poly([(g1o[0]+10,g1o[1]),(g1o[0]+10,g1o[1]-14),(g2i1[0]-12,g1o[1]-14),(g2i1[0]-12,g2i1[1]),(g2i1[0],g2i1[1])],ORG,2)
poly([(g2o[0]+18,g2o[1]),(g2o[0]+18,g2o[1]+14),(g1i2[0]-20,g2o[1]+14),(g1i2[0]-20,g1i2[1]),(g1i2[0],g1i2[1])],PUR,2)

# truth table
tx,ty=770,320
add(f'<rect x="{tx}" y="{ty}" width="330" height="180" rx="8" fill="#fff" stroke="#bbb" stroke-width="1.5"/>')
text(tx+165,ty+26,"表7.1  RS触发器功能表（实测）",15,"#333",weight="bold")
cols=[tx+34,tx+82,tx+130,tx+178,tx+255]
hdr=["R","S","Q",None,"说明"]
for c,v in enumerate(hdr):
    if v: text(cols[c],ty+54,v,14,"#000",weight="bold")
qbar(cols[3],ty+54,14,"#000",weight="bold")
line(tx+14,ty+62,tx+316,ty+62,"#999",1)
data=[("1","0","0","1","置0（复位）"),("0","1","1","0","置1（置位）"),
      ("1","1","—","—","保持"),("0","0","1","1","非法状态")]
for r,row in enumerate(data):
    yy=ty+86+r*25
    for c,v in enumerate(row): text(cols[c],yy,v,14,"#222")

# legend
text(70,820,"接线：R、S 由电平开关 K1、K2 输入；输出端分别接指示灯 L0（Q）、L1（Q 非）；",14,"#333",anchor="start")
text(70,844,"芯片 pin14 接 +5V，pin7 接 GND。两个与非门交叉耦合即构成基本 RS 触发器。",14,"#333",anchor="start")

svg=f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}">'+"".join(e)+"</svg>"
open("/tmp/wiring.svg","w").write(svg)
cairosvg.svg2png(url="/tmp/wiring.svg",write_to="/tmp/wiring.png",output_width=W,output_height=H)
print("done")
