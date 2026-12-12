import cairocffi as cairo, math, subprocess, os, sys
W,H,FPS = 1080,1920,30
F='DejaVu Sans'
SC = [
 (4.5, None, None, 'Hồ Tuyền Lâm\nĐà Lạt', 'Hồ lớn nhất quanh Đà Lạt · vào cửa miễn phí'),
 (4.5, '1/4', 'Ở ĐÂU', 'Cách trung tâm\nkhoảng 7 km', 'Gần đèo Prenn, ngay dưới Thiền viện Trúc Lâm · rộng khoảng 350 ha'),
 (4.5, '2/4', 'NÊN THỬ', 'Kayak lúc\nbình minh', 'Tour khoảng 3 giờ, từ ~410.000đ/người · sương phủ mặt hồ trước 7 giờ'),
 (4.5, '3/4', 'ÍT NGƯỜI BIẾT', 'Rừng phong\nvà đập tràn', 'Rừng phong ven hồ, đi kayak mới vào được · đập tràn ẩn trong lau sậy'),
 (4.5, '4/4', 'LƯU Ý', 'Không tắm hồ', 'Luôn mặc áo phao khi đi thuyền, kayak, SUP · mang rác về'),
 (5.5, None, None, 'Bài đầy đủ', 'ladotravel.com\n/blog/ho-tuyen-lam-da-lat'),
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
    # lake with reflections, mist and kayak
    lg=cairo.LinearGradient(0,930,0,1200); lg.add_color_stop_rgb(0,*rgb('#c9c3e6')); lg.add_color_stop_rgb(1,*rgb('#7fa8b8'))
    c.set_source(lg); c.rectangle(0,930,W,300); c.fill()
    for k in range(12):
        ww=70-k*4; c.set_source_rgba(1,.93,.72,0.35-k*0.025); c.rectangle(780-ww/2,960+k*18,ww,7); c.fill()
    for k in range(10):
        c.set_source_rgba(1,1,1,0.25); y=950+k*24; x=((k*130+t*25)%(W+300))-150; c.rectangle(x,y,220,4); c.fill()
    # islands
    for ix,iy,iw in [(240,960,180),(620,975,120)]:
        c.set_source_rgb(*rgb('#456e57')); c.save(); c.translate(ix,iy); c.scale(iw,28); c.arc(0,0,1,math.pi,2*math.pi); c.restore(); c.fill()
        for d in (-0.5,0,0.45): pine(c,ix+d*iw,iy-4,46)
    # mist band fading as time goes on
    ma=max(0,0.75-0.6*min(1,t/T))
    for i in range(7):
        x=((i*210+t*30)%(W+500))-250; cloud(c,x,985+(i%2)*20,60,ma)
    # kayak
    kx=(120+t*22)%(W+200)-100; ky=1110
    c.set_source_rgb(*rgb('#e8743b')); c.move_to(kx-70,ky); c.curve_to(kx-30,ky+18,kx+30,ky+18,kx+70,ky); c.close_path(); c.fill()
    c.set_source_rgb(*rgb('#1d3a2c')); c.arc(kx,ky-22,11,0,2*math.pi); c.fill(); c.rectangle(kx-8,ky-14,16,14); c.fill()
    c.set_line_width(5); c.move_to(kx-45,ky-30+10*math.sin(t*3)); c.line_to(kx+45,ky-2-10*math.sin(t*3)); c.stroke()
    # near hill with pines
    c.set_source_rgb(*rgb('#3f6b4f')); c.move_to(0,H); c.line_to(0,1180)
    for x in range(0,W+20,20): c.line_to(x,1170+25*math.sin(x/260)+10*math.sin(x/90))
    c.line_to(W,H); c.close_path(); c.fill()
    for x,s in [(70,130),(170,95),(930,150),(1020,110),(560,70)]:
        pine(c,x,1185+20*math.sin(x/260),s*0.8)
    c.set_source_rgb(*rgb('#2f5a43')); c.rectangle(0,1200,W,H-1200); c.fill()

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
        out=f'/home/claude/vid/tl{i}.mp4'; tmp=out+'.tmp.mp4'
        p=subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','bgra','-s',f'{W}x{H}','-r',str(FPS),'-i','-',
            '-c:v','libx264','-preset','veryfast','-crf','20','-pix_fmt','yuv420p',tmp],stdin=subprocess.PIPE)
        n=int(round(sc[0]*FPS))
        for k in range(n):
            lt=k/FPS; s=frame(t0+lt,T,sc,lt); p.stdin.write(bytes(s.get_data()))
        p.stdin.close(); assert p.wait()==0; os.rename(tmp,out); files.append(out); t0+=sc[0]
    open('/home/claude/vid/listtl.txt','w').write(''.join(f"file '{f}'\n" for f in files))

if __name__=='__main__':
    if len(sys.argv)>1:  # preview stills
        T=sum(x[0] for x in SC)
        for i in map(int,sys.argv[1:]):
            frame(sum(x[0] for x in SC[:i])+2,T,SC[i],2).write_to_png(f'/home/claude/vid/tp{i}.png')
    else: main()
