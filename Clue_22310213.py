# clue_gui.py (versión reajustada)
# CLUE – Simulador 2D optimizado con interfaz y personajes animados
# Requisitos: pip install pygame

import math, random, pygame
from dataclasses import dataclass

# ========================
# Datos base del juego
# ========================
PERSONAJES = [
    {"nombre": "Dr. Silva",    "profesion": "Médico forense",    "color": (52,152,219)},
    {"nombre": "Sra. Blanc",   "profesion": "Chef ejecutiva",    "color": (236,240,241)},
    {"nombre": "Sr. Rojo",     "profesion": "Empresario vinícola","color": (231,76,60)},
    {"nombre": "Sra. Verde",   "profesion": "Curadora de museo", "color": (46,204,113)},
    {"nombre": "Coronel Azul", "profesion": "Oficial retirado",  "color": (41,128,185)}
]
ARMAS = ["Cuchillo","Pistola","Veneno","Candelabro","Cuerda"]
LUGARES = ["Biblioteca","Cocina","Jardín","Sala principal","Habitación del huésped"]

CASOS = [
    ("Dr. Silva","Cuchillo","Biblioteca","El Dr. Silva usó un cuchillo en la biblioteca.",["Bata con sangre.","Herida precisa.","Olor a desinfectante."]),
    ("Sra. Blanc","Pistola","Cocina","La Sra. Blanc disparó en la cocina.",["Aroma a pólvora.","Delantal manchado.","Casquillos en el suelo."]),
    ("Sr. Rojo","Veneno","Jardín","El Sr. Rojo envenenó a su socio en el jardín.",["Copa con vino.","Restos de hojas.","Toxina vegetal encontrada."]),
    ("Sra. Verde","Candelabro","Sala principal","La Sra. Verde golpeó con un candelabro en la sala principal.",["Candelabro roto.","Huellas femeninas.","Golpe bajo la lámpara."]),
    ("Coronel Azul","Cuerda","Habitación del huésped","El Coronel Azul estranguló en la habitación del huésped.",["Marcas en el cuello.","Cuerda militar.","Sin señales de lucha."])
]

# ========================
# Configuración visual
# ========================
NAVY=(10,28,48); LIGHT=(225,231,236); GRAY=(33,45,64); ACCENT=(126,87,194)
OK=(76,175,80); BAD=(244,67,54); YELLOW=(255,193,7)
WIDTH,HEIGHT=1280,800; FPS=60
pygame.init()
screen=pygame.display.set_mode((WIDTH,HEIGHT))
pygame.display.set_caption("CLUE – Simulador 2D")
clock=pygame.time.Clock()
TITLE_FONT=pygame.font.SysFont("arial",48,True)
H2_FONT=pygame.font.SysFont("arial",30,True)
UI_FONT=pygame.font.SysFont("arial",24)
SMALL_FONT=pygame.font.SysFont("arial",18)

@dataclass
class Button:
    rect:pygame.Rect;label:str;callback:callable;enabled:bool=True
    def draw(self,s):
        c=ACCENT if self.enabled else (100,100,100)
        if self.rect.collidepoint(pygame.mouse.get_pos()):c=(min(c[0]+25,255),min(c[1]+25,255),min(c[2]+25,255))
        pygame.draw.rect(s,c,self.rect,border_radius=10);pygame.draw.rect(s,(255,255,255),self.rect,2,10)
        s.blit(UI_FONT.render(self.label,True,(255,255,255)),UI_FONT.render(self.label,True,(255,255,255)).get_rect(center=self.rect.center))
    def handle(self,e):
        if self.enabled and e.type==pygame.MOUSEBUTTONDOWN and e.button==1 and self.rect.collidepoint(e.pos):self.callback()

class Selector:
    def __init__(self,t,opts,x,y,w=360):
        self.t=t;self.opts=opts;self.i=0;self.rect=pygame.Rect(x,y,w,130)
        self.l=pygame.Rect(x+10,y+70,45,40);self.r=pygame.Rect(x+w-55,y+70,45,40)
    @property
    def value(self):return self.opts[self.i]
    def next(self):self.i=(self.i+1)%len(self.opts)
    def prev(self):self.i=(self.i-1)%len(self.opts)
    def draw(self,s):
        pygame.draw.rect(s,GRAY,self.rect,0,16);pygame.draw.rect(s,(255,255,255),self.rect,2,16)
        s.blit(H2_FONT.render(self.t,True,LIGHT),(self.rect.x+15,self.rect.y+10))
        pygame.draw.polygon(s,LIGHT,[(self.l.right-10,self.l.y+10),(self.l.x+10,self.l.y+20),(self.l.right-10,self.l.bottom-10)])
        pygame.draw.polygon(s,LIGHT,[(self.r.x+10,self.r.y+10),(self.r.right-10,self.r.y+20),(self.r.x+10,self.r.bottom-10)])
        pygame.draw.rect(s,LIGHT,self.l,2,8);pygame.draw.rect(s,LIGHT,self.r,2,8)
        s.blit(UI_FONT.render(str(self.value),True,(255,255,255)),UI_FONT.render(str(self.value),True,(255,255,255)).get_rect(center=(self.rect.centerx,self.rect.y+90)))
    def handle(self,e):
        if e.type==pygame.MOUSEBUTTONDOWN and e.button==1:
            if self.l.collidepoint(e.pos):self.prev()
            elif self.r.collidepoint(e.pos):self.next()

class Character:
    def __init__(self,d,x,y):self.n=d['nombre'];self.c=d['color'];self.bx=x;self.by=y;self.t=random.random()*3.14
    def draw(self,s,t):
        y=self.by+math.sin(self.t+t*0.002)*6;x=self.bx
        pygame.draw.rect(s,self.c,(x-25,y-25,50,70),border_radius=10)
        pygame.draw.circle(s,(250,224,199),(int(x),int(y-40)),18)
        pygame.draw.circle(s,(0,0,0),(int(x-6),int(y-43)),3);pygame.draw.circle(s,(0,0,0),(int(x+6),int(y-43)),3)
        s.blit(SMALL_FONT.render(self.n,True,LIGHT),SMALL_FONT.render(self.n,True,LIGHT).get_rect(center=(x,y+55)))

MENU,PLAY,RESULT=0,1,2
class Game:
    def __init__(self):
        self.state=MENU;self.sprites=[Character(p,(i+1)*WIDTH//6,HEIGHT//2) for i,p in enumerate(PERSONAJES)]
        self.btn_play=Button(pygame.Rect(WIDTH//2-100,HEIGHT-140,200,60),"Jugar",self.start)
        self.sel_p=Selector("Sospechoso",[p['nombre'] for p in PERSONAJES],80,120)
        self.sel_a=Selector("Arma",ARMAS,80,280)
        self.sel_l=Selector("Locación",LUGARES,80,440)
        self.btn_clue=Button(pygame.Rect(520,120,200,50),"Pista",self.clue)
        self.btn_res=Button(pygame.Rect(520,190,200,50),"Resolver",self.resolve)
        self.btn_re=Button(pygame.Rect(520,260,200,50),"Reiniciar",self.start)
        self.truth=None;self.idx=0;self.alpha=0;self.aciertos=0;self.result_text=[]
    def start(self):
        self.state=PLAY;self.truth=random.choice(CASOS);self.idx=0;self.alpha=0;self.aciertos=0;self.result_text.clear()
    def clue(self):
        if self.truth and self.idx<3:self.idx+=1;self.alpha=0
    def resolve(self):
        c,a,l,h,_=self.truth;self.aciertos=(self.sel_p.value==c)+(self.sel_a.value==a)+(self.sel_l.value==l)
        self.result_text=[f"Selección: {self.sel_p.value} • {self.sel_a.value} • {self.sel_l.value}",f"Verdad: {c} • {a} • {l}",f"Aciertos: {self.aciertos}/3","",h];self.state=RESULT
    def bg(self):
        screen.fill(NAVY)
    def menu(self):
        self.bg();screen.blit(TITLE_FONT.render("CLUE — Simulador 2D",True,LIGHT),(WIDTH//2-230,60))
        for sp in self.sprites:sp.draw(screen,pygame.time.get_ticks())
        self.btn_play.draw(screen)
    def play(self):
        self.bg();self.sel_p.draw(screen);self.sel_a.draw(screen);self.sel_l.draw(screen)
        self.btn_clue.draw(screen);self.btn_res.draw(screen);self.btn_re.draw(screen)
        area=pygame.Rect(800,120,420,500);pygame.draw.rect(screen,(22,32,52),area,0,20);pygame.draw.rect(screen,(255,255,255),area,2,20)
        screen.blit(H2_FONT.render("Pistas",True,YELLOW),(area.x+15,area.y+10))
        if self.truth:
            _,_,_,_,p=self.truth;y=area.y+60
            for i in range(self.idx):
                for line in wrap(p[i],UI_FONT,area.width-40):screen.blit(UI_FONT.render(line,True,LIGHT),(area.x+20,y));y+=28
    def result(self):
        self.bg();box=pygame.Rect(100,100,WIDTH-200,HEIGHT-200)
        pygame.draw.rect(screen,(22,38,62),box,0,20);pygame.draw.rect(screen,(255,255,255),box,2,20)
        color=OK if self.aciertos==3 else (YELLOW if self.aciertos==2 else BAD)
        screen.blit(TITLE_FONT.render("Resultado",True,LIGHT),(box.x+30,box.y+20))
        screen.blit(H2_FONT.render(f"Aciertos: {self.aciertos}/3",True,color),(box.x+30,box.y+80))
        y=box.y+130
        for line in para(self.result_text,UI_FONT,box.width-60):screen.blit(line,(box.x+30,y));y+=28
        self.btn_re.rect.topleft=(box.right-240,box.bottom-80);self.btn_re.draw(screen)
    def handle(self,e):
        if self.state==MENU:self.btn_play.handle(e)
        elif self.state==PLAY:
            self.sel_p.handle(e);self.sel_a.handle(e);self.sel_l.handle(e)
            self.btn_clue.handle(e);self.btn_res.handle(e);self.btn_re.handle(e)
        elif self.state==RESULT:self.btn_re.handle(e)
    def draw(self):
        {MENU:self.menu,PLAY:self.play,RESULT:self.result}[self.state]()

def wrap(t, f, m):
    w = t.split()
    l = []
    c = ""
    for wd in w:
        test = (c + " " + wd).strip()
        if f.size(test)[0] <= m:
            c = test
        else:
            l.append(c)
            c = wd
    if c:
        l.append(c)
    return l


def para(ls, f, m):
    r = []
    for b in ls:
        for line in wrap(b, f, m):
            r.append(f.render(line, True, (225, 231, 236)))
    return r

def para(ls,f,m):
    r=[]
    for b in ls:
        for line in wrap(b,f,m):r.append(f.render(line,True,LIGHT))
    return r

def main():
    g=Game();run=True
    while run:
        for e in pygame.event.get():
            if e.type==pygame.QUIT:run=False
            elif e.type==pygame.KEYDOWN and e.key==pygame.K_ESCAPE:
                g.state=MENU if g.state!=MENU else None;run=bool(g.state)
            else:g.handle(e)
        g.draw();pygame.display.flip();clock.tick(FPS)
    pygame.quit()
if __name__=="__main__":main()