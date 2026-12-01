S=60; OX=170; OY=190   # px por metro, origem
W_EXT=0.15; W_INT=0.10
def p(x): return x*S
o=[]
a=o.append
def X(x): return OX+p(x)
def Y(y): return OY+p(y)
# ---- desenho ----
a(f'<svg xmlns="http://www.w3.org/2000/svg" width="{OX*2+p(9)}" height="{OY+p(7)+190}" viewBox="0 0 {OX*2+p(9)} {OY+p(7)+190}" font-family="Arial, Helvetica, sans-serif">')
a('<rect width="100%" height="100%" fill="#fff"/>')
a(f'<text x="{X(4.5)}" y="38" font-size="24" font-weight="bold" text-anchor="middle">PLANTA BAIXA – RESIDÊNCIA</text>')
a(f'<text x="{X(4.5)}" y="62" font-size="13" text-anchor="middle" fill="#444">Área construída: 9,00 × 7,00 = 63,00 m²  ·  medidas em metros</text>')
# limites laterais (tracejado) e nomes dos lados
m=1.2
a(f'<rect x="{X(-m)}" y="{Y(-m)}" width="{p(9+2*m)}" height="{p(7+2*m)}" fill="none" stroke="#999" stroke-dasharray="8 6"/>')
a(f'<text x="{X(4.5)}" y="{Y(-m)-8}" font-size="15" font-weight="bold" text-anchor="middle">LADO BÍBLIA</text>')
a(f'<text x="{X(4.5)}" y="{Y(7+m)+22}" font-size="16" font-weight="bold" text-anchor="middle">FRENTE PARA A RUA</text>')
a(f'<text transform="translate({X(-m)-12},{Y(3.5)}) rotate(-90)" font-size="15" font-weight="bold" text-anchor="middle">LADO GRUPO</text>')
a(f'<text transform="translate({X(9+m)+12},{Y(3.5)}) rotate(90)" font-size="15" font-weight="bold" text-anchor="middle">LADO SISTEMA</text>')
# pisos
def floor(x,y,w,h,c): a(f'<rect x="{X(x)}" y="{Y(y)}" width="{p(w)}" height="{p(h)}" fill="{c}"/>')
floor(5,0,4,7,"#fdf6e3"); floor(3.5,0,1.5,3,"#e3f2fd"); floor(3.5,3,1.5,1,"#f3f3f3")
floor(0,0,3.5,4,"#eef7ea"); floor(0,4,5,3,"#eef7ea")
# paredes: lista de segmentos (x1,y1,x2,y2,espessura)
walls=[(0,0,9,0,W_EXT),(0,7,9,7,W_EXT),(0,0,0,7,W_EXT),(9,0,9,7,W_EXT),
       (5,0,5,3,W_INT),(5,4,5,7,W_INT),        # entre sala/cozinha e o resto (vão de 1 m p/ circulação)
       (3.5,0,3.5,4,W_INT),                     # quarto 1 | banheiro/circulação
       (3.5,3,5,3,W_INT),                       # banheiro | circulação
       (0,4,5,4,W_INT)]                         # quartos 1/circulação | quarto 2
for x1,y1,x2,y2,t in walls:
    a(f'<line x1="{X(x1)}" y1="{Y(y1)}" x2="{X(x2)}" y2="{Y(y2)}" stroke="#222" stroke-width="{p(t)}" stroke-linecap="square"/>')
# aberturas: apaga parede (branco) e desenha folha + arco
def gap(x1,y1,x2,y2,t):
    a(f'<line x1="{X(x1)}" y1="{Y(y1)}" x2="{X(x2)}" y2="{Y(y2)}" stroke="#fff" stroke-width="{p(t)+2}"/>')
def door(hx,hy,ex,ey,ox,oy,t):
    """dobradiça (hx,hy); fim do vão (ex,ey); folha aberta aponta p/ (ox,oy)"""
    gap(hx,hy,ex,ey,t)
    a(f'<line x1="{X(hx)}" y1="{Y(hy)}" x2="{X(ox)}" y2="{Y(oy)}" stroke="#c0392b" stroke-width="2.5"/>')
    import math
    r=p(math.hypot(ex-hx,ey-hy))
    # sentido do arco
    cross=(ex-hx)*(oy-hy)-(ey-hy)*(ox-hx)
    sweep=1 if cross>0 else 0
    a(f'<path d="M{X(ex)},{Y(ey)} A{r},{r} 0 0 {sweep} {X(ox)},{Y(oy)}" fill="none" stroke="#c0392b" stroke-width="1.2" stroke-dasharray="4 3"/>')
def window(x1,y1,x2,y2,t):
    gap(x1,y1,x2,y2,t)
    horiz = y1==y2
    d=p(t)/2
    for k in (-d,0,d):
        if horiz: a(f'<line x1="{X(x1)}" y1="{Y(y1)+k}" x2="{X(x2)}" y2="{Y(y2)+k}" stroke="#1f6fb2" stroke-width="1.6"/>')
        else:     a(f'<line x1="{X(x1)+k}" y1="{Y(y1)}" x2="{X(x2)+k}" y2="{Y(y2)}" stroke="#1f6fb2" stroke-width="1.6"/>')
# portas
door(6.0,7,5.1,7,6.0,6.1,W_EXT)        # entrada social (frente), na sala
door(5.9,0,5.1,0,5.9,0.8,W_EXT)        # porta dos fundos, na cozinha (lado bíblia)
door(5,4.1,5,4.9,5.8,4.1,W_INT)        # quarto 2 -> sala
door(3.5,3.9,3.5,3.15,4.25,3.9,W_INT)  # quarto 1 -> circulação
door(4.9,3,4.2,3,4.9,2.3,W_INT)        # banheiro -> circulação
gap(5,3,5,4,W_INT)                     # passagem sala/cozinha -> circulação
# janelas
window(7.3,0,8.6,0,W_EXT)    # cozinha
window(3.9,0,4.6,0,W_EXT)    # banheiro (basculante)
window(7.3,7,8.6,7,W_EXT)    # sala
window(2.4,7,3.6,7,W_EXT)    # quarto 2
window(0,1.4,0,2.6,W_EXT)    # quarto 1 (lado Grupo)
# textos dos cômodos
def label(x,y,n,area,dim):
    fs=14 if n=="BANHEIRO" else 17
    a(f'<text x="{X(x)}" y="{Y(y)}" font-size="{fs}" font-weight="bold" text-anchor="middle">{n}</text>')
    a(f'<text x="{X(x)}" y="{Y(y)+18}" font-size="12" text-anchor="middle" fill="#333">{dim}</text>')
    a(f'<text x="{X(x)}" y="{Y(y)+33}" font-size="12" text-anchor="middle" fill="#333">{area}</text>')
label(7,1.6,"COZINHA","","")
label(7,5.0,"SALA","","")
a(f'<text x="{X(7)}" y="{Y(3.5)}" font-size="12" text-anchor="middle" fill="#555">sala + cozinha integradas</text>')
a(f'<text x="{X(7)}" y="{Y(3.5)+16}" font-size="12" text-anchor="middle" fill="#555">4,00 × 7,00 = 28,00 m²</text>')
label(4.25,1.3,"BANHEIRO","4,50 m²","1,50 × 3,00")
a(f'<text x="{X(4.25)}" y="{Y(3.6)}" font-size="10" text-anchor="middle" fill="#555">circulação</text>')
label(1.75,1.0,"QUARTO 1","14,00 m²","3,50 × 4,00")
label(2.5,5.3,"QUARTO 2","15,00 m²","5,00 × 3,00")
# cotas
def dimh(x1,x2,y,txt,off):
    yy=Y(y)+off
    a(f'<line x1="{X(x1)}" y1="{yy}" x2="{X(x2)}" y2="{yy}" stroke="#000" stroke-width="1"/>')
    for x in (x1,x2):
        a(f'<line x1="{X(x)}" y1="{yy-6}" x2="{X(x)}" y2="{yy+6}" stroke="#000"/>')
        a(f'<line x1="{X(x)-5}" y1="{yy+5}" x2="{X(x)+5}" y2="{yy-5}" stroke="#000" stroke-width="1.6"/>')
    a(f'<text x="{(X(x1)+X(x2))/2}" y="{yy-5}" font-size="13" text-anchor="middle">{txt}</text>')
def dimv(y1,y2,x,txt,off):
    xx=X(x)+off
    a(f'<line x1="{xx}" y1="{Y(y1)}" x2="{xx}" y2="{Y(y2)}" stroke="#000" stroke-width="1"/>')
    for y in (y1,y2):
        a(f'<line x1="{xx-6}" y1="{Y(y)}" x2="{xx+6}" y2="{Y(y)}" stroke="#000"/>')
        a(f'<line x1="{xx-5}" y1="{Y(y)+5}" x2="{xx+5}" y2="{Y(y)-5}" stroke="#000" stroke-width="1.6"/>')
    my=(Y(y1)+Y(y2))/2
    a(f'<text transform="translate({xx-6},{my}) rotate(-90)" font-size="13" text-anchor="middle">{txt}</text>')
# lado bíblia (fundos): 3,50 + 1,50 + 4,00
dimh(0,3.5,0,"3,50",-30); dimh(3.5,5,0,"1,50",-30); dimh(5,9,0,"4,00",-30)
# frente: 5,00 + 4,00 ; total 9,00
dimh(0,5,7,"5,00",30); dimh(5,9,7,"4,00",30); dimh(0,9,7,"9,00",55)
# lado grupo: 4,00 + 3,00
dimv(0,4,0,"4,00",-30); dimv(4,7,0,"3,00",-30)
# lado sistema: 7,00
dimv(0,7,9,"7,00",42)
# legenda
ly=OY+p(7)+125
a(f'<line x1="{OX}" y1="{ly}" x2="{OX+30}" y2="{ly}" stroke="#222" stroke-width="8"/><text x="{OX+38}" y="{ly+5}" font-size="12">parede</text>')
a(f'<line x1="{OX+110}" y1="{ly-4}" x2="{OX+140}" y2="{ly-4}" stroke="#1f6fb2" stroke-width="1.6"/><line x1="{OX+110}" y1="{ly}" x2="{OX+140}" y2="{ly}" stroke="#1f6fb2" stroke-width="1.6"/><line x1="{OX+110}" y1="{ly+4}" x2="{OX+140}" y2="{ly+4}" stroke="#1f6fb2" stroke-width="1.6"/><text x="{OX+148}" y="{ly+5}" font-size="12">janela</text>')
a(f'<path d="M{OX+220},{ly+8} L{OX+220},{ly-14} A22,22 0 0 1 {OX+242},{ly+8}" fill="none" stroke="#c0392b" stroke-width="1.6"/><text x="{OX+250}" y="{ly+5}" font-size="12">porta</text>')
a(f'<line x1="{OX+310}" y1="{ly}" x2="{OX+345}" y2="{ly}" stroke="#999" stroke-dasharray="8 6"/><text x="{OX+352}" y="{ly+5}" font-size="12">divisa do terreno (afastamentos não informados no croqui)</text>')
a('</svg>')
import os; open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'planta.svg'),'w').write("\n".join(o))
