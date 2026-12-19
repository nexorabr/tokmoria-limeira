from gen import *
CSS=f'''<!doctype html><meta charset="utf-8">{FONTS}<style>*{{box-sizing:border-box;margin:0;padding:0}}body{{width:1080px;font-family:Commissioner,sans-serif;color:{T}}}{VARS}
.slide{{width:1080px;height:1350px;position:relative;overflow:hidden;background:#D5D3C9;padding:10px;display:grid;gap:10px;grid-template-columns:repeat(4,1fr)}}
.slide>*{{min-width:0;min-height:0}}h1,h2{{font-family:Sansita;font-weight:900;line-height:.98}}
.bx{{grid-column:span 4;display:flex;flex-direction:column;justify-content:center;gap:26px;padding:0 70px;background:#fff}}
.esc{{background:{T};color:{E}}}.verm{{background:{V};color:#fff}}
h1{{font-size:120px}}h2{{font-size:96px}}p{{font-size:40px;line-height:1.35}}
.ft{{grid-column:span 4;width:100%;height:100%;object-fit:cover}}
.n{{position:absolute;right:10px;bottom:10px;background:{V};color:#fff;font:700 28px Commissioner;padding:14px 22px}}</style>'''
def img(n,extra=""): return f'<img class="ft" style="{extra}" src="../site-v3/img/{n}.jpg">'
def az(*k): return "".join(f'<div class="{x}"></div>' for x in k)
def s(rows,body,i=None):
    return f'<section class="slide" style="grid-template-rows:{rows}">{body}'+(f'<span class="n">{i}/7</span>' if i else "")+'</section>'
def bx(t,p="",c="",h="h2"): return f'<div class="bx {c}"><{h}>{t}</{h}>'+(f"<p>{p}</p>" if p else "")+'</div>'
R=az('a1','a3','a2','a4')
car=[
 s("520px 1fr",bx("4 delícias pra levar pra casa hoje","Tok Moriá, Padaria e Confeitaria","esc","h1")+img("paes"),1),
 s("1fr 350px",img("tranca")+bx("Trança recheada","Gergelim por cima, recheio de ponta a ponta."),2),
 s("330px 1fr",bx("Pão com gergelim","Dourado por fora, macio por dentro.","esc")+img("paes","object-position:50% 80%"),3),
 s("1fr 350px",img("panetones")+bx("Panetone recheado","Pra ceia ou pra dar de presente.","verm"),4),
 s("330px 1fr",bx("Doces na lata","Chocolate e laço vermelho: presente pronto.")+img("lata"),5),
 s("260px 1fr 400px",R+img("mesa")+bx("Qual vai primeiro?","Marca quem toma café com você.","esc"),6),
 s("260px 1fr 260px",R+'<div class="bx esc" style="text-align:center;align-items:center"><p>Comenta</p><h1 style="font-size:250px;color:'+V+'">PÃO</h1><p>que a gente te chama.<br>Salva pra não perder.</p></div>'+az('a3','a1','a4','a2'),7),
]
open("../posts-v3/carrossel.html","w").write(CSS+"".join(car))
av=[
 s("260px 1fr 330px",az('a2','a2','a2','a2')+img("tranca","object-position:50% 60%")+bx("Cortou, apareceu o recheio","Peça a trança pelo WhatsApp.","esc")),
 '<section class="slide" style="grid-template-rows:repeat(5,1fr);">'+az('a1','a3','a1','a3')+'<div class="bx verm" style="grid-row:span 3;text-align:center;align-items:center"><h1 style="font-size:150px">Passou na padaria?</h1><p>R. Dário Roland, 506<br>Parque Novo Mundo, Limeira</p></div>'+az('a4','a2','a4','a2')+'</section>',
]
open("../posts-v3/avulsos.html","w").write(CSS+"".join(av))
