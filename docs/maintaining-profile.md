# Manutenção do perfil

O repositório FilipeBandeira/FilipeBandeira fornece o README exibido no perfil do GitHub.

- Atualize o README.md para alterar descrições, links e tecnologias; mantenha a distinção entre experiência, projeto acadêmico e estudo.
- Vincule o site de portfólio somente após confirmar que o endereço definitivo está publicado.
- Não copie código, dados ou telas internas da SEFAZ-RN para este repositório.
- Não apresente repositórios privados com links de acesso público.
- docs/portfolio-settings.md registra o estado de setembro de 2026; partes do planejamento ficaram desatualizadas com projetos publicados depois.

## Arte

Os SVGs originais são gerados por scripts/build_assets.py e versionados em assets/profile. O README segue a composição de seções do perfil de referência indicado pelo titular, mas os desenhos e textos foram criados para Filipe. O cabeçalho tem gradiente de cor animado e revelação progressiva; os cards têm brilho em movimento, e o rodapé tem uma onda discreta. São animações SVG embutidas: não há JavaScript, imagens remotas ou dependência de servidor.

Para atualizar textos, cores ou movimento, edite o script e execute:

```sh
python3 scripts/build_assets.py
```

O script usa a biblioteca padrão do Python. Verifique os SVGs nos temas claro e escuro do GitHub e em tela estreita. Leitores que não reproduzem animações ainda exibem os textos estáticos; descrições alternativas estão no README.

## Estatísticas

O README não fixa totais de commits ou contribuições. O calendário nativo do GitHub aparece abaixo do README e é vinculado na seção de atividade. O painel nessa seção é ilustrativo, sem valores numéricos. Não há dependência de serviços externos de imagem, tokens ou workflows programados.

## Fontes desta revisão

- READMEs de domino-project, Sistema_De_Agendamentos_De_Avaliacoes_Imobiliaria, projeto-blog-angular, Lista_Encadeadas_Java e projeto-BuzzFeed-angular.
- Notebook público seguranca-informacao-garak-red-teaming.
- Experiência e formação fornecidas pelo titular na solicitação.

Os cards são peças gráficas originais, e não capturas de tela das aplicações.
