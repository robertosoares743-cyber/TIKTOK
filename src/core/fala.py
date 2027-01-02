"""Escreve números por extenso: vozes que rodam na própria máquina tropeçam em '17,3' e 'R$'."""
import re

_ATE19 = ("zero um dois três quatro cinco seis sete oito nove dez onze doze treze quatorze quinze "
          "dezesseis dezessete dezoito dezenove").split()
_DEZENAS = "vinte trinta quarenta cinquenta sessenta setenta oitenta noventa".split()
_CENTENAS = "cento duzentos trezentos quatrocentos quinhentos seiscentos setecentos oitocentos novecentos".split()
_ESCALAS = [(10**12, "trilhão", "trilhões"), (10**9, "bilhão", "bilhões"), (10**6, "milhão", "milhões"), (1000, "mil", "mil")]

# Gênero de quem é contado. A lista vale mais que a terminação; entra no singular, e o plural sai de _plural.
_F = """mulher mãe irmã avó criança pessoa menina moça vítima testemunha celebridade atriz imperatriz gente equipe plebe elite
vez hora noite tarde manhã madrugada semana década era véspera fase
ave cobra baleia abelha aranha serpente lebre perdiz codorniz rã foca lhama alpaca gazela girafa zebra larva presa fêmea espécie estirpe pele carne
árvore flor semente raiz raízes folha fruta noz maçã romã avelã hortelã planta couve vagem
copa ferrari américa ilha torre ponte parede rede sede nave fonte frente face base parte arte superfície planície nascente vertente vazante enchente corrente cidade capital catedral filial central marginal multinacional praia nuvem neve torrente lage chaminé maré ré
morte dor febre gripe cárie cicatriz artrite bronquite hepatite fome sede peste mente voz luz cor cruz fé paz lei
chave lente estante hélice série frase tese hipótese síntese prótese análise crise classe greve matriz diretriz patente variante constante vogal credencial dose
foto moto tribo mão cã nau libido tonelada libra arroba légua milha polegada xícara colher gota dúzia dezena centena
bilionária maioria minoria metade tv tevê sílaba letra palavra página questão sugestão gestão combustão congestão digestão razão multidão escravidão prisão visão mansão canção região religião legião opinião união reunião rebelião conexão paixão reflexão"""
_M = """dia problema programa sistema planeta mapa tema esquema grama quilograma miligrama micrograma poema dilema teorema cinema telefonema diploma idioma sintoma aroma genoma
cromossoma carcinoma glaucoma hematoma diagrama telegrama holograma fantasma plasma drama clima enigma estigma dogma paradigma carisma lema emblema edema eczema axioma coma trema prisma cometa pijama
pirata papa monarca patriarca profeta poeta jesuíta guarda magnata gorila panda coala puma sósia delta pesticida inseticida herbicida fungicida raticida karma sofá samba naipe açúcar
coração caixão bastão mamão limão personagem clã fã ímã talismã galã xamã tobogã sutiã divã balangandã afã real abade frade padre confrade balde açude brinde
quilo metro litro centímetro milímetro quilômetro pé mês ano minuto segundo grau real dólar euro centavo rádio avião leão cara giga mega tera"""
# um ou uma conforme a pessoa: decide a palavra seguinte ("2 atletas feridas"); sem pista, fica no masculino
_AMBOS = set("dálmatas atletas artistas estudantes pacientes jovens colegas clientes agentes policiais gerentes intérpretes astronautas acrobatas camaradas recrutas psicopatas democratas diplomatas homicidas suicidas modelos fãs personagens adolescentes".split())
# não marca gênero: pula e olha a palavra seguinte ("2 grandes ilhas")
_PULA = set("""grandes enormes gigantes diferentes iguais tristes fortes jovens possíveis prováveis incríveis terríveis horríveis simples leves breves verdes azuis principais importantes recentes brilhantes
seguintes restantes selvagens velozes ferozes felizes atuais maiores menores melhores piores anteriores superiores inferiores ex mais menos grande enorme gigante""".split())
_NEUTRA = set("a as à às mas nas das na da pelas pela apenas essas estas aquelas essa esta aquela nessas nestas naquelas dessas destas daquelas para pra contra era fora agora ainda nada cada toda todas uma duas aliás nossa minha sua toma minhas suas nossas embora".split())


def _plural(s):
    if s in {"mão", "mês"}:
        return {"mão": "mãos", "mês": "meses"}[s]
    fim = {"ão": "ões", "al": "ais"}.get(s[-2:])
    return s[:-2] + fim if fim else s[:-1] + "ns" if s[-1] == "m" else s + ("es" if s[-1] in "rz" else "s")


_FEMININAS = {x for s in _F.split() for x in (s, _plural(s))}
_MASCULINAS = {x for s in _M.split() for x in (s, _plural(s))}
_FIM_F = re.compile(r"(as|(ç|s|ni|gi)ões|idões|ades|tudes|gens|ãs|ies|ção|são|dade|tude|gem|eza|ência|ância|ã)$")
_ADJETIVO_F = re.compile(r"(ad|id|eir|in|an|os|iv|ic|ar|nt|ort|ov|elh|ont|at|ut|ur)as?$")
# número que só dá nome à coisa: dia 2, capítulo 1, GTA 2
_ROTULO = set("dia dias número capítulo fase parte nota século ano anos gate item artigo página páginas sala quarto lote versão nível temporada episódio camisa linha rodada volume grupo tipo gta evil solid playstation apollo jogo top canal rua".split())
_ARTIGO_F = set("as às das nas pelas essas estas aquelas dessas destas daquelas nessas nestas naquelas outras últimas primeiras próximas suas minhas nossas elas delas todas umas".split())


def _genero(p, plural, seguinte=""):
    """'f', 'm' ou None (não dá para saber)."""
    pref, _, resto = p.partition("-")
    if resto and pref in {"porta", "guarda", "para", "arranha", "salva", "lava", "quebra", "saca", "conta", "toca", "limpa", "mata"}:
        return "m"
    p = pref
    if p in _AMBOS or p + "s" in _AMBOS or p.endswith(("ista", "istas")):
        return "f" if _ADJETIVO_F.search(seguinte) and seguinte not in _NEUTRA else "m"
    if p in _FEMININAS or p in {"delas", "elas", "dessas", "destas", "daquelas", "poucas", "tantas"}:
        return "f"
    if p in _MASCULINAS or p.endswith(("os", "ores", "gramas", "blemas", "eses", "entes", "antes")):
        return "m"
    if p in _NEUTRA or p[-1:] == "s" and not plural or plural and p[-1:] != "s":
        return None
    return "f" if _FIM_F.search(p) else None


_NUM = r"\d{1,3}(?:\.\d{3})+(?:,\d+)?|\d+(?:,\d+)?"


def _ate999(n, fem):
    if n == 100:
        return "cem"
    partes = []
    if n >= 100:
        c = _CENTENAS[n // 100 - 1]
        partes.append(c[:-2] + "as" if fem and n >= 200 else c)
        n %= 100
    if n >= 20:
        partes.append(_DEZENAS[n // 10 - 2])
        n %= 10
    if n:
        partes.append({1: "uma", 2: "duas"}.get(n, _ATE19[n]) if fem else _ATE19[n])
    return " e ".join(partes)


def extenso(n, fem=False):
    if n == 0:
        return "zero"
    if n >= 10**15:  # código, não quantidade: dígito por dígito
        return " ".join(_ATE19[int(d)] for d in str(n))
    partes = []
    for valor, um, varios in _ESCALAS:
        q, n = divmod(n, valor)
        if q:
            partes.append("mil" if valor == 1000 and q == 1 else f"{_ate999(q, fem and valor == 1000)} {um if q == 1 else varios}")
    if n:
        partes.append(("e " if partes and (n <= 100 or n % 100 == 0) else "") + _ate999(n, fem))
    return " ".join(partes)


def _numero(t, fem=False):
    inteiro, _, dec = t.replace(".", "").partition(",")
    fala = extenso(int(inteiro), fem)
    if dec:
        zeros = len(dec) - len(dec.lstrip("0"))
        resto = dec.lstrip("0")
        fala += " vírgula " + " ".join(["zero"] * zeros + ([extenso(int(resto), fem)] if resto else []))
    return fala


def _reais(m):
    num, escala = m[1], m[2]
    if escala:
        return ("" if num == "1" and escala == "mil" else _numero(num) + " ") + escala + (" reais" if escala == "mil" else " de reais")
    inteiro, _, cent = num.replace(".", "").partition(",")
    n = int(inteiro)
    fala = f"{extenso(n)} " + ("real" if n == 1 else "de reais" if n and n % 10**6 == 0 else "reais")
    if cent and int(cent):
        c = int(cent.ljust(2, "0")[:2])
        centavos = f"{extenso(c)} " + ("centavo" if c == 1 else "centavos")
        fala = f"{fala} e {centavos}" if n else centavos
    return fala


_ESCALA = r"milhão|milhões|bilhão|bilhões|trilhão|trilhões"


def _feminino(antes, num, depois):
    """O número concorda com quem ele conta, mesmo longe: 2 mil cobras, 2 ou 3 vezes, 1 em cada 3 mulheres, 41 longas vezes."""
    ant = (re.search(r"([a-zà-ú]+)\s+$", antes.lower()) or ["", ""])[1]
    n = int(num.replace(".", "").split(",")[0])
    if ant in _ROTULO or re.match(rf"\s+({_ESCALA})\b", depois):
        return False
    ano = re.fullmatch(r"1[5-9]\d\d|20\d\d", num)
    if ano and ant in {"em", "desde", "ano", "até", "entre"}:
        return False
    plural, ligou, dec = n != 1, False, "," in num
    while m := re.match(rf"(?:\s+mil\b)?\s+(?:(?:a|ou|e|até)|(?:em|a|de|entre) cada|entre)\s+(?:{_NUM})(?![\w,.]\w)", depois):
        depois, plural, ligou = depois[m.end():], True, True
    if ligou and (ano or ant in {"os", "dos"} or re.match(rf"\s+({_ESCALA})\b", depois)):
        return False
    vistas = re.match(r"(?:\s+[A-Za-zÀ-ú]+(?:-[A-Za-zà-ú]+)*)*", depois)[0].split()
    for k, p in enumerate(vistas[:5]):
        q = p.lower(); seg = vistas[k + 1].lower() if k + 1 < len(vistas) else ""
        if q == "mil":
            if dec:  # "dois vírgula cinco mil pessoas": o decimal conta os milhares
                return False
            plural = True
        elif q == "e":  # 2 mil e poucas pessoas; às 2 e meia
            return seg in {"poucas", "tantas", "meia", "uma", "duas"}
        elif q == "das":  # 2 das cobras
            return _genero(seg, True) == "f" or seg in _PULA
        elif q not in _PULA:
            if p != q and q not in _FEMININAS:  # nome próprio só pela lista
                break
            if not plural and "-" not in q and q not in _FEMININAS and not _FIM_F.search(q) and q.endswith("a") and q not in _MASCULINAS | _NEUTRA and q + "s" not in _AMBOS and not q.endswith("ista"):
                return ant in {"", "só", "apenas", "tem", "há", "com", "de", "por", "cada", "mais", "foi", "ou", "e", "pelo", "é"}
            g = _genero(q, plural, seg)
            if g:
                return g == "f"
            break
    return ant in _ARTIGO_F and n > 1


def _solto(m):
    return _numero(m[1], _feminino(m.string[:m.start()], m[1], m.string[m.end():]))


_ORD = ("primeiro segundo terceiro quarto quinto sexto sétimo oitavo nono".split(), "décimo vigésimo trigésimo quadragésimo quinquagésimo sexagésimo septuagésimo octogésimo nonagésimo".split(),
        "centésimo ducentésimo trecentésimo quadringentésimo quingentésimo sexcentésimo septingentésimo octingentésimo noningentésimo".split())


def _ordinal(n, fem=False):
    if not 0 < n < 1000:
        return extenso(n, fem)
    s = " ".join(_ORD[2 - k][int(d) - 1] for k, d in enumerate(f"{n:03d}") if d != "0")
    return re.sub(r"o\b", "a", s) if fem else s


# símbolo: (no singular, no plural, se é feminino)
_MEDIDAS = {"km/h": ("quilômetro por hora", "quilômetros por hora"), "m/s": ("metro por segundo", "metros por segundo"), "km/s": ("quilômetro por segundo", "quilômetros por segundo"),
            "km²": ("quilômetro quadrado", "quilômetros quadrados"), "m²": ("metro quadrado", "metros quadrados"), "cm²": ("centímetro quadrado", "centímetros quadrados"),
            "km³": ("quilômetro cúbico", "quilômetros cúbicos"), "m³": ("metro cúbico", "metros cúbicos"), "cm³": ("centímetro cúbico", "centímetros cúbicos"),
            "km": ("quilômetro", "quilômetros"), "m": ("metro", "metros"), "cm": ("centímetro", "centímetros"), "mm": ("milímetro", "milímetros"), "kg": ("quilo", "quilos"), "g": ("grama", "gramas"),
            "mg": ("miligrama", "miligramas"), "t": ("tonelada", "toneladas", True), "l": ("litro", "litros"), "L": ("litro", "litros"), "ml": ("mililitro", "mililitros"), "mL": ("mililitro", "mililitros"),
            "ha": ("hectare", "hectares"), "min": ("minuto", "minutos"), "s": ("segundo", "segundos"), "h": ("hora", "horas", True), "°C": ("grau Celsius", "graus Celsius"), "°F": ("grau Fahrenheit", "graus Fahrenheit"),
            "°": ("grau", "graus"), "kW": ("quilowatt", "quilowatts"), "MW": ("megawatt", "megawatts"), "GW": ("gigawatt", "gigawatts"), "kWh": ("quilowatt-hora", "quilowatts-hora"), "Hz": ("hertz", "hertz"),
            "kHz": ("quilohertz", "quilohertz"), "GB": ("gigabaite", "gigabaites"), "MB": ("megabaite", "megabaites"), "TB": ("terabaite", "terabaites"), "x": ("vez", "vezes", True)}
_SIMBOLO = "|".join(re.escape(s) for s in sorted(_MEDIDAS, key=len, reverse=True))


def _medida(m):
    menos, num, escala, simb = m[1], m[2], m[3], m[4]
    um, varios, *fem = _MEDIDAS[simb]
    if simb == "x" and (escala or m[0].endswith(" x")):  # 4 x 0 é placar, não vez
        return m[0]
    poucos = not escala and float(num.replace(".", "").replace(",", ".")) < 2
    fala = ("mil" if num == "1" and escala == "mil" else _numero(num, bool(fem) and escala in (None, "mil")) + (f" {escala}" if escala else "")) + (" de" if escala and escala != "mil" else "")
    return ("menos " if menos else "") + f"{fala} {um if poucos else varios}"


def _hora(m):
    """10h30 e, depois de 'às', 10:30."""
    h, mi, ant = int(m[2]), m[3] or m[4], (m[1] or "").strip().lower()
    horas = ("zero" if not h else extenso(h, True)) + (" hora" if h < 2 else " horas")
    if not mi or not int(mi):
        return (m[1] or "") + horas
    mi = extenso(int(mi))
    return (m[1] or "") + (f"{extenso(h, True)} e {mi}" if ant and h else f"{horas} e {mi} minuto" + "s" * (mi != "um"))


_MOEDAS = {"US$": ("dólar", "dólares"), "U$": ("dólar", "dólares"), "$": ("dólar", "dólares"), "€": ("euro", "euros"), "£": ("libra", "libras")}
_ABREV_ESCALA = {"mi": "milhões", "bi": "bilhões", "tri": "trilhões"}


def _moeda(m):
    um, varios = _MOEDAS[m[1]]; fem = m[1] == "£"; num, escala = m[2], _ABREV_ESCALA.get(m[3], m[3])
    if escala:
        return ("" if num == "1" and escala == "mil" else _numero(num, fem and escala == "mil") + " ") + escala + (f" {varios}" if escala == "mil" else f" de {varios}")
    inteiro, _, cent = num.replace(".", "").partition(","); n, c = int(inteiro), int((cent or "0").ljust(2, "0")[:2])
    fala = f"{extenso(n, fem)} " + (um if n == 1 else f"de {varios}" if n and n % 10**6 == 0 else varios)
    return f"{fala} e {extenso(c)} centavo" + "s" * (c > 1) if c else fala


_LETRAS = dict(zip("ABCDEFGHIJKLMNOPQRSTUVWXYZ", "á bê cê dê é éfe gê agá i jota cá éle ême êne ó pê quê érre ésse tê u vê dáblio xis ípsilon zê".split()))
_ABREVIADAS = {"ltda": "limitada", "cia": "companhia", "s.a": "ésse á", "s/a": "ésse á"}


def _sigla(m):
    """Soletra só o que não dá para ler como palavra: APQC, NF e CNPJ sim; IBGE e SAP também; SELIC e PIX não."""
    s = m[0]
    if s == "TOTVS":
        return "Tótus"
    soletra = not re.search("[AEIOU]", s) or re.search("[^AEIOU]{3}|^[^AEIOU]{2}[AEIOU]$|Q(?!U)|^(IBGE|SAP|AWS|CEO|UPI)$", s)
    return " ".join(_LETRAS[x] for x in s) if soletra else s


_REIS = "Pedro João Luís Luiz Henrique Carlos Jorge Pio Bento Paulo Napoleão Afonso Manuel Filipe Felipe Fernando Ramsés Leão Guilherme Eduardo Ricardo Nicolau Alexandre Francisco Gregório Inocêncio Clemente Urbano Júlio Sisto Tutmés Amenófis Frederico Gustavo Ivan Humberto Leopoldo Alberto Sancho Sebastião José Mehmed Solimão Ptolomeu Dario Xerxes Otto Teodósio Constantino Justiniano Miguel Adriano Bonifácio Celestino Calisto"
_RAINHAS = "Elizabeth Elisabete Isabel Maria Catarina Cleópatra Margarida Vitória Ana Joana Beatriz Berenice"
_NUMERADOS = "GTA|Capítulo|Século|Séculos|Ato|Volume|Tomo|Parte|Livro|Fase|Título|Apollo|Evil|Solid|Fantasy|Bowl"
_ROMANO = r"(?=[IVXL])X{0,4}(?:IX|IV|V?I{0,3}|L[IVX]*)"


def _valor(s):
    v = [{"I": 1, "V": 5, "X": 10, "L": 50}[c] for c in s]
    return sum(-a if a < b else a for a, b in zip(v, v[1:] + [0]))


def _romanos(t):
    """Rei e papa até o décimo são ordinais (Pedro segundo); século, capítulo e título de jogo são cardinais."""
    def nome(m):
        n = _valor(m[2])
        return f"{m[1]} {_ordinal(n, m[1] in _RAINHAS.split()) if n <= 10 else extenso(n)}"
    t = re.sub(rf"\b({_REIS} {_RAINHAS}".replace(" ", "|") + rf") ({_ROMANO})\b(?!\.\w)", nome, t)
    t = re.sub(rf"\b({_NUMERADOS}) ({_ROMANO})\b", lambda m: f"{m[1]} {extenso(_valor(m[2]))}", t)
    t = re.sub(rf"\b(século|séculos|capítulo|ato|volume|tomo|parte|livro|fase)(\s+)({_ROMANO})\b", lambda m: f"{m[1]}{m[2]}{extenso(_valor(m[3]))}", t)
    t = re.sub(rf"(séculos? [a-zç]+)(,? (?:e|a|ao|até|ou) )({_ROMANO})\b", lambda m: m[1] + m[2] + extenso(_valor(m[3])), t, flags=re.I)
    t = re.sub(r"\b(I{1,3}|IV|V|VI{1,3}|IX|X{1,3}|XI{1,3}|XIV|XVI{0,3}|XIX) (Guerra|Cruzada|Copa|Conferência|Bienal|República|Semana|Jornada|Dinastia|Reich|Congresso|Encontro|Concílio|Império|Campeonato|Festival)\b",
               lambda m: _ordinal(_valor(m[1]), m[2] not in {"Reich", "Congresso", "Encontro", "Concílio", "Império", "Campeonato", "Festival"}).capitalize() + " " + m[2], t)
    # solto, de duas letras para cima; "VI" em frase toda em maiúsculas é o verbo ver
    return re.sub(r"(?<![\w-])(?<!romossomos )(?!(?<=[A-ZÀ-Ú]{2} )VI\b)(X{0,3}(?:IX|IV|VI{1,3}|I{2,3})|X{1,3}V|XX)\b(?!-)", lambda m: extenso(_valor(m[1])), t)


_SOA = {"Celsius": "Célsius", "Fahrenheit": "Farenráit", "hertz": "rértis"}  # escrito do jeito normal, o Piper dizia "seus rios"
_MESES = "janeiro|fevereiro|março|abril|maio|junho|julho|agosto|setembro|outubro|novembro|dezembro"
_FRACOES = {"1/2": "meio", "1/3": "um terço", "2/3": "dois terços", "1/4": "um quarto", "3/4": "três quartos"}


def por_extenso(t):
    t = re.sub(r"\b(ltda|cia|s\.a|s/a)\b(\.(?=\s+[a-zà-ú]))?", lambda m: _ABREVIADAS[m[1].lower()], t, flags=re.I)
    t = re.sub(r"\b([ad])\. ?C\.(?!\w)", lambda m: "antes de Cristo" if m[1] == "a" else "depois de Cristo", t)
    t = re.sub(r"\b[Nn]\.?[º°](?=\s*\d)\s*", "número ", t)
    t = re.sub(rf"(R\$|US?\$|\$|€|£)\s*({_NUM})(?:\s*(mi|bi|tri|mil|{_ESCALA})\b(?:\s+de\s+(?:reais|dólares|euros|libras))?)?",
               lambda m: _reais({1: m[2], 2: _ABREV_ESCALA.get(m[3], m[3])}) if m[1] == "R$" else _moeda(m), t)
    t = _romanos(t)
    t = re.sub(r"(?<=\d)º(?=\s?[CF]\b)", "°", t); t = re.sub(r"(?<=\d)[°º] (?=[CF]\b)", "°", t)
    t = re.sub(r"\b1[º°](?=\s+de\b)", "primeiro", t)
    t = re.sub(r"(?<![\w,.])(\d{1,3})\.?([ºª]|°(?=\s+(?:lugar|andar|colocado|dia|ano|episódio|jogo|gol|título)\b))", lambda m: _ordinal(int(m[1]), m[2] == "ª"), t)
    t = re.sub(rf"\b1(?= de (?:{_MESES})\b)", "primeiro", t)
    t = re.sub(r"(?<![\w,.])((?:às|as|das|nas|pelas)\s+)?(\d{1,2})h(?:(\d{2})(?:min)?)?()(?!\w)", _hora, t, flags=re.I)
    t = re.sub(r"(?<![\w,.])((?:às|das|pelas)\s+)([01]?\d|2[0-3]):()([0-5]\d)(?![\w:])", _hora, t, flags=re.I)
    t = re.sub(rf"(?<=\d)\s?–\s?(?=\d)", " a ", t)
    t = re.sub(rf"(?:(?:(?<=[\s(])|^)([-−]))?(?<![\w,.])({_NUM})(?:\s+(mil|{_ESCALA})(?:\s+de(?=\s))?)?\s?({_SIMBOLO})(?![\w/²³])", _medida, t)
    t = re.sub(r"(?:(?<=[\s(])|^)[-−](?=\d)", "menos ", t)
    t = re.sub(r"(?<![\w/])([1-3]/[2-4])(?=\s+d[aeo]s?\b)", lambda m: _FRACOES.get(m[1], m[1]), t)
    t = re.sub(rf"({_NUM})\s*%", lambda m: _numero(m[1]) + " por cento", t)
    t = re.sub(r"(?<![\w,.])1\s+(?=mil\b)", "", t)
    t = re.sub(rf"(?<![\w,.])({_NUM})(?!\w)", _solto, t)
    for escrito, soa in _SOA.items():
        t = re.sub(rf"\b{escrito}\b", soa, t)
    return re.sub(r"\b[A-Z]{2,5}\b", _sigla, t)


# Conferência: NÃO usa as listas nem as regras de cima. Quem gera chuta o masculino quando não conhece a palavra; aqui a palavra que parece feminina acusa.
_TROCA = "um|dois|duzentos|trezentos|quatrocentos|quinhentos|seiscentos|setecentos|oitocentos|novecentos"
_FALADO = rf"(?:{_TROCA}|uma|duas|(?:duz|trez|quatroc|quinh|seisc|setec|oitoc|novec)entas|três|quatro|cinco|seis|sete|oito|nove|dez|onze|doze|treze|quatorze|quinze|dezesseis|dezessete|dezoito|dezenove|vinte|trinta|quarenta|cinquenta|sessenta|setenta|oitenta|noventa|cem|cento|mil)"
_ELE_A = re.compile(r"(gramas|(ble|ste|que|ne|le|ore|poe|dile|te|ci|ni|dra|cli|fantas|idio|ido|nto|plo|geno|dog|dig|stig|pija)mas?|[ií]stas?|(plan|com|atl|po|prof)etas?|dias?|mapas?|piratas?|gorilas?|pandas?|cidas?|papas?|guardas?|monarcas?|atletas?|colegas?|astronautas?|acrobatas?|magnatas?|coalas?|patas|cratas|sósias?|jesuítas?|dálmatas?|^caras?|^(gig|meg|ter)as?)$")
_ELA_ES = re.compile(r"^(mort|noit|part|font|pont|frent|art|ment|sement|serpent|corrent|enchent|vertent|nascent|patent|estant|lent|mulher|colher|árvor|torr|cor|flor|dor|febr|lebr|carn|equip|grip|pel|hélic|fac|fom|mã|tard|red|pared|sed)es$")
_ELE_ES = re.compile(r"(^(mes|deus|gas|país|ônibus|rapaz|juiz|juíz|nariz|cartaz|arroz|xadrez|bald|bond|brind|duend|açud|frad|abad|hósped|doc|índic|vértic|códic|apêndic|alicerc|bronz|jav|grav|cov|interess|pass|process|acess|alfac|tr|d)es|[eê]s?ses)$")
_ELE_OES = re.compile(r"^(milh|bilh|trilh|coraç|caix|bast)ões$")
_LEVE = {"maiores", "menores", "melhores", "piores", "mais", "menos", "grandes", "enormes", "gigantes", "jovens", "fortes", "diferentes", "mil", "possíveis", "incríveis", "principais"}
_CALADA = {"as", "às", "mas", "nas", "das", "pelas", "apenas", "aliás", "atrás", "essas", "estas", "dessas", "destas", "nessas", "nestas", "antes", "depois", "através", "pois"}


def _ela(p):
    """A palavra é feminina? True, False ou None, só pela cara dela."""
    if p in _CALADA or p[-1:] != "s":
        return None
    if p.endswith("as"):
        return None if re.search(r"(ist|let|leg|aut|bat|cid)as$", p) and _ELE_A.search(p) else not _ELE_A.search(p)
    if p.endswith("os"):
        return p in {"fotos", "motos", "tribos", "mãos"}
    if p.endswith("ões"):
        return not _ELE_OES.search(p) and bool(re.search(r"(ç|s|x|ni|gi|li|id)ões$|^(quest|sugest|gest|combust|raz|multid)ões$", p))
    if p.endswith("es"):
        if p.endswith(("ores", "antes", "entes", "eses")) and not _ELA_ES.search(p):
            return True if p in {"árvores", "teses", "hipóteses"} else False
        return True if _ELA_ES.search(p) or re.search(r"(z|v|s|i|d|c)es$", p) and not _ELE_ES.search(p) else None
    return bool(re.search(r"(a|e|i|o)gens$|ãs$|^(nuvens|capitais|catedrais|vogais|filiais)$", p)) and p not in {"personagens", "fãs", "clãs", "ímãs", "xamãs", "galãs", "selvagens"} or None


def estranho(t):
    """Número e palavra que não combinam num texto já por extenso: 'dois mil cobras', 'quarenta e um vezes', 'duas dias'. Lista vazia quando está tudo certo."""
    achados, baixo = [], t.lower()
    for m in re.finditer(rf"(?<![\w-]){_FALADO}(?:\s+(?:e\s+)?{_FALADO})*(?![\w-])", baixo):
        nums, resto = m[0].split(), baixo[m.end():]
        ele, ela = [x for x in nums if re.fullmatch(_TROCA, x)], [x for x in nums if re.fullmatch(r"uma|duas|\w+entas", x)]
        if not ele and not ela or re.match(r"\s+(milh|bilh|trilh)|\s+vírgula|\s+por cento", resto):
            continue
        antes = (re.search(r"([a-zà-ú]+)\s+$", baixo[:m.start()]) or ["", ""])[1]
        if antes in {"vírgula", "cada", "qualquer", "nenhum", "algum"}:
            continue
        if re.match(r"\s+(?:(?:em|a|de|entre) cada|ou|a)\s", resto):  # "um em cada três mulheres": quem é contado vem depois do segundo número
            resto = re.sub(rf"^\s+(?:(?:em|a|de|entre) cada|ou|a)\s+{_FALADO}(?:\s+(?:e\s+)?{_FALADO})*(?![\w-])", "", resto)
        ps = (re.match(r"(?:\s+[a-zà-ú]+)*", resto)[0]).split()
        while ps and ps[0] in _LEVE:
            ps.pop(0)
        p = ps[0] if ps else ""
        if p == "e" and ps[1:2] and ps[1] in {"poucas", "tantas", "poucos", "tantos"}:
            p = ps[1]
        if ele and ela:
            mal = True
        elif nums in (["um"], ["uma"]):  # "um" também é artigo e pronome ("cada um leva"): só acusa palavra que não deixa dúvida
            mal = nums == ["um"] and bool(re.search(r"(ção|são|dade|ência|ância|eza|agem|eira)$|^(cobra|pessoa|hora|vez|mulher|casa|ilha|semana|árvore|morte|noite|ave|espécie|criança|tonelada|página|foto|moto|mão|mãe|luz|flor|cor)$", p)) and not re.search(r"^(personagem|coração)$", p)
            mal = mal or nums == ["uma"] and bool(re.search(r"^(dia|problema|programa|sistema|mapa|planeta|grama|metro|quilo|mês|ano|minuto|segundo|real)$", p))
        else:
            g = True if p in {"delas", "poucas", "tantas"} else False if p in {"deles", "poucos", "tantos"} else _ela(p)
            mal = bool(ele) and g is True or bool(ela) and g is False or nums == ["dois"] and g is not False and antes == "às"
            mal = mal and not (antes in {"dia", "fase", "capítulo", "século", "ano", "página", "item", "gate", "parte"})
        if mal:
            achados.append(" ".join([*nums, *ps[:1]] if p else [antes, *nums]))
    return achados
