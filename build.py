import sys,urllib.parse as u
from gen import *
def wa(m): return "https://wa.me/5519987003533?text="+u.quote(m)
ped=wa("Oi! Vi o site de vocês e queria fazer um pedido.")
def item(img,alt,nome,txt,msg,deco,flip):
    return f'''<article class="linha{' inv' if flip else ''}"><div class="foto"><img src="img/{img}.jpg" alt="{alt}" loading="lazy"></div><div class="ficha"><h3>{nome}</h3><p>{txt}</p><a class="btn" href="{wa(msg)}">{'Pedir no WhatsApp'}</a></div><div class="az {deco}" aria-hidden="true"></div></article>'''
html=f'''<!doctype html><html lang="pt-BR"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><meta name="robots" content="noindex"><title>Tok Moriá, Padaria e Confeitaria em Limeira</title>{FONTS}<style>
*{{box-sizing:border-box;margin:0;padding:0}}html,body{{overflow-x:clip}}img{{display:block;max-width:100%;height:auto}}
body{{background:{E};color:{T};font:400 17px/1.55 Commissioner,sans-serif}}{VARS}
h1,h2,h3{{font-family:Sansita,serif;line-height:1}}
.g{{display:grid;gap:6px;background:#D5D3C9;padding:6px}}
.g>*{{min-width:0}}
.btn{{display:inline-block;background:{V};color:#fff;text-decoration:none;font-weight:700;padding:15px 24px}}
.hero{{grid-template-columns:repeat(6,1fr);grid-auto-rows:calc((100vw - 42px)/6);max-width:1400px;margin:auto}}
.hero .nome{{grid-column:span 3;grid-row:span 2;background:{T};color:{E};display:flex;flex-direction:column;justify-content:center;padding:4%}}
.nome h1{{font-size:min(9.4vw,132px);color:{V};background:none;font-weight:900;line-height:.9}}
.nome span{{font-family:Sansita;font-size:min(2.9vw,40px);margin-top:12px}}
.hero .f1{{grid-column:span 2;grid-row:span 3}}.f1 img,.f2 img{{width:100%;height:100%;object-fit:cover}}
.hero .m{{display:none}}.hero .chama{{grid-column:span 6;background:#fff;display:flex;align-items:center;justify-content:space-between;gap:20px;padding:0 4%}}
.chama p{{font-size:clamp(14px,1.5vw,21px)}}
.titulo{{max-width:1100px;margin:auto;padding:90px 24px 34px}}h2{{font-size:clamp(38px,6vw,76px);font-weight:800}}
.linha{{display:grid;grid-template-columns:5fr 4fr 1.4fr;gap:6px;background:#D5D3C9;padding:6px 6px 0;max-width:1100px;margin:auto}}
.linha>*{{min-width:0}}.linha img{{width:100%;aspect-ratio:1/1;object-fit:cover}}
.ficha{{background:#fff;padding:9%;display:flex;flex-direction:column;justify-content:center;align-items:flex-start;gap:16px}}.ficha h3{{font-size:clamp(34px,4vw,52px)}}
.inv .ficha{{background:{T};color:{E};order:-1}}
.barra{{grid-template-columns:repeat(8,1fr);margin-top:90px}}.barra i{{aspect-ratio:1}}
.mesa{{position:relative}}.mesa img{{width:100%}}
.casa{{grid-template-columns:3fr 2fr;max-width:1100px;margin:auto}}.casa img{{width:100%;height:100%;object-fit:cover;min-height:320px}}
.casa div{{background:{T};color:{E};padding:12%;display:flex;flex-direction:column;justify-content:center;align-items:flex-start;gap:18px}}
footer{{text-align:center;padding:40px 20px;font-size:14px}}footer a{{color:{T}}}
.fixo{{display:none}}
@media(max-width:760px){{
.hero{{grid-template-columns:repeat(4,1fr);grid-auto-rows:calc((100vw - 30px)/4)}}
.hero .nome{{grid-column:span 4;grid-row:span 2;padding:7%}}.nome h1{{font-size:19vw}}.nome span{{font-size:6.2vw}}
.hero .f1{{grid-column:span 3;grid-row:span 3}}.hero .m{{display:block}}
.hero .chama{{grid-column:span 4;grid-row:span 2;flex-direction:column;justify-content:center;align-items:flex-start;padding:0 7%;gap:14px}}.chama p{{font-size:17px}}
.linha{{grid-template-columns:1fr}}.linha .az{{display:none}}.inv .ficha{{order:0}}.ficha{{padding:28px 24px 34px}}
.barra{{grid-template-columns:repeat(4,1fr);margin-top:60px}}.barra i:nth-child(n+5){{display:none}}
.casa{{grid-template-columns:1fr}}body{{padding-bottom:76px}}
.fixo{{display:block;position:fixed;left:12px;right:12px;bottom:12px;text-align:center;transform:translateY(160%);transition:transform .25s;z-index:5}}.fixo.on{{transform:none}}}}
@media(prefers-reduced-motion:reduce){{*{{transition:none!important}}}}
</style></head><body>
<header class="g hero"><div class="nome"><h1>TOK MORIÁ</h1><span>Padaria e Confeitaria</span></div>
<div class="f1"><img src="img/paes.jpg" alt="Pães dourados com gergelim"></div><div class="a1"></div>
<div class="a3"></div><div class="a2"></div><div class="a4"></div><div class="a3"></div><div class="a1"></div><div class="a2 m"></div>
<div class="chama"><p>Pão dourado, trança recheada, panetone e doce de chocolate, no Parque Novo Mundo, em Limeira.</p><a class="btn" href="{ped}">Fazer pedido</a></div></header>
<div class="titulo"><h2>Do balcão pra sua mesa</h2></div>
{item("paes","Pães com gergelim","Pão com gergelim","Casquinha brilhante e miolo macio. Pro café ou pro lanche.","Oi! Quero pedir o pão com gergelim. Tem hoje?","a2",False)}
{item("tranca","Trança recheada cortada","Trança recheada","Massa trançada, gergelim por cima e recheio de ponta a ponta. Pergunte os sabores.","Oi! Quero a trança recheada. Quais recheios tem?","a3",True)}
{item("panetones","Panetones recheados","Panetones","Recheados e com cobertura, pra ceia ou pra presentear.","Oi! Quero saber dos panetones de vocês.","a1",False)}
{item("lata","Lata de doces de chocolate","Doces na lata","Cobertos de chocolate, com laço vermelho. Presente pronto.","Oi! Quero a lata de doces de chocolate.","a4",True)}
<div class="g barra" aria-hidden="true">{'<i class="a1"></i><i class="a3"></i>'*4}</div>
<div class="titulo"><h2>Um café com calma</h2></div>
<div class="g mesa"><img src="img/mesa.jpg" alt="Pães e café na mesa de azulejo" loading="lazy"></div>
<div class="titulo"><h2>Passa aqui</h2></div>
<div class="g casa"><img src="img/fachada.jpg" alt="Fachada da Tok Moriá" loading="lazy"><div><h3 style="font-size:38px">R. Dário Roland, 506</h3><p>Conj. Res. Parque Novo Mundo<br>Limeira, SP</p><a class="btn" href="{ped}">Chamar no WhatsApp</a></div></div>
<footer>Instagram <a href="https://www.instagram.com/padariatokmoria">@padariatokmoria</a></footer>
<a class="btn fixo" href="{ped}">Pedir no WhatsApp</a>
<script>addEventListener('scroll',()=>document.querySelector('.fixo').classList.toggle('on',scrollY>600),{{passive:true}})</script></body></html>'''
open("index.html","w").write(html)
