# Padrão PHP e Laravel

Leia antes `comum.md`. Conferido em 22/12/2026.

**Bom para:** site com conteúdo, loja virtual, sistema de cadastro, hospedagem simples e barata, equipe pequena que precisa entregar rápido.
**Ruim para:** tempo real em grande escala, processamento longo, aplicativo de celular.

## Base

| Tema | Padrão | Por quê |
| --- | --- | --- |
| Versão | PHP 8.5, suporte ativo até dezembro de 2027 e segurança até 2029 | A 8.6 é recente; a 8.2 encerra em dezembro de 2026 |
| Framework | Laravel 13, segurança até março de 2028 | Login, fila, e-mail e migração prontos |
| Loja ou blog prontos | WordPress com WooCommerce, se o padrão atender | Construir loja do zero raramente compensa |
| Tipos | `declare(strict_types=1)` e PHPStan (Larastan no Laravel) | Faz o papel do compilador |
| Formato | Pint | |
| Testes | Pest, ou PHPUnit se o produto já usa | |

## Comandos

| Para | Comando |
| --- | --- |
| Criar | `composer create-project laravel/laravel loja` |
| Instalar | `composer install` |
| Tipos | `vendor/bin/phpstan analyse` |
| Lint | `vendor/bin/pint --test` |
| Testes | `php artisan test`, ou `vendor/bin/pest` fora do Laravel |
| Vulnerabilidades | `composer audit` |

## Regra e resultado

```php
public function cancelar(): void
{
    if ($this->situacao !== Situacao::Aberto) {
        throw new NaoPodeCancelar('Só pedido aberto pode ser cancelado.');
    }
    $this->situacao = Situacao::Cancelado;
}
```

## Cuidados

- Comparação com `===`. A dupla converte tipos e engana.
- Situação é `enum`, não texto solto.
- Dinheiro em centavos inteiros ou BCMath.
- Laravel: declare `$fillable`; use Form Request para validar e Policy para posse. `$request->all()` direto no `create` permite alterar campo interno.
- Eloquent: `with()` contra N+1. Ligue `Model::shouldBeStrict()` fora de produção.
- `DB::raw` e `whereRaw` com texto externo são injeção.
- Em Blade, `{{ }}` protege e `{!! !!}` não.
- `APP_DEBUG=false` em produção. Só a pasta `public/` fica exposta.
- Tarefa demorada vai para a fila.
- Senha com `password_hash` ou `Hash::make`.
