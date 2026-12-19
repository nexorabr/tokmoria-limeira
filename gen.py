# gera site e posts (azulejos em SVG)
import urllib.parse as u
T="#10265C";C="#1F4BA8";E="#F5F4EE";V="#C8202C"
def svg(b):
    return 'url("data:image/svg+xml,'+u.quote(f"<svg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 100 100' preserveAspectRatio='none'><rect width='100' height='100' fill='{E}'/>{b}</svg>")+'")'
def four(s): return "".join(f"<g transform='rotate({a} 50 50)'>{s}</g>" for a in (0,90,180,270))
A={ # estrela, leque, trigo, losango
'a1':svg(four(f"<path d='M0 0H40A40 40 0 0 1 0 40Z' fill='{C}'/><path d='M50 50C38 34 42 18 50 8C58 18 62 34 50 50Z' fill='{T}'/>")+f"<circle cx='50' cy='50' r='8' fill='{V}'/>"),
'a2':svg(four(f"<path d='M0 0H50C50 28 28 50 0 50Z' fill='{C}'/><path d='M0 0H30C30 17 17 30 0 30Z' fill='{E}'/><path d='M0 0H14C14 8 8 14 0 14Z' fill='{T}'/>")+f"<path d='M50 34L66 50L50 66L34 50Z' fill='{T}'/>"),
'a3':svg(f"<path d='M0 100A100 100 0 0 1 100 0V100Z' fill='{C}'/><path d='M34 100A66 66 0 0 1 100 34V100Z' fill='{E}'/><path d='M62 100A38 38 0 0 1 100 62V100Z' fill='{T}'/>"),
'a4':svg(f"<path d='M50 6L94 50L50 94L6 50Z' fill='none' stroke='{C}' stroke-width='5'/><path d='M50 92V20' stroke='{T}' stroke-width='3'/>"+"".join(f"<ellipse cx='{50+s*9}' cy='{y}' rx='5' ry='11' transform='rotate({s*38} {50+s*9} {y})' fill='{T}'/>" for y in (34,50,66) for s in (-1,1))+f"<ellipse cx='50' cy='20' rx='5' ry='11' fill='{T}'/>"),
}
VARS="".join(f".{k}{{background:{v} center/100% 100%}}" for k,v in A.items())
FONTS='<link href="https://fonts.googleapis.com/css2?family=Sansita:wght@700;800;900&family=Commissioner:wght@400;500;700&display=swap" rel="stylesheet">'
