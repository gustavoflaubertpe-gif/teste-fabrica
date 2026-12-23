# Hospedar, empacotar e observar

Produto que já tem hospedagem continua nela. Preço e plano mudam: confira no site do fornecedor antes de recomendar.

## Onde rodar

| Situação | Escolha | Por quê |
| --- | --- | --- |
| Site estático | Cloudflare Pages, Netlify, GitHub Pages | Barato e sem servidor |
| Next.js e parecidos | Vercel, ou contêiner | Integração pronta |
| Sistema pequeno, uma pessoa cuida | Plataforma gerenciada: Render, Railway, Fly.io, Azure App Service | Ela cuida de servidor e certificado |
| PHP simples | Hospedagem compartilhada, ou Laravel Forge | Custo baixo |
| Custo fixo, alguém sabe cuidar de Linux | Servidor virtual com Docker Compose | Barato, mas atualização e backup são seus |
| Uso irregular, tarefa curta | Funções: AWS Lambda, Azure Functions, Cloud Run | Paga pelo uso |
| Muitos serviços e equipe dedicada | Kubernetes gerenciado | Só com quem cuide dele |
| Dado que não pode sair da empresa | Servidor próprio | Exige equipe |

O banco, sempre que possível, em serviço gerenciado com backup automático.

## Contêiner

- Construção em duas etapas: compila em uma, roda em outra menor.
- Imagem base oficial, com versão fixa. Atualize com frequência.
- Usuário sem privilégio. Nenhum segredo na imagem, nem em argumento de construção.
- Copie o arquivo de trava e instale antes de copiar o código, para aproveitar o cache.
- O processo recebe o sinal de encerrar e termina o que está fazendo.
- Verificação de saúde separada em "estou vivo" e "posso receber tráfego".

| Linguagem | Imagem final | Cuidado |
| --- | --- | --- |
| C# | `mcr.microsoft.com/dotnet/aspnet`, variante chiseled | Já traz o usuário `app` |
| Java | JRE da Eclipse Temurin | Memória da JVM segue o limite do contêiner; ajuste a porcentagem |
| Node | `node`, variante slim | Só dependências de produção; inicie com `node`, não com `npm` |
| Python | `python`, variante slim | Alpine costuma obrigar a compilar pacote |
| Go, Rust | distroless ou `scratch` | Inclua certificados e fuso horário |
| PHP | `php` com FPM, ou FrankenPHP | OPcache ligado; só `public/` exposta |

## Estratégia de publicação

| Estratégia | Quando |
| --- | --- |
| Trocar gradualmente | Padrão. Versão nova e antiga convivem, então o banco atende as duas |
| Dois ambientes e troca | Reversão imediata vale o custo dobrado |
| Para uma parte dos usuários | Muito tráfego e mudança arriscada |
| Chave para ligar a função | Publicar sem liberar. Remova a chave depois |

## Observar

OpenTelemetry existe para todas as linguagens deste pacote e evita prender o código a um fornecedor. Comece com log estruturado, captura de erro (Sentry ou parecido) e um monitor externo que chama a rota de saúde. Rastreio entre serviços só faz sentido com mais de um.

Defina um objetivo por serviço, como "99,5% das requisições sem erro no mês". Quando a margem acaba, a próxima demanda é estabilidade.

## Backup

Três cópias, uma fora do fornecedor. Restauração testada com data. Anote quanto dado se perde e quanto demora para voltar.
