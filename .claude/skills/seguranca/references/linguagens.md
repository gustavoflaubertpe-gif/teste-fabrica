# Sinais de falha por linguagem

Sinal não é achado. Só vira achado quando há caminho da entrada externa até ele.

| Falha | C# | Java | TypeScript, Node | Python | PHP | Go |
| --- | --- | --- | --- | --- | --- | --- |
| Injeção de SQL | `FromSqlRaw`, `CommandText` montado | `createNativeQuery` ou `Statement` com texto montado | `$queryRawUnsafe`, `sql.raw`, texto em `query()` | `text()`, `raw()`, `execute(f"...")` | `DB::raw`, `whereRaw`, `query()` com variável | `fmt.Sprintf` dentro de `Query` |
| Comando do sistema | `Process.Start` | `Runtime.exec`, `ProcessBuilder` com shell | `exec`, `spawn` com `shell: true` | `shell=True`, `os.system` | `exec`, `shell_exec`, crase | `exec.Command("sh", "-c", ...)` |
| Executar dado | `BinaryFormatter`, `TypeNameHandling` | `ObjectInputStream`, SpEL com entrada | `eval`, `new Function`, `vm` | `pickle`, `eval`, `yaml.load` | `unserialize`, `eval` | `template.HTML` com entrada |
| Script na página | `MarkupString`, `Html.Raw` | `th:utext` | `dangerouslySetInnerHTML`, `v-html`, `innerHTML` | `mark_safe`, `\|safe` | `{!! !!}`, `echo` sem escape | `text/template` em HTML |
| Caminho de arquivo | `Path.Combine` com nome externo | `new File(base, nome)` | `path.join` com entrada | `open(base + nome)` | `include` com variável | `filepath.Join` com entrada; prefira `os.Root` |
| Campo interno alterado | Entidade no corpo da requisição | Entidade JPA no `@RequestBody` | `update(req.body)`, espalhar objeto | `Model(**dados)`, `fields = "__all__"` | `$guarded = []`, `request->all()` | Decodificar direto na estrutura do banco |
| Aleatório previsível | `Random` | `java.util.Random` | `Math.random` | `random` | `rand`, `mt_rand` | `math/rand` |
| Modo de depuração | `UseDeveloperExceptionPage` | Actuator aberto | pilha na resposta | `DEBUG=True` | `APP_DEBUG=true` | `pprof` exposto |
| TLS desligado | `ServerCertificateCustomValidationCallback` sempre verdadeiro | `TrustManager` vazio | `rejectUnauthorized: false` | `verify=False` | `CURLOPT_SSL_VERIFYPEER` falso | `InsecureSkipVerify` |

Em C e C++, acrescente limite de memória: `strcpy`, `sprintf`, conta de tamanho que estoura, uso depois de liberar. Em Rust, leia todo `unsafe`.

## Ferramentas

| Para | Ferramenta |
| --- | --- |
| Padrões no código, várias linguagens | Semgrep, CodeQL |
| Segredo no repositório e no histórico | Gitleaks |
| Dependência vulnerável | A da linguagem, em `fabrica/padroes/`; OSV-Scanner para todas |
| Imagem de contêiner e infraestrutura | Trivy |

Ferramenta ajuda a achar. Ela não entende posse de registro nem regra de negócio, que são as falhas mais comuns. Leia essas à mão.

## OWASP Top 10, edição de 2025

| Item | Pergunta para a mudança |
| --- | --- |
| Controle de acesso | Outro usuário alcança isto? |
| Configuração | Algo ficou aberto, padrão ou em depuração? |
| Cadeia de fornecimento | De onde veio o pacote novo, e a versão está travada? |
| Criptografia | O que é sensível está protegido no caminho e guardado? |
| Injeção | Algum texto externo vira código, consulta ou página? |
| Desenho inseguro | O fluxo permite abuso mesmo sem defeito? |
| Autenticação | Há limite de tentativa, expiração e redefinição segura? |
| Integridade | Atualização, pipeline e dado recebido são conferidos? |
| Registro e alerta | Alguém saberia do ataque? |
| Condição excepcional | O erro falha fechado, sem liberar acesso? |

## Produto que usa IA

- Texto de usuário, arquivo ou página pode conter instrução. O modelo não é barreira de permissão.
- A ferramenta que o modelo chama age com a permissão do usuário, conferida no servidor.
- Ação que apaga, paga ou envia pede confirmação da pessoa.
- Saída do modelo é entrada externa: valide antes de executar, gravar ou mostrar.
- Dado pessoal enviado ao fornecedor precisa de finalidade e contrato.
