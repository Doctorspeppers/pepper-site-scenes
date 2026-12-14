"""Reels História v2 (HIS 01-04), formato aprovado + pouco texto na tela.

Estratégia 2026-12-14: dublagem reservada a frentes com chance fora do
Brasil, especialmente História. Texto queimado longo vira ruído para o
público da dublagem, então as cenas v2 mantêm só título curto, nomes,
datas, rótulos curtos e crédito de foto. Explicação vai na voz e na
legenda karaokê. Cenas v2 em scenes/<slug>-v2/, renders em
renders/<slug>-v2/, originais intactos.
"""
import subprocess, sys, os, textwrap, shutil, re
from PIL import Image, ImageDraw, ImageFont
sys.path.insert(0, os.path.dirname(__file__))
from legendas_reels import gerar_ass

BASE = os.path.expanduser("~/workspace/serie-arquiteturas")
OUT = f"{BASE}/reels-teste"
VOZ = "avocado_v2:vdc_3756_pt_br_b85d2e43"
B = "/usr/share/fonts/truetype/noto/NotoSans-Bold.ttf"
R = "/usr/share/fonts/truetype/noto/NotoSans-Regular.ttf"
GANCHO, VINHETA = 3.6, 1.0
FUNDO = (30, 21, 12); DOURO = (227, 179, 65); CREME = (250, 243, 230)
SEPIA_TXT = (216, 178, 128)

# Substituições de texto visível nas cenas: frases explicativas viram
# datas, nomes ou rótulos de poucas palavras. Créditos de foto intactos.
TROCAS = {
 "armazém, moinho e cartões perfurados": "1843",
 "armazém: a memória": "armazém",
 "moinho: o processamento": "moinho",
 "cartões: o programa": "cartões",
 "Trocar os cartões trocava o comportamento": "1843",
 "o algoritmo dos números de Bernoulli": "Bernoulli · 1843",
 "ler variáveis": "ler",
 "multiplicar e somar": "calcular",
 "guardar o resultado": "guardar",
 "repetir o ciclo (laço)": "repetir",
 "Linha a linha: entrada, operação, saída": "Nota G",
 "Laços e reuso, em 1843": "1843",
 "símbolos além dos números": "1843",
 "notas musicais": "música",
 "a mesma máquina, as mesmas regras": "máquina",
 "“A máquina tece padrões algébricos”": "Ada Lovelace · 1843",
 "Computar é manipular símbolos segundo regras": "símbolos e regras",
 "um século de silêncio": "1843–1980",
 "morte de Ada": "Ada",
 "linguagem Ada": "Ada",
 "O software nasceu como texto, antes da máquina": "1843",
 "uma fita, uma cabeça, uma regra por vez": "1936",
 "estado: q1": "q1",
 "Ler, escrever, andar, trocar de estado": "1936",
 "A máquina universal simula qualquer outra": "máquina universal",
 "mecanizar a quebra do código": "Bletchley Park",
 "rotores da Enigma": "Enigma",
 "chave nova todo dia": "chave diária",
 "a Bombe testa candidatas": "Bombe",
 "contradições eliminam milhões": "contradição",
 "Não adivinhar: eliminar o impossível": "Bombe",
 "O segredo guardado até os anos 1970": "1970",
 "o jogo da imitação": "1950",
 "humano escondido": "humano",
 "máquina escondida": "máquina",
 "“Máquinas podem pensar?” vira um critério observável": "1950",
 "Conversar bem não resolve o entendimento": "1950",
 "celebrado em segredo, punido em público": "1936–2013",
 "1936: a máquina universal": "1936",
 "1952: a condenação": "1952",
 "2013: o perdão real": "2013",
 "O rosto na nota de cinquenta libras, desde 2021": "£50 · 2021",
 "18 mil válvulas, uma sala inteira": "1946",
 "5 mil somas por segundo": "5.000 somas/s",
 "Mil vezes mais rápido que o eletromecânico": "1946",
 "sem linguagem, sem manual": "1946",
 "Um programa novo: dias de fiação e depuração": "cabos e chaves",
 "Inventaram o ofício enquanto o exerciam": "1946",
 "nomear é reparar": "1946",
 "Matemáticas que inventaram programar": "1946",
 "Não eram modelos na foto": "programadoras",
 "quem aparece na foto": "1946–hoje",
 "a inauguração": "ENIAC",
 "história contada": "hoje",
 "Memória técnica também se constrói": "1997",
 "grande, quente e frágil": "válvulas",
 "válvula: filamento aquecido": "válvula",
 "queima e consome demais": "calor",
 "germânio: sinal fraco comanda o forte": "germânio",
 "sem vácuo, sem aquecimento": "transistor",
 "O interruptor precisava encolher": "1947",
 "Amplificar sem lâmpada": "transistor",
 "dezembro de 1947, Bell Labs": "Bell Labs · 1947",
 "1947: contato pontual": "1947",
 "1948: transistor de junção": "1948",
 "1956: o Nobel dos três": "Nobel · 1956",
 "Quem senta na cadeira da foto": "1948",
 "os oito traidores": "1957",
 "Sair para fundar outra virou cultura": "Fairchild · 1957",
 "Um vale de ameixas virou o Vale do Silício": "Vale do Silício",
 "Shockley, 1956": "Shockley",
 "Fairchild, 1957": "Fairchild",
 "Intel, 1968": "Intel",
 "a lei de Moore": "Moore",
 "De 2.300 a mais de dez bilhões por chip": "2.300 → 10 bilhões",
 "A mesma máquina de Turing, agora no bolso": "hoje",
}

POSTS = {
 1: dict(slug="his01-ada-lovelace", titulo=["Ada Lovelace"],
   gancho="Um programa para uma máquina que nunca existiu?",
   gancho_clip=("02-a-nota-g.mp4", 8.0), destino_clip=("02-a-nota-g.mp4", 14.0),
   novos={
    "destino": ("O destino: em 1843, Ada Lovelace publica o primeiro "
                "programa, para uma máquina que nunca foi construída.", None),
    "parte1": ("Em 1843, Ada Lovelace traduz a descrição da Máquina "
               "Analítica de Charles Babbage e acrescenta notas três "
               "vezes maiores que o texto. A máquina tinha armazém para "
               "números, moinho para calcular e cartões perfurados para "
               "comandar. Trocar os cartões trocava o comportamento. "
               "Salva pra rever: é nessas notas que nasce o software.",
               None)}),
 2: dict(slug="his02-turing", titulo=["Alan Turing"],
   gancho="Uma fita infinita pode computar tudo?",
   gancho_clip=("01-a-maquina-de-turing.mp4", 9.0),
   destino_clip=("01-a-maquina-de-turing.mp4", 16.0),
   novos={
    "destino": ("O destino: em 1936, Alan Turing define o que é "
                "computar, com uma máquina imaginária de fita e regras.",
                None),
    "parte1": ("A máquina de Turing é mínima: uma fita em casas, uma "
               "cabeça que lê e escreve um símbolo por vez, e uma tabela "
               "de regras. Mesmo assim, computa tudo o que qualquer "
               "computador computa. A máquina universal recebe a "
               "descrição de outra máquina na fita e a simula. Salva pra "
               "rever: instruções e dados são a mesma substância.", None)}),
 3: dict(slug="his03-eniac", titulo=["ENIAC · 1946"],
   gancho="Quem programou o primeiro computador eletrônico?",
   gancho_clip=("01-a-maquina-de-30-toneladas.mp4", 6.0),
   destino_clip=("03-as-seis-programadoras.mp4", 8.0),
   novos={
    "destino": ("O destino: em 1946, seis matemáticas programam o "
                "ENIAC, o computador eletrônico de trinta toneladas.",
                "O destino: em 1946, seis matemáticas programam o "
                "eníac, o computador eletrônico de trinta toneladas."),
    "parte1": ("O ENIAC, computador eletrônico de 1946, nasceu para "
               "calcular tabelas de trajetória da artilharia. Eram trinta "
               "toneladas, dezoito mil válvulas e cinco mil somas por "
               "segundo. Ocupava uma sala inteira de painéis, cabos e "
               "chaves. Salva pra rever: quando foi apresentado, a "
               "guerra já tinha acabado.",
               "O eníac, computador eletrônico de 1946, nasceu para "
               "calcular tabelas de trajetória da artilharia. Eram trinta "
               "toneladas, dezoito mil válvulas e cinco mil somas por "
               "segundo. Ocupava uma sala inteira de painéis, cabos e "
               "chaves. Salva pra rever: quando foi apresentado, a "
               "guerra já tinha acabado.")}),
 4: dict(slug="his04-transistor", titulo=["O transistor"],
   gancho="Como um cristal encolheu o computador ao bolso?",
   gancho_clip=("04-a-escala.mp4", 8.0), destino_clip=("04-a-escala.mp4", 14.0),
   novos={
    "destino": ("O destino: um cristal de 1947 aposenta a válvula e "
                "encolhe o computador até caber no bolso.", None),
    "parte1": ("A válvula era um tubo de vidro com filamento aquecido: "
               "grande, quente, frágil e faminta por energia. Dezoito "
               "mil delas faziam o ENIAC falhar com frequência. Para a "
               "computação crescer, o interruptor precisava encolher. "
               "Salva pra rever: a resposta estava nos semicondutores.",
               "A válvula era um tubo de vidro com filamento aquecido: "
               "grande, quente, frágil e faminta por energia. Dezoito "
               "mil delas faziam o eníac falhar com frequência. Para a "
               "computação crescer, o interruptor precisava encolher. "
               "Salva pra rever: a resposta estava nos semicondutores.")}),
}

def dur(p):
    return float(subprocess.check_output(
        ["ffprobe", "-v", "error", "-show_entries", "format=duration",
         "-of", "csv=p=0", p]))

def gerar_cenas_v2(n, cfg):
    origem = f"{BASE}/scenes/{cfg['slug']}"
    destino = f"{BASE}/scenes/{cfg['slug']}-v2"
    os.makedirs(destino, exist_ok=True)
    for nome in sorted(os.listdir(origem)):
        if not nome.endswith(".py") or nome.startswith("00-"):
            continue
        codigo = open(f"{origem}/{nome}").read()
        for antes, depois in TROCAS.items():
            codigo = codigo.replace(f'"{antes}"', f'"{depois}"')
            codigo = codigo.replace(f"'{antes}'", f"'{depois}'")
        open(f"{destino}/{nome}", "w").write(codigo)
    print(f"his{n:02d}: cenas v2 em {destino}")

def renderizar(n, cfg):
    pasta_cenas = f"{BASE}/scenes/{cfg['slug']}-v2"
    pasta_renders = f"{BASE}/renders/{cfg['slug']}-v2"
    os.makedirs(pasta_renders, exist_ok=True)
    for nome in sorted(os.listdir(pasta_cenas)):
        if not nome.endswith(".py"):
            continue
        saida = f"{pasta_renders}/{nome[:-3]}.mp4"
        if os.path.exists(saida) and os.path.getsize(saida) > 10000:
            print("já existe", saida); continue
        codigo = open(f"{pasta_cenas}/{nome}").read()
        cls = re.findall(r"class (\w+)\(Scene\)", codigo)[-1]
        tmp = f"/tmp/manim-his{n}-{nome[:-3]}"
        r = subprocess.run(
            [os.path.expanduser("~/workspace/.venv-manim/bin/manim"), "render",
             "-qh", "--format=mp4", "--media_dir", tmp,
             f"{pasta_cenas}/{nome}", cls],
            capture_output=True, text=True)
        if r.returncode:
            print((r.stdout + r.stderr)[-2000:])
            raise SystemExit(f"render falhou {nome}")
        gerados = []
        for raiz, _, arquivos in os.walk(tmp):
            gerados += [os.path.join(raiz, a) for a in arquivos
                        if a.endswith(".mp4") and "partial" not in raiz]
        assert gerados, nome
        shutil.copy(max(gerados, key=os.path.getsize), saida)
        print(f"render his{n:02d} {nome}: {dur(saida):.1f}s")

def gerar_tts(n, cfg):
    pasta = f"{BASE}/narracao/his{n:02d}"
    for nome, (leg, tts) in cfg["novos"].items():
        open(f"{pasta}/{nome}-v2.txt", "w").write(leg + "\n")
        open(f"{pasta}/{nome}-v2-tts.txt", "w").write((tts or leg) + "\n")
        mp3 = f"{pasta}/{nome}-v2.mp3"
        if not os.path.exists(mp3):
            subprocess.run(["/opt/hatch/bin/tts", "speak", "--voice", VOZ,
                            "--language", "pt_BR", "--text", tts or leg,
                            "--output", mp3], check=True, capture_output=True)
        print(f"his{n:02d} {nome}-v2: {dur(mp3):.1f}s")
    linhas = [f"# Roteiro v2 — História {n} (sem ponte, destino cedo, pouco texto na tela)\n",
              f"GANCHO: {cfg['gancho']}"]
    for nome in ["destino", "parte1", "parte2", "parte3", "parte4"]:
        txt = cfg["novos"][nome][0] if nome in cfg["novos"] else \
            open(f"{pasta}/{nome}.txt").read().strip()
        linhas.append(f"\n{nome.upper()}: {txt}")
    open(f"{pasta}/roteiro-v2.txt", "w").write("\n".join(linhas) + "\n")

def fundo():
    img = Image.new("RGB", (1080, 1920), FUNDO)
    d = ImageDraw.Draw(img, "RGBA")
    for y in range(1920):
        t = y / 1920
        d.line([(0, y), (1080, y)],
               fill=(int(30 + 14 * t), int(21 + 9 * t), int(12 + 5 * t)))
    import random; random.seed(11)
    pts = [(random.randint(40, 1040), random.randint(40, 1880)) for _ in range(40)]
    for i, p in enumerate(pts):
        for q in pts[i + 1:]:
            if abs(p[0] - q[0]) < 260 and abs(p[1] - q[1]) < 260:
                d.line([p, q], fill=(227, 179, 65, 30), width=1)
        d.ellipse([p[0] - 3, p[1] - 3, p[0] + 3, p[1] + 3], fill=(227, 179, 65, 80))
    return img, d

def centro(d, texto, y, fonte, cor):
    w = d.textlength(texto, font=fonte)
    assert w <= 1000, texto
    d.text(((1080 - w) / 2, y), texto, font=fonte, fill=cor)

def montar(n, cfg):
    tmp = f"/tmp/reel-his-v2-{n}"; os.makedirs(tmp, exist_ok=True)
    d = f"{BASE}/renders/{cfg['slug']}-v2"
    arquivos = sorted(f for f in os.listdir(d) if f.endswith(".mp4"))
    assert len(arquivos) == 4, arquivos
    aud_dest = dur(f"{BASE}/narracao/his{n:02d}/destino-v2.mp3")
    slots = [aud_dest + 1.1] + [dur(f"{d}/{a}") for a in arquivos]
    segs = ["destino", "parte1", "parte2", "parte3", "parte4"]
    def narracao(seg):
        if seg in cfg["novos"]:
            return (f"{BASE}/narracao/his{n:02d}/{seg}-v2.mp3", cfg["novos"][seg][0])
        return (f"{BASE}/narracao/his{n:02d}/{seg}.mp3",
                open(f"{BASE}/narracao/his{n:02d}/{seg}.txt").read().strip())
    img, dr = fundo()
    centro(dr, f"QUEM CONSTRUIU ISTO  ·  HISTÓRIA {n}", 130,
           ImageFont.truetype(B, 34), DOURO)
    linhas = textwrap.wrap(cfg["gancho"], 22)
    fonte, passo, y0 = (78, 92, 185) if len(linhas) <= 2 else (64, 76, 172)
    for j, l in enumerate(linhas):
        centro(dr, l, y0 + j * passo, ImageFont.truetype(B, fonte), DOURO)
    dr.rounded_rectangle([6, 456, 1074, 1116], 18, outline=DOURO, width=3)
    centro(dr, "pepper.dev.br", 1490, ImageFont.truetype(R, 34), SEPIA_TXT)
    img.save(f"{tmp}/overlay-gancho.png")
    for i in range(-1, 4):
        img, dr = fundo()
        centro(dr, f"QUEM CONSTRUIU ISTO  ·  HISTÓRIA {n}", 150,
               ImageFont.truetype(B, 34), DOURO)
        centro(dr, cfg["titulo"][0], 235, ImageFont.truetype(B, 72), CREME)
        dr.rounded_rectangle([440, 345, 640, 353], 4, fill=DOURO)
        rot = "O destino" if i < 0 else f"Parte {i + 1} de 4"
        centro(dr, rot, 1345, ImageFont.truetype(B, 44), CREME)
        x0, gap, y = 90, 12, 1435
        seg_w = (900 - 3 * gap) / 4
        for k in range(4):
            cor = DOURO if k == i else SEPIA_TXT if k < i else (96, 78, 58)
            dr.rounded_rectangle([x0 + k * (seg_w + gap), y,
                                  x0 + k * (seg_w + gap) + seg_w, y + 14], 7, fill=cor)
        centro(dr, "pepper.dev.br", 1490, ImageFont.truetype(R, 34), SEPIA_TXT)
        dr.rounded_rectangle([6, 456, 1074, 1116], 18, outline=DOURO, width=3)
        img.save(f"{tmp}/overlay-{i + 1}.png")
    tempos, eventos, off, marcos = [], [], GANCHO + VINHETA, {}
    for seg, slot in zip(segs, slots):
        mp3, txt = narracao(seg); aud = dur(mp3)
        tempo = max(1.0, aud / (slot - 0.4))
        assert tempo <= 1.12, f"his{n} {seg} {aud:.1f}/{slot:.1f}"
        tempos.append(tempo)
        marcos[seg] = (off, off + 0.3, off + 0.3 + aud / tempo)
        gerar_ass([txt], aud / tempo, off + 0.3, f"{tmp}/seg.ass")
        eventos += [l for l in open(f"{tmp}/seg.ass") if l.startswith("Dialogue")]
        off += slot
    cab = open(f"{tmp}/seg.ass").read().split("[Events]")[0]
    cab = cab.replace(",430,1", ",620,1").replace("&H0000FFFF", "&H0041B3E3")
    ass = f"{OUT}/his{n:02d}-reel-v2.ass"
    open(ass, "w").write(cab + "[Events]\nFormat: Layer, Start, End, Style, Name, "
                         "MarginL, MarginR, MarginV, Effect, Text\n" + "".join(eventos))
    clip, clip_ini = cfg["gancho_clip"]; dclip, dclip_ini = cfg["destino_clip"]
    inputs = ["-i", f"{d}/{clip}", "-i", f"{OUT}/vinheta-reels-9x16.mp4",
              "-i", f"{d}/{dclip}"]
    for a in arquivos:
        inputs += ["-i", f"{d}/{a}"]
    inputs += ["-i", f"{BASE}/narracao/his{n:02d}/gancho.mp3"]
    for seg in segs:
        inputs += ["-i", narracao(seg)[0]]
    inputs += ["-loop", "1", "-i", f"{tmp}/overlay-gancho.png"]
    for i in range(5):
        inputs += ["-loop", "1", "-i", f"{tmp}/overlay-{i}.png"]
    i_gancho_aud, i_narr = 7, 8
    i_ov = i_narr + 5
    fc = [f"[0:v]trim=start={clip_ini}:end={clip_ini + GANCHO},setpts=PTS-STARTPTS,scale=1152:648,fps=30[gclip]",
          f"[{i_ov}:v]trim=0:{GANCHO},setpts=PTS-STARTPTS,fps=30[gov]",
          "[gov][gclip]overlay=-36:462[gancho]",
          f"[1:v]trim=start=1.6:end={1.6 + VINHETA},setpts=PTS-STARTPTS,fps=30[vinh]",
          f"[2:v]trim=start={dclip_ini}:end={dclip_ini + slots[0]},setpts=PTS-STARTPTS,scale=1152:648,fps=30[vid0]",
          f"[{i_ov + 1}:v]trim=0:{slots[0]},setpts=PTS-STARTPTS,fps=30[ov0]",
          "[ov0][vid0]overlay=-36:462[seg0]"]
    for i, slot in enumerate(slots[1:], start=1):
        fc.append(f"[{2 + i}:v]trim=start=0:end={slot},setpts=PTS-STARTPTS,scale=1152:648,fps=30[vid{i}]")
        fc.append(f"[{i_ov + 1 + i}:v]trim=0:{slot},setpts=PTS-STARTPTS,fps=30[ov{i}]")
        fc.append(f"[ov{i}][vid{i}]overlay=-36:462[seg{i}]")
    fc.append("".join(f"[seg{i}]" for i in range(5)) + "concat=n=5:v=1:a=0[main]")
    fc.append(f"[gancho][vinh][main]concat=n=3:v=1:a=0,ass={ass}[vout]")
    aud_g = dur(f"{BASE}/narracao/his{n:02d}/gancho.mp3")
    tempo_g = max(1.1, aud_g / (GANCHO - 0.15))
    fc.append(f"[{i_gancho_aud}:a]atempo={tempo_g:.3f},apad,atrim=0:{GANCHO},aresample=48000[agancho]")
    fc.append(f"anullsrc=r=48000:cl=stereo,atrim=0:{VINHETA}[asil]")
    for i, (slot, tempo) in enumerate(zip(slots, tempos)):
        fc.append(f"[{i_narr + i}:a]atempo={tempo:.3f},apad,atrim=0:{slot},aresample=48000[a{i}]")
    fc.append("[agancho][asil]" + "".join(f"[a{i}]" for i in range(5)) + "concat=n=7:v=0:a=1[aout]")
    saida = f"{OUT}/his{n:02d}-reel-v2.mp4"
    cmd = ["ffmpeg", "-y", *inputs, "-filter_complex", ";".join(fc),
           "-map", "[vout]", "-map", "[aout]", "-c:v", "libx264", "-preset", "veryfast",
           "-crf", "19", "-pix_fmt", "yuv420p", "-profile:v", "high", "-r", "30",
           "-c:a", "aac", "-b:a", "160k", "-ar", "48000",
           "-movflags", "+faststart", saida]
    r = subprocess.run(cmd, capture_output=True, text=True)
    if r.returncode:
        print(r.stderr[-3000:]); raise SystemExit(f"ffmpeg his{n:02d} falhou")
    print(f"his{n:02d} v2: {dur(saida):.1f}s atempos {[round(x,3) for x in tempos]} -> {saida}")
    for seg, (ini, a, b) in marcos.items():
        print(f"  {seg}: segmento {ini:.1f}s, narração {a:.1f}-{b:.1f}s")
    assert dur(saida) <= 179.0

if __name__ == "__main__":
    alvos = [int(a) for a in sys.argv[1:] if a.isdigit()] or list(POSTS)
    for n in alvos:
        gerar_cenas_v2(n, POSTS[n]); gerar_tts(n, POSTS[n])
    for n in alvos:
        renderizar(n, POSTS[n])
    for n in alvos:
        montar(n, POSTS[n])
