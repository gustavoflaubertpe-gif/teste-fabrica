"""Instalador e verificador da fábrica de software. Só usa a biblioteca padrão.

  python fabrica.py instalar CAMINHO [--ci]   instala ou atualiza a fábrica em um repositório
  python fabrica.py novo PASTA --nome Nome --linguagem dotnet|python|typescript
                                              cria um produto já com a fábrica instalada
  python fabrica.py trava ligar|desligar      no Claude Code, exige demanda aberta para alterar código
  python fabrica.py versao                    mostra a versão e os arquivos ajustados localmente
  python fabrica.py pacote                    confere se as skills estão íntegras
  python fabrica.py demanda SPEC              confere os portões de uma demanda
  python fabrica.py pr --base REF             confere as demandas do PR (uso no CI)
  python fabrica.py contraste COR FUNDO       mede o contraste entre duas cores, como #1a1a1a #ffffff
"""
import argparse
import hashlib
import json
import re
import shutil
import subprocess
import sys
from pathlib import Path

RAIZ = Path(__file__).resolve().parent.parent
INICIO, FIM = "<!-- fabrica:inicio -->", "<!-- fabrica:fim -->"
MANIFESTO = "fabrica/.manifesto.json"
CI = ".github/workflows/fabrica.yml"
AJUSTES = ".claude/settings.json"
SPEC = re.compile(r"^docs/specs/.+\.md$")
# Mudança só nestes caminhos não exige spec.
LIVRES = re.compile(r"^(docs/|fabrica/|\.claude/(skills|agents)/|\.agents/skills/)|\.md$"
                    r"|^(LICENSE|\.gitignore|\.claude/settings\.json|\.github/workflows/fabrica\.yml)$")

ETAPAS = ["negocio", "legado", "design", "arquitetura", "dados", "construcao", "qa", "desempenho",
          "auditoria", "seguranca", "invasao", "documentacao", "operacao"]
OBRIGATORIAS = {"P": {"negocio", "construcao", "qa"}}
OBRIGATORIAS["M"] = OBRIGATORIAS["P"] | {
    "arquitetura", "auditoria", "seguranca"}
OBRIGATORIAS["G"] = OBRIGATORIAS["M"] | {"documentacao", "operacao"}
# Etapas que a classe P não tem; as demais fora das obrigatórias são condicionais.
FORA_DA_P = {"arquitetura", "auditoria", "seguranca"}


def ler(caminho):
    return caminho.read_text(encoding="utf-8-sig")


def gravar(caminho, texto):
    caminho.parent.mkdir(parents=True, exist_ok=True)
    caminho.write_text(texto, encoding="utf-8", newline="\n")


def secao(texto, titulo):
    achado = re.search(rf"^## {titulo}[ \t]*\n(.*?)(?=^## |\Z)", texto, re.MULTILINE | re.DOTALL)
    return achado.group(1) if achado else ""


def linhas_tabela(texto):
    linhas = []
    for linha in texto.splitlines():
        if linha.strip().startswith("|"):
            celulas = re.split(r"(?<!\\)\|", linha.strip().removeprefix("|").removesuffix("|"))
            linhas.append([c.strip().strip("`") for c in celulas])
    return linhas[2:]  # pula cabeçalho e separador


def sem_comentarios(texto):
    return re.sub(r"<!--.*?-->", "", texto, flags=re.DOTALL)


def ler_classe(texto):
    achado = re.search(r"^Classe:\s*([PMG])\b", texto, re.MULTILINE)
    return achado.group(1) if achado else None


def ler_criterios(texto):
    return re.findall(r"^\s*[-*]\s*\**(CA-\d+)\b", secao(texto, "Critérios de aceite"), re.MULTILINE)


def campos_por_preencher(texto):
    """Campos do modelo que sobraram. Links [texto](url) e caixas [x] não contam."""
    sobras = re.findall(r"\[[^\]\n]{4,}\](?![(\[:])", re.sub(r"`[^`\n]*`|```.*?```", "", texto, flags=re.DOTALL))
    modelo = RAIZ / "fabrica/modelos/spec.md"
    campos = set(re.findall(r"\[[^\]\n]{4,}\]", ler(modelo))) if modelo.is_file() else set()
    return [s for s in dict.fromkeys(sobras) if s in campos]


def etapas_que_valem(classe):
    return [e for e in ETAPAS if classe != "P" or e not in FORA_DA_P]


def tabela_etapas(texto):
    return {l[0]: l for l in linhas_tabela(secao(texto, "Etapas")) if l}


def etapas_pendentes(texto):
    etapas = tabela_etapas(texto)
    return [e for e in etapas_que_valem(ler_classe(texto))
            if e in etapas and (len(etapas[e]) < 2 or etapas[e][1].lower() not in ("ok", "n/a"))]


def conferir_abertura(texto):
    """O mínimo que a spec precisa ter antes de alguém escrever código."""
    problemas = []
    if not ler_classe(texto):
        problemas.append("falta a linha 'Classe: P', 'Classe: M' ou 'Classe: G'")
    for titulo in ("Problema", "Critérios de aceite"):
        trecho = secao(texto, titulo)
        if not trecho.strip() or campos_por_preencher(trecho):
            problemas.append(f"a seção {titulo} está por preencher")
    if not ler_criterios(texto):
        problemas.append("nenhum critério de aceite (CA-1, CA-2...)")
    return problemas


def conferir_demanda(spec, raiz):
    """Devolve a lista de problemas que impedem a demanda de avançar para o PR."""
    texto = sem_comentarios(ler(spec))
    problemas = []

    classe = ler_classe(texto)
    if not classe:
        return ["falta a linha 'Classe: P', 'Classe: M' ou 'Classe: G'"]

    if not secao(texto, "Problema").strip():
        problemas.append("a seção Problema está vazia")

    criterios = ler_criterios(texto)
    if not criterios:
        problemas.append("nenhum critério de aceite (CA-1, CA-2...)")
    verificados = {l[0]: l for l in linhas_tabela(secao(texto, "Verificação")) if l}
    for criterio in criterios:
        linha = verificados.get(criterio, [])
        if len(linha) < 3 or not linha[1]:
            problemas.append(f"{criterio} não está ligado a um teste na tabela Verificação")
        elif linha[2].lower() not in ("ok", "passou"):
            problemas.append(f"{criterio} está com resultado '{linha[2]}', e precisa ser 'ok'")

    etapas = tabela_etapas(texto)
    for etapa in etapas_que_valem(classe):
        linha = etapas.get(etapa, [])
        resultado = linha[1].lower() if len(linha) > 1 else "ausente"
        evidencia = linha[2] if len(linha) > 2 else ""
        obrigatoria = etapa in OBRIGATORIAS[classe]
        if resultado not in ("ok", "n/a"):
            problemas.append(f"etapa {etapa}: resultado '{resultado or 'vazio'}'")
        elif resultado == "n/a" and obrigatoria:
            problemas.append(f"etapa {etapa}: obrigatória na classe {classe}, não aceita 'n/a'")
        elif not evidencia:
            falta = "evidência" if resultado == "ok" else "motivo do 'n/a'"
            problemas.append(f"etapa {etapa}: falta {falta}")

    if classe == "G":
        adr = re.search(r"^ADR:.*?(docs/adr/[^\s)\]`]+\.md)", texto, re.MULTILINE)
        if not adr:
            problemas.append("classe G exige a linha 'ADR: docs/adr/NNN-decisao.md'")
        elif not (raiz / adr.group(1)).is_file():
            problemas.append(f"ADR não encontrado: {adr.group(1)}")
        elif not re.search(r"^Status:\s*aceito\b", ler(raiz / adr.group(1)), re.MULTILINE | re.IGNORECASE):
            problemas.append(f"ADR sem 'Status: aceito': {adr.group(1)}")

    problemas += [f"campo do modelo sem preencher: {campo}" for campo in campos_por_preencher(texto)]
    return problemas


def conferir_pacote(raiz):
    problemas, nomes = [], set()
    for arquivo in sorted((raiz / ".claude/skills").glob("*/SKILL.md")):
        nome, texto = arquivo.parent.name, ler(arquivo)
        cabecalho = re.match(r"---\n(.*?)\n---\n", texto, re.DOTALL)
        campos = dict(re.findall(r"^(\w[\w-]*):\s*(.+)$", cabecalho.group(1), re.MULTILINE)) if cabecalho else {}
        if campos.get("name") != nome or not re.fullmatch(r"[a-z0-9]+(-[a-z0-9]+)*", nome):
            problemas.append(f"{nome}: 'name' precisa ser igual ao da pasta")
        if not 1 <= len(campos.get("description", "")) <= 1024:
            problemas.append(f"{nome}: 'description' ausente ou com mais de 1024 caracteres")
        for modelo in re.findall(r"fabrica/[\w./-]+\.(?:md|py)", texto):
            if not (raiz / modelo).is_file():
                problemas.append(f"{nome}: cita {modelo}, que não existe")
        for guia in re.findall(r"`(references/[\w./-]+)`", texto):
            if not (arquivo.parent / guia).is_file():
                problemas.append(f"{nome}: cita {guia}, que não existe")
        nomes.add(nome)
    agentes = raiz / "AGENTS.md"
    if not agentes.is_file():
        return problemas + ["falta o AGENTS.md"]
    listadas = {l[0] for l in linhas_tabela(secao(ler(agentes), "Equipe"))}
    for nome in sorted(listadas - nomes):
        problemas.append(f"{nome}: listada no AGENTS.md, mas sem arquivo de skill")
    # Skill própria do produto pode existir fora da tabela; as da esteira, não.
    esteira = raiz / ".claude/skills/esteira/SKILL.md"
    if esteira.is_file():
        for linha in linhas_tabela(secao(ler(esteira), "2. Etapas e portões")):
            for nome in re.findall(r"[a-z][a-z-]+", linha[1]):
                if nome not in listadas:
                    problemas.append(f"{nome}: usada na esteira, mas fora da tabela do AGENTS.md")
    return problemas


def conferir_pr(raiz, base):
    saida = subprocess.run(
        ["git", "-c", "core.quotePath=false", "diff", "--name-status", "--no-renames", f"{base}...HEAD"],
        cwd=raiz, capture_output=True, text=True, encoding="utf-8", check=False)
    if saida.returncode:
        return [f"git diff falhou: {saida.stderr.strip()}"]
    mudancas = [linha.split("\t", 1) for linha in saida.stdout.splitlines()]
    specs = [c for tipo, c in mudancas if tipo != "D" and SPEC.match(c)]
    codigo = [c for _, c in mudancas if not LIVRES.search(c)]
    for caminho in (c for _, c in mudancas if c in (AJUSTES, "fabrica/trava.py", "fabrica/fabrica.py")):
        print(f"::warning file={caminho}::Este PR muda a trava ou o verificador da fábrica. Confira se foi você quem quis")
    if not codigo:
        return []  # PR só de documentos: a spec pode estar em andamento
    if not specs:
        return [f"o PR muda código ({codigo[0]}...), mas não traz spec nova ou alterada em docs/specs/"]
    return [f"{s}: {p}" for s in specs for p in conferir_demanda(raiz / s, raiz)]


def resumo(conteudo):
    """Hash que ignora a diferença de fim de linha entre Windows e Linux."""
    return hashlib.sha256(conteudo.replace(b"\r\n", b"\n")).hexdigest()


def ler_manifesto(raiz):
    arquivo = raiz / MANIFESTO
    return json.loads(ler(arquivo)) if arquivo.is_file() else None


def numero(versao):
    return tuple(int(n) for n in versao.split("."))


def arquivos_do_pacote(ci):
    """Devolve {caminho relativo: conteúdo} do que é instalado no produto."""
    arquivos = {}
    for pasta in (".claude/skills", ".claude/agents", "fabrica"):
        for p in sorted((RAIZ / pasta).rglob("*")):
            relativo = p.relative_to(RAIZ).as_posix()
            if (p.is_file() and "__pycache__" not in p.parts and not p.name.startswith("test_")
                    and p.suffix not in (".bak", ".novo") and relativo != MANIFESTO):
                arquivos[relativo] = p.read_bytes()
    for skill in sorted((RAIZ / ".claude/skills").glob("*/SKILL.md")):
        nome = skill.parent.name
        cabecalho = re.match(r"---\n.*?\n---\n", ler(skill), re.DOTALL).group(0)
        atalho = f"{cabecalho}\nLeia e siga `.claude/skills/{nome}/SKILL.md`, a partir da raiz do repositório.\n"
        arquivos[f".agents/skills/{nome}/SKILL.md"] = atalho.encode()
    if ci:
        arquivos[CI] = (RAIZ / "fabrica/ci/fabrica.yml").read_bytes()
    return arquivos


def instalar_arquivos(destino, arquivos, anterior):
    """Grava os arquivos sem perder ajuste local. `anterior` é o manifesto da instalação passada."""
    antes = anterior["arquivos"] if anterior else {}
    for relativo, conteudo in arquivos.items():
        para = destino / relativo
        if para.is_file():
            local, novo = resumo(para.read_bytes()), resumo(conteudo)
            if local == novo:
                continue
            if local != antes.get(relativo):  # ajustado no produto, ou anterior à fábrica
                if novo == antes.get(relativo):
                    print(f"mantido o seu ajuste: {relativo}")
                    continue
                if relativo in antes:
                    para.with_name(para.name + ".novo").write_bytes(conteudo)
                    print(f"CONFLITO: {relativo} mudou no produto e no pacote. O seu ficou; "
                          f"junte com {para.name}.novo e apague o .novo")
                    continue
                shutil.copyfile(para, para.with_name(para.name + ".bak"))
                print(f"substituído, com cópia em {relativo}.bak")
        para.parent.mkdir(parents=True, exist_ok=True)
        para.write_bytes(conteudo)
    for relativo in sorted(set(antes) - set(arquivos)):
        velho = destino / relativo
        if velho.is_file() and resumo(velho.read_bytes()) == antes[relativo]:
            velho.unlink()
            print(f"removido, saiu do pacote: {relativo}")
        elif velho.is_file():
            print(f"saiu do pacote, mas você ajustou e por isso ficou: {relativo}")


COMANDOS = "^(Bash|PowerShell|Monitor|mcp__.*)$"
EVENTOS_DA_TRAVA = {"PreToolUse": "^(Write|Edit|NotebookEdit|Bash|PowerShell|Monitor|mcp__.*)$",
                    "PostToolUse": COMANDOS, "PostToolUseFailure": COMANDOS, "Stop": None,
                    "ConfigChange": "project_settings|local_settings|user_settings"}


def ajustar_trava(raiz, ligada):
    """Liga ou desliga a trava em .claude/settings.json, sem tocar no resto do arquivo."""
    arquivo = raiz / AJUSTES
    chamada = {
        "type": "command",
        "command": "python" if sys.platform == "win32" else "python3",
        "args": ["${CLAUDE_PROJECT_DIR}/fabrica/trava.py"],
        "timeout": 30,
    }
    try:
        original = ler(arquivo) if arquivo.is_file() else "{}"
        dados = json.loads(original)
        ganchos = {evento: [g for g in grupos if "fabrica/trava.py" not in json.dumps(g)]
                   for evento, grupos in dados.get("hooks", {}).items()}
    except (ValueError, AttributeError, TypeError):
        return [f"{AJUSTES} não é um JSON que dê para ler. Corrija e rode 'trava ligar' de novo"]
    # Lista que só tinha a trava sai; lista vazia que já era do dono fica.
    ganchos = {e: g for e, g in ganchos.items() if g or not dados["hooks"][e]}
    if ligada:
        for evento, filtro in EVENTOS_DA_TRAVA.items():
            # Sem Python na máquina, o trabalho segue; quem barra é o CI.
            extra = {} if evento == "Stop" else {"onFailure": "continue"}
            grupo = {"matcher": filtro} if filtro else {}
            ganchos.setdefault(evento, []).append(grupo | {"hooks": [chamada | extra]})
    dados.pop("hooks", None)
    if ganchos:
        dados["hooks"] = ganchos
    if dados == json.loads(original):
        return []
    if dados:
        gravar(arquivo, json.dumps(dados, indent=2, ensure_ascii=False) + "\n")
    else:
        arquivo.unlink()
    return []


def comando_trava(acao):
    manifesto = ler_manifesto(RAIZ)
    if not manifesto:
        return ["rode dentro do produto em que a fábrica está instalada"]
    if acao == "desligar" and not sys.stdin.isatty():
        return ["só o dono desliga a trava. Abra um terminal na pasta do produto e rode o comando você mesmo"]
    problemas = ajustar_trava(RAIZ, acao == "ligar")
    if not problemas:
        manifesto["trava"] = acao == "ligar"
        gravar(RAIZ / MANIFESTO, json.dumps(manifesto, indent=1, ensure_ascii=False) + "\n")
        print("Trava ligada: no Claude Code, código só muda com demanda aberta em docs/specs/." if acao == "ligar"
              else "Trava desligada. Atualizar a fábrica não liga de novo. A conferência do PR continua valendo.")
    return problemas


def instalar(destino, ci):
    destino = destino.resolve()
    if not destino.is_dir():
        return [f"pasta não encontrada: {destino}"]
    if destino == RAIZ:
        return ["o destino é o próprio pacote; informe a pasta do seu produto"]
    versao = ler(RAIZ / "fabrica/VERSAO").strip()
    anterior = ler_manifesto(destino)
    if anterior and numero(anterior["versao"]) > numero(versao):
        return [f"o produto já tem a versão {anterior['versao']}, mais nova que a deste pacote ({versao})"]

    # 1. Arquivos da fábrica.
    arquivos = arquivos_do_pacote(ci or bool(anterior and CI in anterior["arquivos"]))
    instalar_arquivos(destino, arquivos, anterior)

    # 2. AGENTS.md: troca só o bloco da fábrica e preserva o resto.
    novo = ler(RAIZ / "AGENTS.md")
    bloco = novo[novo.index(INICIO):novo.index(FIM) + len(FIM)]
    agentes = destino / "AGENTS.md"
    if agentes.is_file():
        atual = ler(agentes)
        if INICIO in atual and FIM in atual:
            velho = atual[atual.index(INICIO):atual.index(FIM) + len(FIM)]
            if anterior and resumo(velho.encode()) not in (anterior["bloco"], resumo(bloco.encode())):
                gravar(destino / "AGENTS.md.bak", atual)
                print("o bloco da fábrica no AGENTS.md tinha ajuste seu; cópia em AGENTS.md.bak. "
                      "Regra própria do produto deve ficar fora do bloco")
            atual = atual.replace(velho, bloco)
        else:
            atual = bloco + "\n\n" + atual
        if not re.search(r"^## Produto\s*$", atual, re.MULTILINE):
            atual = atual.rstrip() + "\n\n## Produto\n" + secao(novo, "Produto")
        gravar(agentes, atual)
    else:
        gravar(agentes, novo)

    # 3. Arquivos que apontam para o AGENTS.md. Se já existem, ganham só a referência.
    for nome in ("CLAUDE.md", "GEMINI.md", ".github/copilot-instructions.md"):
        ponteiro, alvo = ler(RAIZ / nome), destino / nome
        if not alvo.is_file():
            gravar(alvo, ponteiro)
        elif "AGENTS.md" not in ler(alvo):
            gravar(alvo, ponteiro + "\n" + ler(alvo))

    # 4. Trava do Claude Code. Se o dono desligou, continua desligada.
    trava = anterior.get("trava", True) if anterior else True
    problemas = ajustar_trava(destino, trava)

    manifesto = {"versao": versao, "bloco": resumo(bloco.encode()), "trava": trava,
                 "arquivos": {r: resumo(c) for r, c in arquivos.items()}}
    gravar(destino / MANIFESTO, json.dumps(manifesto, indent=1, ensure_ascii=False) + "\n")
    de = f", antes {anterior['versao']}" if anterior and anterior["versao"] != versao else ""
    print(f"Fábrica {versao} instalada em {destino}{de}")
    return problemas + conferir_pacote(destino)


PADROES = "Padrões (arquivos de `fabrica/padroes/` que valem aqui)"
PRODUTO = {"dotnet": {
    "Stack e versões": ".NET 10 (LTS), ASP.NET Core, EF Core 10, PostgreSQL 18",
    "Instalar": "`dotnet restore` e `dotnet tool restore`",
    "Build": "`dotnet build`",
    "Lint": "`dotnet format --verify-no-changes`",
    "Testes": "`dotnet test`, com o Docker rodando",
    "Subir localmente": "ver `README.md`",
    "Auditoria de dependências": "`dotnet package list --vulnerable --include-transitive`",
    PADROES: "`comum.md`, `dotnet.md` e, se houver tela web, `web.md`",
}, "python": {
    "Stack e versões": "Python 3.14, FastAPI, SQLAlchemy 2.1, Alembic, PostgreSQL 18",
    "Instalar": "`uv sync --locked`",
    "Build": "não há; `uv run mypy` confere os tipos",
    "Lint": "`uv run ruff check .` e `uv run ruff format --check .`",
    "Testes": "`uv run pytest`, com o Docker rodando",
    "Subir localmente": "ver `README.md`",
    "Auditoria de dependências": "`uv run pip-audit`",
    PADROES: "`comum.md`, `python.md` e, se houver tela web, `web.md`",
}, "typescript": {
    "Stack e versões": "Node.js 26 (LTS), TypeScript, Fastify 5, Drizzle, PostgreSQL 18",
    "Instalar": "`npm ci`",
    "Build": "não há, o Node roda TypeScript direto; `npm run tipos` confere os tipos",
    "Lint": "`npm run lint`",
    "Testes": "`npm run teste`, com o Docker rodando",
    "Subir localmente": "ver `README.md`",
    "Auditoria de dependências": "`npm audit`",
    PADROES: "`comum.md`, `typescript.md` e, se houver tela web, `web.md`",
}}
GERADOS = {"bin", "obj", "node_modules", ".venv", "__pycache__", ".mypy_cache", ".pytest_cache", ".ruff_cache"}


def ordenar_usings(texto):
    """O nome do produto muda a ordem alfabética dos `using`, que o dotnet format confere."""
    def chave(linha):
        espaco = linha[len("using "):-1].lower()
        return (espaco.split(".")[0] != "system", espaco.split("."))
    return re.sub(r"(?:^using [\w.]+;\n)+",
                  lambda m: "".join(f"{u}\n" for u in sorted(m.group(0).splitlines(), key=chave)),
                  texto, count=1, flags=re.MULTILINE)


def novo_produto(destino, nome, linguagem):
    origem = RAIZ / f"referencia-{linguagem}"
    if not origem.is_dir():
        return [f"rode a partir do pacote baixado: a pasta {origem.name}/ não é instalada nos produtos"]
    if not re.fullmatch(r"[A-Z][A-Za-z0-9]*", nome):
        return ["o nome precisa começar com maiúscula e ter só letras sem acento e números, como MinhaLoja"]
    if destino.exists() and any(destino.iterdir()):
        return [f"a pasta não está vazia: {destino}"]
    for p in sorted(origem.rglob("*")):
        relativo = p.relative_to(origem).as_posix()
        if p.is_file() and not GERADOS & set(p.relative_to(origem).parts):
            texto = ler(p).replace("NomeProduto", nome).replace("nomeproduto", nome.lower())
            if p.suffix == ".cs":
                texto = ordenar_usings(texto)
            gravar(destino / relativo.replace("NomeProduto", nome).replace("nomeproduto", nome.lower()), texto)
    gravar(destino / f".github/workflows/{linguagem}.yml", ler(RAIZ / f"fabrica/ci/{linguagem}.yml"))
    problemas = instalar(destino, ci=True)
    agentes = destino / "AGENTS.md"
    texto = ler(agentes)
    for campo, valor in PRODUTO[linguagem].items():
        texto = texto.replace(f"- {campo}: [preencher]", f"- {campo}: {valor}")
    gravar(agentes, texto)
    return problemas


def luminancia(cor):
    if not re.fullmatch(r"#[0-9a-fA-F]{6}", cor):
        raise SystemExit(f"cor inválida: {cor}. Use o formato #1a2b3c, entre aspas")
    canais = [int(cor[i:i + 2], 16) / 255 for i in (1, 3, 5)]
    r, g, b = (c / 12.92 if c <= 0.04045 else ((c + 0.055) / 1.055) ** 2.4 for c in canais)
    return 0.2126 * r + 0.7152 * g + 0.0722 * b


def contraste(cor, fundo):
    """Razão de contraste da WCAG 2.2, de 1 a 21."""
    claro, escuro = sorted((luminancia(cor), luminancia(fundo)), reverse=True)
    return (claro + 0.05) / (escuro + 0.05)


def mostrar_contraste(cor, fundo):
    # Corta em vez de arredondar: 4,499 não atinge 4,5.
    razao = int(contraste(cor, fundo) * 100) / 100
    print(f"{cor} sobre {fundo}: {razao:.2f}")
    print(f"texto comum (4,5): {'passa' if razao >= 4.5 else 'NÃO passa'}")
    print(f"texto grande, ícone e borda de campo (3,0): {'passa' if razao >= 3 else 'NÃO passa'}")


def mostrar_versao():
    print(f"Fábrica {ler(RAIZ / 'fabrica/VERSAO').strip()}")
    manifesto = ler_manifesto(RAIZ)
    if not manifesto:
        print("Este é o pacote original, não uma instalação.")
        return []
    print(f"Trava do Claude Code: {'ligada' if manifesto.get('trava') else 'desligada'}")
    for relativo, esperado in manifesto["arquivos"].items():
        arquivo = RAIZ / relativo
        if not arquivo.is_file():
            print(f"apagado: {relativo}")
        elif resumo(arquivo.read_bytes()) != esperado:
            print(f"ajustado neste produto: {relativo}")
    return [f"conflito de atualização por resolver: {p.relative_to(RAIZ).as_posix()}"
            for pasta in ("fabrica", ".claude", ".agents", ".github") for p in sorted((RAIZ / pasta).rglob("*.novo"))]


def main():
    for fluxo in (sys.stdout, sys.stderr):
        fluxo.reconfigure(encoding="utf-8")
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    comandos = parser.add_subparsers(dest="comando", required=True)
    c = comandos.add_parser("instalar")
    c.add_argument("destino", type=Path)
    c.add_argument("--ci", action="store_true", help="instala também a verificação no GitHub Actions")
    c = comandos.add_parser("novo")
    c.add_argument("destino", type=Path)
    c.add_argument("--nome", required=True, help="nome do produto, como MinhaLoja")
    c.add_argument("--linguagem", required=True, choices=sorted(PRODUTO))
    c = comandos.add_parser("trava")
    c.add_argument("acao", choices=["ligar", "desligar"])
    c = comandos.add_parser("contraste")
    c.add_argument("cor")
    c.add_argument("fundo")
    comandos.add_parser("versao")
    comandos.add_parser("pacote")
    c = comandos.add_parser("demanda")
    c.add_argument("spec", type=Path)
    c = comandos.add_parser("pr")
    c.add_argument("--base", required=True)
    c.add_argument("--raiz", type=Path, default=RAIZ, help="repositório a conferir")
    args = parser.parse_args()

    if args.comando == "instalar":
        problemas = instalar(args.destino, args.ci)
    elif args.comando == "novo":
        problemas = novo_produto(args.destino, args.nome, args.linguagem)
    elif args.comando == "trava":
        problemas = comando_trava(args.acao)
        if not problemas:
            return 0
    elif args.comando == "contraste":
        mostrar_contraste(args.cor, args.fundo)
        return 0
    elif args.comando == "versao":
        problemas = mostrar_versao()
        if not problemas:
            return 0
    elif args.comando == "pacote":
        problemas = conferir_pacote(RAIZ)
    elif args.comando == "demanda":
        problemas = (conferir_demanda(args.spec, RAIZ) if args.spec.is_file()
                     else [f"spec não encontrada: {args.spec}"])
    else:
        problemas = conferir_pr(args.raiz.resolve(), args.base)

    for problema in problemas:
        print(f"- {problema}")
    print(f"REPROVADO: {len(problemas)} pendência(s)" if problemas else "APROVADO")
    return 1 if problemas else 0


if __name__ == "__main__":
    sys.exit(main())
