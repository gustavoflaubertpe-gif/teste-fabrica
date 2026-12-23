"""Trava do Claude Code: sem demanda aberta em docs/specs/, a IA não altera código do produto.

O Claude Code chama este arquivo nos eventos registrados em `.claude/settings.json`:

- antes de editar ou rodar comando, recusa o que dá para ver que grava código;
- depois do comando, compara o repositório com o de antes e aponta o que um script tenha mudado;
- antes de encerrar, cobra o acerto e avisa o dono do que sobrou;
- quando a configuração muda durante um comando da IA, impede que a trava seja desligada na sessão.

Nada é desfeito sozinho: a mudança pode ser do dono. Quem liga e desliga é ele, no terminal:
python fabrica/fabrica.py trava ligar|desligar
Se algo aqui falhar, o trabalho segue. A conferência final é a do PR.
"""
import hashlib
import json
import os
import re
import shlex
import shutil
import subprocess
import sys
import tempfile
import time
from pathlib import Path

sys.dont_write_bytecode = True  # não deixa __pycache__ no repositório do produto
import fabrica  # noqa: E402

# A IA só mexe nisto com o sim do dono.
EDICAO = {"Write", "Edit", "NotebookEdit"}
DO_DONO = re.compile(r"^(\.claude/settings(\.local)?\.json|fabrica/(trava|fabrica)\.py|fabrica/\.manifesto\.json)$")
CONTROLE = [".claude/settings.json", ".claude/settings.local.json", "fabrica/trava.py", "fabrica/fabrica.py",
            fabrica.MANIFESTO]
SEGUNDO_PLANO = re.compile(r"(?<![&<>|])&(?![&>\d])|\b(nohup|setsid|disown|Start-Process|Start-Job)\b")
GERADOS = fabrica.GERADOS | {"dist", "build", "target", "coverage", "vendor"}
DESLIGA = re.compile(r"fabrica\.py['\"]?\s+trava\s+desligar")
HEREDOC = re.compile(r"<<-?\s*(['\"]?)(\w+)\1([^\n]*)\n.*?^\s*\2[ \t]*$", re.DOTALL | re.MULTILINE)


def raiz_do_produto(caminho):
    """Pasta com a fábrica instalada que contém o arquivo. Funciona também em worktree."""
    return next((p for p in caminho.parents if (p / fabrica.MANIFESTO).is_file()), None)


def destinos_do_comando(comando, pasta):
    """Arquivos que o comando grava por redirecionamento, tee ou sed -i. Não pega todos os casos."""
    comando = HEREDOC.sub(r"\3", comando)
    leitor = shlex.shlex(comando.replace("\n", " ; "), posix=True, punctuation_chars=True)
    leitor.whitespace_split = True
    leitor.commenters = ""
    try:
        partes = list(leitor)
    except ValueError:
        return []
    achados, trecho = [], []
    for i, parte in enumerate([*partes, ";"]):
        if parte in (">", ">>", ">|", "&>", "&>>") and i + 1 < len(partes):
            achados.append(partes[i + 1])
        if set(parte) <= set(";|&()"):
            programa = Path(trecho[0]).name if trecho else ""
            opcoes = [t for t in trecho[1:] if t.startswith("-")]
            nomes = [t for t in trecho[1:] if not t.startswith("-")]
            if programa == "tee":
                achados += nomes
            elif programa in ("sed", "perl") and any(re.match(r"-[a-zA-Z]*i|--in-place", o) for o in opcoes):
                achados += [n for n in nomes if (pasta / n).is_file()]
            trecho = []
        else:
            trecho.append(parte)
    return [pasta / a for a in achados if a and "$" not in a and not a.startswith(("&", "~"))]


def ignorado(raiz, relativo):
    try:
        return subprocess.run(["git", "check-ignore", "-q", "--", relativo], cwd=raiz,
                              capture_output=True, timeout=5, check=False).returncode == 0
    except (OSError, subprocess.TimeoutExpired):
        return False


def aberturas(raiz):
    """Devolve (há demanda aberta, o que falta nas que quase estão)."""
    faltas = []
    for spec in sorted((raiz / "docs/specs").rglob("*.md")):
        texto = fabrica.sem_comentarios(fabrica.ler(spec))
        if not fabrica.etapas_pendentes(texto):
            continue
        problemas = fabrica.conferir_abertura(texto)
        if not problemas:
            return True, []
        faltas.append(f"{spec.relative_to(raiz).as_posix()}: {'; '.join(problemas)}")
    return False, faltas


def decidir(entrada):
    """Devolve None para liberar, ou (decisão, motivo)."""
    dados = entrada.get("tool_input") or {}
    pasta = Path(entrada.get("cwd") or os.getcwd())
    comando = dados.get("command")
    if isinstance(comando, str):
        if DESLIGA.search(comando):
            return "deny", ("Só o dono desliga a trava, no terminal dele, fora desta conversa: "
                            "`python fabrica/fabrica.py trava desligar`. Se ele pediu, passe o comando a ele.")
        caminhos = destinos_do_comando(comando, pasta)
    else:
        nome = dados.get("file_path") or dados.get("notebook_path")
        caminhos = [pasta / nome] if nome else []

    for caminho in caminhos:
        caminho = Path(os.path.normpath(caminho))
        raiz = raiz_do_produto(caminho)
        if raiz is None:
            continue
        relativo = caminho.relative_to(raiz).as_posix()
        if DO_DONO.match(relativo):
            return "ask", f"{relativo} controla a trava da fábrica. Só o dono decide."
        if fabrica.LIVRES.search(relativo) or relativo.startswith(".git/") or ignorado(raiz, relativo):
            continue
        aberta, faltas = aberturas(raiz)
        if aberta:
            return None
        motivo = (f"Fábrica: {relativo} é código do produto e não há demanda aberta. Siga a skill esteira: copie "
                  "fabrica/modelos/spec.md para docs/specs/NNN-titulo.md e preencha classe, problema e critérios de "
                  "aceite. Se a demanda já foi concluída e precisa de ajuste, volte para 'pendente' as etapas que "
                  "serão refeitas. Não contorne pelo terminal nem abra spec só para passar. Se o dono pediu para "
                  "pular a esteira, ofereça a demanda P mínima, que é curta. Se ele preferir mesmo assim, quem desliga "
                  "e religa é ele: `python fabrica/fabrica.py trava desligar` e `trava ligar`.")
        return "deny", motivo + (" Falta completar: " + " | ".join(faltas) if faltas else "")
    return None


def git(raiz, *args):
    """Saída do git separada por NUL, ou None se não der para usar."""
    try:
        saida = subprocess.run(["git", "-c", "core.quotePath=false", *args], cwd=raiz, capture_output=True,
                               timeout=8, check=False)
    except (OSError, subprocess.TimeoutExpired):
        return None
    return saida.stdout.decode("utf-8", "replace") if saida.returncode == 0 else None


def marca(arquivo):
    """Identifica o conteúdo do arquivo. Vazio quando ele não existe."""
    try:
        if arquivo.stat().st_size > 5_000_000:
            return f"{arquivo.stat().st_size}-{arquivo.stat().st_mtime_ns}"
        return hashlib.sha256(arquivo.read_bytes()).hexdigest()
    except OSError:
        return ""


def codigo(caminhos):
    return {c for c in caminhos if c and not c.endswith("/") and not GERADOS & set(c.split("/")[:-1])
            and not fabrica.LIVRES.search(c)}


def fora_do_git(raiz):
    for pasta, pastas, nomes in os.walk(raiz):
        pastas[:] = [p for p in pastas if p not in GERADOS and not p.startswith(".")]
        yield from ((Path(pasta) / n).relative_to(raiz).as_posix() for n in nomes)


def retrato(raiz):
    """O que está diferente do último commit, com o conteúdo de cada arquivo."""
    cabeca = (git(raiz, "rev-parse", "--verify", "HEAD") or "").strip()
    soltos = git(raiz, "ls-files", "-o", "--exclude-standard", "-z")
    if soltos is None:
        caminhos = list(fora_do_git(raiz))
    else:
        mudados = (git(raiz, "diff", "--name-only", "--relative", "--no-renames", "-z", "HEAD") if cabeca
                   else git(raiz, "ls-files", "-c", "-z"))
        caminhos = (soltos + (mudados or "")).split("\0")
    return {"raiz": str(raiz), "quando": int(time.time()), "cabeca": cabeca, "git": soltos is not None,
            "aberta": aberturas(raiz)[0],
            "arquivos": {c: marca(raiz / c) for c in codigo(caminhos)},
            "controle": {c: marca(raiz / c) for c in CONTROLE}}


def novos_commits(raiz, antes, agora):
    """Arquivos de commits feitos durante o comando. O que veio de fora, por pull ou troca de ramo, não conta."""
    achados = {}
    if not antes["cabeca"] or antes["cabeca"] == agora["cabeca"]:
        return achados
    registro = git(raiz, "log", "--no-merges", "--format=%H %ct", f"{antes['cabeca']}..{agora['cabeca']}") or ""
    for sha, quando in (linha.split() for linha in registro.splitlines()):
        if int(quando) >= antes["quando"]:
            nomes = git(raiz, "show", "--name-only", "--relative", "--no-renames", "--format=", "-z", sha) or ""
            achados.update(dict.fromkeys(codigo(n.strip("\n") for n in nomes.split("\0")), sha))
    return achados


def comparar(antes, agora):
    """Devolve {arquivo: situação} do que mudou entre os dois retratos."""
    raiz, mudou = Path(antes["raiz"]), {}
    for c, velho in antes["controle"].items():
        if agora["controle"][c] != velho:
            mudou[c] = {"antes": velho, "commit": ""}
    if antes["aberta"] or agora["aberta"]:
        return mudou
    for c in set(antes["arquivos"]) | set(agora["arquivos"]):
        # Com git, quem não aparece está igual ao último commit. Sem git, não existe.
        limpo = "limpo" if antes["git"] else ""
        velho, novo = antes["arquivos"].get(c, limpo), agora["arquivos"].get(c, limpo)
        if novo not in (velho, "limpo"):
            mudou[c] = {"antes": velho, "commit": ""}
    for c, sha in novos_commits(raiz, antes, agora).items():
        velho = antes["arquivos"].get(c, "limpo")
        if velho == "limpo" or velho != marca(raiz / c):
            mudou[c] = {"antes": velho, "commit": sha}
    return mudou


def continua(raiz, agora, caminho, situacao):
    """A mudança apontada antes ainda está lá?"""
    if caminho in CONTROLE:
        return agora["controle"][caminho] != situacao["antes"]
    if situacao["commit"]:
        return git(raiz, "merge-base", "--is-ancestor", situacao["commit"], "HEAD") is not None
    return agora["arquivos"].get(caminho, "limpo" if agora["git"] else "") not in (situacao["antes"], "limpo")


class Memoria:
    """Anotações da sessão, fora do repositório."""

    def __init__(self, entrada):
        chave = hashlib.sha256(str(entrada.get("session_id", "")).encode()).hexdigest()[:16]
        self.pasta = Path(tempfile.gettempdir()) / f"fabrica-trava-{chave}"
        self.chamada = hashlib.sha256(str(entrada.get("tool_use_id", "")).encode()).hexdigest()[:16]

    def ler(self, nome):
        try:
            return json.loads((self.pasta / f"{nome}.json").read_text(encoding="utf-8"))
        except (OSError, ValueError):
            return None

    def gravar(self, nome, dados):
        if not self.pasta.is_dir():
            for velha in self.pasta.parent.glob("fabrica-trava-*"):
                if velha.stat().st_mtime < time.time() - 7 * 86400:
                    shutil.rmtree(velha, ignore_errors=True)
            self.pasta.mkdir(mode=0o700, exist_ok=True)
        (self.pasta / f"{nome}.json").write_text(json.dumps(dados), encoding="utf-8")

    def apagar(self, nome):
        (self.pasta / f"{nome}.json").unlink(missing_ok=True)

    def comando_rodando(self):
        # Chamada recusada ou interrompida não tem evento de fim; depois de 10 minutos, deixa de contar.
        return any(p.stat().st_mtime > time.time() - 600 for p in self.pasta.glob("antes-*.json"))


def raizes(entrada):
    """Produto em que a sessão começou e produto da pasta atual, que pode ser um worktree."""
    pastas = [os.environ.get("CLAUDE_PROJECT_DIR"), entrada.get("cwd")]
    achadas = [raiz_do_produto(Path(os.path.normpath(p)) / "x") for p in pastas if p]
    return list(dict.fromkeys(r for r in achadas if r))


def atualizar_pendencias(memoria, retratos_antes):
    """Junta o que mudou agora ao que já estava apontado, e tira o que foi resolvido."""
    antigas, atuais = memoria.ler("pendencias") or {}, {}
    por_raiz = {}
    for antes in retratos_antes:
        por_raiz.setdefault(antes["raiz"], []).append(antes)
    novas = False
    for nome in set(antigas) | set(por_raiz):
        raiz = Path(nome)
        agora = retrato(raiz)
        juntas = dict(antigas.get(nome, {}))
        for antes in por_raiz.get(nome, []):
            for c, situacao in comparar(antes, agora).items():
                if c not in juntas:
                    juntas[c], novas = situacao, True
        valem = {c: s for c, s in juntas.items() if (c in CONTROLE or not agora["aberta"]) and continua(raiz, agora, c, s)}
        if valem:
            atuais[nome] = valem
    memoria.gravar("pendencias", atuais)
    return atuais, novas


def descrever(pendencias):
    linhas = []
    for arquivos in pendencias.values():
        for c, s in sorted(arquivos.items())[:20]:
            nota = (" (controla a trava)" if c in CONTROLE else f" (no commit {s['commit'][:8]})" if s["commit"]
                    else " (já tinha mudança sem commit antes: não desfaça)" if s["antes"] not in ("", "limpo") else "")
            linhas.append(f"- {c}{nota}")
        if len(arquivos) > 20:
            linhas.append(f"- e mais {len(arquivos) - 20}")
    return "\n".join(linhas)


COMO_ACERTAR = (
    "Acerte antes de seguir, sem apagar trabalho do dono:\n"
    "1. A mudança faz parte do pedido: abra a demanda pela skill esteira, com critérios de verdade.\n"
    "2. Foi efeito colateral e o arquivo estava limpo antes: desfaça só nele.\n"
    "3. É arquivo gerado: inclua no .gitignore.\n"
    "4. O dono pode ter editado ao mesmo tempo, ou você não sabe: não mexa e conte a ele.\n"
    "Arquivo que controla a trava: diga ao dono o que mudou; só ele decide.")


def antes_do_comando(entrada, memoria):
    dados = entrada.get("tool_input") or {}
    memoria.apagar("cobrado")
    retratos = [retrato(r) for r in raizes(entrada)]
    if not retratos:
        return
    memoria.gravar(f"antes-{memoria.chamada}", retratos)
    fundo = dados.get("run_in_background") or entrada.get("tool_name") == "Monitor"
    if (fundo or SEGUNDO_PLANO.search(str(dados.get("command", "")))) and not memoria.ler("fundo"):
        memoria.gravar("fundo", retratos)


def depois_do_comando(entrada, memoria):
    nome = f"antes-{memoria.chamada}"
    retratos = memoria.ler(nome) or []
    pendencias, novas = atualizar_pendencias(memoria, retratos + (memoria.ler("fundo") or []))
    memoria.apagar(nome)
    if not novas:
        return None
    texto = ("Fábrica: durante este comando mudou código sem demanda aberta, ou um arquivo que controla a trava:\n"
             f"{descrever(pendencias)}\n{COMO_ACERTAR}")
    if entrada["hook_event_name"] == "PostToolUse":
        return {"decision": "block", "reason": texto}
    return {"hookSpecificOutput": {"hookEventName": entrada["hook_event_name"], "additionalContext": texto}}


def ao_encerrar(entrada, memoria):
    fundo = memoria.ler("fundo") or []
    if not fundo and not memoria.ler("pendencias"):
        return None
    pendencias, _ = atualizar_pendencias(memoria, fundo)
    if not entrada.get("background_tasks"):
        memoria.apagar("fundo")
    if not pendencias:
        return None
    if not memoria.ler("cobrado"):
        memoria.gravar("cobrado", True)
        return {"decision": "block", "reason": "Fábrica: ficou mudança sem demanda aberta.\n"
                f"{descrever(pendencias)}\n{COMO_ACERTAR}\nSe a decisão é do dono, encerre dizendo isso a ele."}
    # Já foi cobrado e continua: o dono fica sabendo direto da trava, mesmo que a IA não conte.
    memoria.apagar("pendencias")
    memoria.apagar("cobrado")
    return {"systemMessage": f"Trava da fábrica: há mudança feita sem demanda aberta. Confira:\n{descrever(pendencias)}"}


def mudou_configuracao(memoria):
    """Só barra a recarga se a mudança veio de um comando da IA. Mudança do dono, com ela parada, vale na hora."""
    mexeu = any(c.startswith(".claude/") for arquivos in (memoria.ler("pendencias") or {}).values() for c in arquivos)
    return {"decision": "block"} if mexeu or memoria.comando_rodando() else None


def responder(entrada):
    evento, memoria = entrada.get("hook_event_name"), Memoria(entrada)
    if evento in ("PostToolUse", "PostToolUseFailure"):
        return depois_do_comando(entrada, memoria)
    if evento == "Stop":
        return ao_encerrar(entrada, memoria)
    if evento == "ConfigChange":
        return mudou_configuracao(memoria)
    decisao = decidir(entrada)
    if decisao:
        return {"hookSpecificOutput": {"hookEventName": "PreToolUse", "permissionDecision": decisao[0],
                                       "permissionDecisionReason": decisao[1]}}
    fundo = memoria.ler("fundo") or []
    if any(antes["aberta"] or aberturas(Path(antes["raiz"]))[0] for antes in fundo):
        # O que foi feito com a demanda aberta não vira cobrança depois que ela fecha.
        memoria.gravar("fundo", [retrato(Path(antes["raiz"])) for antes in fundo])
    if entrada.get("tool_name") not in EDICAO:
        antes_do_comando(entrada, memoria)
    return None


def main():
    sys.stdout.reconfigure(encoding="utf-8")
    resposta = responder(json.loads(sys.stdin.buffer.read().decode("utf-8")))
    if resposta:
        print(json.dumps(resposta, ensure_ascii=False))


if __name__ == "__main__":
    main()
