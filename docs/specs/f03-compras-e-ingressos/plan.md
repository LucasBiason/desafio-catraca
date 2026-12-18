# Plano de implementação — F03 — Vagas, compras e ingressos

## Dependências

F01 fornece principal e sessão. F02 fornece linha do evento, titular e validadores de edição. O aceite de domínio ocorre antes da abertura das branches de F04 e F05. Os cenários X05, X08 e X09 que exigem respostas HTTP ou painel são repetidos após integração. Aguardar validação do responsável pelo produto ao concluir cada fase.

## Passos de implementação

### SI01.1 — Reservar uma vaga e conservar o preço

- Tipo: comportamento
- Depende de: F01 e F02 integradas com identidades, ACL e evento publicado.
- Ações: Criar migração e operações transacionais de reserva, disponibilidade e guarda de edição. Implementar validação de dados e valor histórico.
- Testes: Tentar compra em rascunho e após publicação, reduzir capacidade abaixo da ocupação e repetir com preço maior. Induzir rollback após inserção antes do commit e verificar ausência de reserva e de trabalho órfão.
- Critérios: F03-AC01, F03-AC02.

### SI02.1 — Disputar a última vaga sem sobrevenda

- Tipo: comportamento
- Depende de: SI01.1.
- Ações: Aplicar lock por evento e atualizar a vitrine com a contagem compartilhada.
- Testes: Iniciar duas conexões na última vaga. Rodar as duas rajadas pelo serviço e comparar contagens. Confrontar a API real e o painel na onda seguinte.
- Critérios: F03-AC03, NFR02-AC01, NFR02-AC02.

### SI03.1 — Concluir e recuperar pagamentos simulados

- Tipo: comportamento
- Depende de: SI01.1.
- Ações: Persistir o trabalho com a reserva no Backend. Acrescentar adaptador privado de consulta e resultado idempotente e um serviço Agente com imagem própria, cliente HTTP e política de simulação.
- Testes: Medir as janelas reais. Verificar isolamento do banco e indisponibilidade da interface privada no proxy. Interromper somente o Agente antes de vencer uma reserva, reativá-lo e observar uma transição. Repetir o resultado, tentar divergência e conferir o retorno tardio após cancelamento.
- Critérios: F03-AC04, NFR02-AC03.

### SI04.1 — Consultar o histórico com isolamento

- Tipo: comportamento
- Depende de: SI01.1 e SI03.1.
- Ações: Ligar compra web no detalhe de F02, validação antifalsificação e histórico à sessão. Após retorno do login, permitir o formulário somente ao participante com vagas. Encaminhar compra bem-sucedida aos ingressos. Restringir projeções web e projeções para o parceiro. Sanitizar validação e diagnósticos.
- Testes: Cadastrar duas contas e comprar com e-mails coincidentes nos dois canais. Tentar acessar histórico alheio, inspecionar cadastro e varrer respostas, dados e diagnósticos com cartões de teste. Exercitar a jornada integral pelo evento para visitante e conta nova e conferir a ausência de compra direta para visitante ou organizador.
- Critérios: F03-AC05, F03-AC07, F03-SEC01, F03-SEC02, NFR03-AC01, NFR03-AC02, NFR03-AC03, NFR03-AC04.

### SI05.1 — Operar o evento de forma atômica

- Tipo: comportamento
- Depende de: SI02.1, SI03.1 e SI04.1.
- Ações: Fornecer cancelamento, check-in único, consulta e métricas para F05. Preservar código e dados históricos nos estados terminais.
- Testes: Concorrer entrada e cancelamento, aguardar retorno tardio e reconciliar métricas com ingresso e estado do evento. Repetir X08/X09 com os adaptadores integrados.
- Critérios: F03-AC06, NFR02-AC04.
