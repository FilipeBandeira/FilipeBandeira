# Manutenção do perfil

Este repositório contém o README exibido em [github.com/FilipeBandeira](https://github.com/FilipeBandeira). As descrições dos projetos institucionais são públicas e conceituais; não publique código, dados ou capturas internas.

## Composição e animações

O README usa Markdown e SVG para reproduzir a estrutura visual solicitada: cabeçalho com gradiente e texto rotativo, títulos em estilo de terminal, cards com feixe de luz, indicadores pulsantes, três cartões de trajetória, quatro gráficos e rodapé com ondas. O código do gerador foi escrito para este repositório. O SVG oferece movimento sem executar JavaScript no README do GitHub.

Para modificar textos, cores ou animações, edite e execute:

```sh
python3 scripts/build_assets.py
```

O script usa apenas a biblioteca padrão do Python. O README aponta para os SVGs versionados em `assets/profile`. Os ícones de tecnologias e os botões dependem de `skillicons.dev` e `shields.io`, respectivamente.

## Estatísticas

`scripts/build_stats.py` consulta a API GraphQL oficial do GitHub e gera `stats.svg`, `langs.svg`, `heatmap.svg` e `heatmap-3d.svg`. O workflow `.github/workflows/profile-stats.yml` roda uma vez ao dia ou manualmente, publica os SVGs quando há mudanças e usa o `GITHUB_TOKEN` temporário do próprio GitHub apenas para gravar no repositório.

Configure o segredo de repositório `METRICS_TOKEN` na interface **Settings → Secrets and variables → Actions**. Ele é lido somente em memória pelo processo que consulta a API. Nunca insira o valor no README, em um commit, em uma URL ou no chat.

Para reproduzir o calendário com contribuições privadas sem acesso ao código de repositórios privados, um token pessoal **classic** com apenas o escopo `read:user` é o ponto de partida. O script consulta apenas metadados de repositórios públicos para as linguagens e a contagem de repositórios. Um token com acesso diferente pode retornar contagens diferentes; confirme no primeiro workflow se as contribuições privadas estão incluídas. Não conceda o escopo amplo `repo` apenas para este perfil.

Os quatro painéis versionados inicialmente foram gerados de dados **públicos** em 23/12/2026 com `python3 scripts/public_preview.py`. Os símbolos `—` indicam totais históricos e commits ainda não consultados com token. Depois de configurar o segredo e executar o workflow com sucesso, os quatro SVGs são atualizados automaticamente.

**Definições:** contribuições e commits vêm da coleção anual do GitHub desde a criação da conta; “último ano” é a janela de aproximadamente 365 dias terminada na execução; repositórios contam projetos públicos próprios, inclusive forks; o gráfico de linguagens exclui forks e dá o mesmo peso a cada repositório próprio com código. Linguagem identificada por bytes de código não mede proficiência. Calendário privado, quando incluído pela API, apresenta apenas totais diários sem nomes ou arquivos. O horário diário é aproximado e pode variar na execução agendada do GitHub Actions.

Para testar o coletor localmente, forneça `GH_TOKEN` no ambiente de execução sem salvá-lo em arquivo. No GitHub Actions ele virá do segredo `METRICS_TOKEN`.

## Fontes das descrições

As descrições dos projetos públicos foram conferidas nos repositórios indicados pelo titular: dominó com IA, segurança com Garak, agendamentos imobiliários, blog Angular, listas encadeadas Java e quiz Angular. A formação e a experiência profissional foram fornecidas pelo titular. O site de portfólio e um currículo em PDF não foram vinculados porque não foi confirmado um endereço publicado ou uma versão para divulgação.
