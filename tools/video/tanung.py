import cairocffi as cairo, math, subprocess, os, sys
W,H,FPS = 1080,1920,30
F='DejaVu Sans'
SC = [
 (4.5, None, None, 'Đèo Tà Nung\nĐà Lạt', 'Cung đèo ĐT725 · rừng thông · đi miễn phí'),
 (4.5, '1/4', 'Ở ĐÂU', 'Phía tây nam\nĐà Lạt', 'Theo hướng thác Cam Ly vào ĐT725, đầu đèo cách chợ khoảng 10–15 km'),
 (4.5, '2/4', 'MÙA ĐẸP', 'Dã quỳ\ntháng 10–11', 'Sáng sớm mùa khô, mây phủ thung lũng đến khoảng 7–8 giờ'),
 (4.5, '3/4', 'NÊN GHÉ', 'Cao Nguyên Hoa\nThe Florest', "Gà nướng cơm lam ở bon K'Ho Srê Tơr Nun dưới chân đèo"),
 (4.5, '4/4', 'ĐỪNG TÌM', 'Thung lũng hoa\nTà Nung', 'Google ghi đã đóng vĩnh viễn · thác Cửa Thần, Hang Dơi không có trên Maps'),
 (5.5, None, None, 'Bài đầy đủ', 'ladotravel.com\n/blog/deo-ta-nung-da-lat'),
]
GREEN=(0x1d/255,0x3a/255,0x2c/255); GOLD=(0xf2/255,0xb6/255,0x32/255)
def rgb(h): return tuple(int(h[i:i+2],16)/255 for i in (1,3,5))

def pine(c,x,y,s):
    c.set_source_rgb(*rgb('#1f3b2b'))
    for k in range(3):
        w=s*(1-k*0.22); top=y-s*0.9-k*s*0.45
        c.move_to(x,top-s*0.5); c.line_to(x+w*0.55,top+s*0.45); c.line_to(x-w*0.55,top+s*0.45); c.close_path(); c.fill()
    c.set_source_rgb(*rgb('#3b2a1e')); c.rectangle(x-s*0.06,y-s*0.5,s*0.12,s*0.5); c.fill()

def cloud(c,x,y,s,a):
    c.set_source_rgba(1,1,1,a)
    for dx,dy,r in [(0,0,1),(0.9,0.15,0.8),(-0.9,0.2,0.75),(1.7,0.35,0.55),(-1.7,0.38,0.5)]:
        c.arc(x+dx*s,y+dy*s,r*s,0,2*math.pi); c.fill()
    c.rectangle(x-1.9*s,y+0.3*s,3.8*s,0.6*s); c.fill()

def background(c,t,T):
    # sky gradient warming over the whole video
    g=cairo.LinearGradient(0,0,0,1200)
    g.add_color_stop_rgb(0,*rgb('#f6d3a1')); g.add_color_stop_rgb(0.5,*rgb('#e9c6df')); g.add_color_stop_rgb(1,*rgb('#b9a7da'))
    c.set_source(g); c.rectangle(0,0,W,H); c.fill()
    # sun rising
    sy=760-160*min(1,t/T)
    sg=cairo.RadialGradient(780,sy,0,780,sy,260); sg.add_color_stop_rgba(0,1,.97,.84,1); sg.add_color_stop_rgba(.35,1,.85,.54,.95); sg.add_color_stop_rgba(1,1,.85,.54,0)
    c.set_source(sg); c.arc(780,sy,260,0,2*math.pi); c.fill()
    # far hills
    for col,base,amp,ph in [('#9b8fc4',820,60,0.0),('#7f78ae',900,50,1.3)]:
        c.set_source_rgb(*rgb(col)); c.move_to(0,H)
        for x in range(0,W+20,20): c.line_to(x,base-amp*math.sin(x/180+ph)-amp*0.5*math.sin(x/70+ph))
        c.line_to(W,H); c.close_path(); c.fill()
    # cloud sea drifting
    for i in range(9):
        x=((i*190+t*38*(1+(i%3)*0.4))%(W+500))-250; y=930+(i%3)*28
        cloud(c,x,y,70+(i%4)*14,0.85)
    c.set_source_rgba(1,1,1,0.9); c.rectangle(0,980,W,120); c.fill()
    # near hill with pines
    c.set_source_rgb(*rgb('#3f6b4f')); c.move_to(0,H); c.line_to(0,1080)
    for x in range(0,W+20,20): c.line_to(x,1060+40*math.sin(x/260)+18*math.sin(x/90))
    c.line_to(W,H); c.close_path(); c.fill()
    for x,s in [(70,130),(170,95),(930,150),(1020,110),(560,70)]:
        pine(c,x,1085+30*math.sin(x/260),s)
    c.set_source_rgb(*rgb('#2f5a43')); c.rectangle(0,1180,W,H-1180); c.fill()
    # winding road
    c.set_source_rgb(*rgb('#6b6158')); c.set_line_width(46); c.set_line_cap(1)
    c.move_to(-40,1150); c.curve_to(300,1060,520,1180,700,1080); c.curve_to(860,990,980,1070,1140,1030); c.stroke()
    c.set_source_rgb(1,1,1); c.set_line_width(4); c.set_dash([22,22], (t*80)%44)
    c.move_to(-40,1150); c.curve_to(300,1060,520,1180,700,1080); c.curve_to(860,990,980,1070,1140,1030); c.stroke(); c.set_dash([])
    # wild sunflowers (dã quỳ)
    for i in range(26):
        x=(i*43+17)%W; y=1120+((i*37)%50)+ (0 if i%2 else 30)
        sw=4*math.sin(t*2+i)
        c.set_source_rgb(*rgb('#3b6a3e')); c.set_line_width(4); c.move_to(x,y+30); c.line_to(x+sw,y); c.stroke()
        c.set_source_rgb(*rgb('#f4c21b'))
        for k in range(8):
            ang=k*math.pi/4; c.arc(x+sw+11*math.cos(ang),y+11*math.sin(ang),7,0,2*math.pi); c.fill()
        c.set_source_rgb(*rgb('#8a5a14')); c.arc(x+sw,y,6,0,2*math.pi); c.fill()


def wrap(c,text,size,maxw,bold=False):
    c.select_font_face(F,0,1 if bold else 0); c.set_font_size(size)
    out=[]
    for para in text.split('\n'):
        line=''
        for w in para.split(' '):
            tr=(line+' '+w).strip()
            if c.text_extents(tr)[4]>maxw and line: out.append(line); line=w
            else: line=tr
        out.append(line)
    return out

def rr(c,x,y,w,h,r):
    c.new_sub_path(); c.arc(x+w-r,y+r,r,-math.pi/2,0); c.arc(x+w-r,y+h-r,r,0,math.pi/2); c.arc(x+r,y+h-r,r,math.pi/2,math.pi); c.arc(x+r,y+r,r,math.pi,1.5*math.pi); c.close_path()

def frame(t,T,sc,lt):
    s=cairo.ImageSurface(cairo.FORMAT_RGB24,W,H); c=cairo.Context(s)
    background(c,t,T)
    # header
    c.select_font_face(F,0,1); c.set_font_size(58); c.set_source_rgb(*GREEN); c.move_to(60,110); c.show_text('LaDo ')
    c.set_source_rgb(*rgb('#b07f12')); c.show_text('Travel')
    c.set_font_size(38); c.set_source_rgb(*GREEN); ext=c.text_extents('ladotravel.com'); c.move_to(W-60-ext[4],100); c.show_text('ladotravel.com')
    dur,tag,kick,title,body=sc
    a=min(1,lt/0.45, (dur-lt)/0.35 if dur-lt<0.35 else 1)
    dy=(1-min(1,lt/0.45))*40
    c.push_group()
    x0,y0,w0=50,1240+dy,W-100
    tl=wrap(c,title,92,w0-100,True); bl=wrap(c,body,50,w0-100)
    h0=80+(80 if tag else 0)+len(tl)*108+30+len(bl)*68+60
    c.set_source_rgba(*rgb('#16271d'),0.93); rr(c,x0,y0,w0,h0,40); c.fill()
    y=y0+80
    if tag:
        c.set_source_rgb(*GOLD); rr(c,x0+50,y-52,130,70,35); c.fill()
        c.select_font_face(F,0,1); c.set_font_size(42); c.set_source_rgb(*rgb('#1d1a10')); c.move_to(x0+72,y-3); c.show_text(tag)
        c.set_source_rgb(*GOLD); c.set_font_size(40); c.move_to(x0+210,y-4); c.show_text(kick); y+=90
    c.select_font_face(F,0,1); c.set_font_size(92); c.set_source_rgb(1,1,1)
    for l in tl: c.move_to(x0+50,y+70); c.show_text(l); y+=108
    y+=30; c.select_font_face(F,0,0); c.set_font_size(50); c.set_source_rgb(*rgb('#d7e3db'))
    for l in bl: c.move_to(x0+50,y+50); c.show_text(l); y+=68
    c.pop_group_to_source(); c.paint_with_alpha(max(0,a))
    return s

def main():
    T=sum(x[0] for x in SC); t0=0; files=[]
    for i,sc in enumerate(SC):
        out=f'/home/claude/vid/tn{i}.mp4'; tmp=out+'.tmp.mp4'
        p=subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','bgra','-s',f'{W}x{H}','-r',str(FPS),'-i','-',
            '-c:v','libx264','-preset','veryfast','-crf','20','-pix_fmt','yuv420p',tmp],stdin=subprocess.PIPE)
        n=int(round(sc[0]*FPS))
        for k in range(n):
            lt=k/FPS; s=frame(t0+lt,T,sc,lt); p.stdin.write(bytes(s.get_data()))
        p.stdin.close(); assert p.wait()==0; os.rename(tmp,out); files.append(out); t0+=sc[0]
    open('/home/claude/vid/listtn.txt','w').write(''.join(f"file '{f}'\n" for f in files))

if __name__=='__main__':
    if len(sys.argv)>1:  # preview stills
        T=sum(x[0] for x in SC)
        for i in map(int,sys.argv[1:]):
            frame(sum(x[0] for x in SC[:i])+2,T,SC[i],2).write_to_png(f'/home/claude/vid/np{i}.png')
    else: main()
