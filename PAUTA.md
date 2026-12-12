# Série: Arquiteturas de Aprendizado

Do neurônio ao JEPA: cada post encadeia no anterior, com vídeos Manim
estilo 3Blue1Brown (intuição geométrica, fundo escuro, matemática visual).
Códigos das cenas em `scenes/<tema>/`, versionados antes de renderizar.


## Conceito de post (vale para todos)

1. Primeiro o texto completo do post, em documento, para revisão.
2. Depois o roteiro dos vídeos, em partes: cada parte exemplifica um
   trecho/conceito do texto (cena Manim curta por conceito).
3. Ao final, um vídeo completo juntando todas as partes/conceitos do
   post, em sequência.
4. Códigos das cenas versionados em `scenes/<tema>/` antes de renderizar.

## Posts

1. **Fundamentos: do neurônio ao aprendizado**
   Perceptron, soma ponderada e viés, funções de ativação, redes
   multicamadas e o XOR, backpropagation e gradiente descendente,
   embeddings como geometria do significado. (Post grande, base de tudo.)

2. **CNNs: enxergando com janelas deslizantes**
   Convolução, mapas de características, pooling e invariância a translação.

3. **RNNs e LSTMs: memória que desvanece**
   Sequências, estado oculto, gradiente que some/explode e as portas da LSTM.

4. **Atenção: aprendendo onde olhar**
   Query, key e value; atenção como busca suave em um dicionário.

5. **Transformer: atenção é tudo que você precisa**
   Multi-cabeça, codificação posicional, blocos empilhados e resíduos.

6. **Pré-treino e escala: prever o próximo token**
   Modelagem de linguagem, leis de escala e emergência de capacidades.

7. **Fine-tuning, RLHF e MoE: do modelo base ao assistente**
   Ajuste fino, alinhamento por preferência humana e especialistas esparsos.

8. **VAEs e GANs: o nascimento dos modelos generativos**
   Espaço latente probabilístico, truque da reparametrização e o jogo
   minimax entre gerador e discriminador.

9. **Diffusion e flow matching: gerar desfazendo ruído**
   Processo direto e reverso, score matching, amostragem iterativa e
   fluxos que transportam ruído até dados.

10. **GNNs: aprendendo sobre grafos**
    Passagem de mensagens, vizinhança e o problema do over-smoothing.

11. **Multimodalidade e CLIP: alinhando texto e imagem**
    Aprendizado contrastivo, espaço compartilhado e zero-shot.

12. **SSMs e Mamba: estado contínuo, custo linear**
    Espaço de estados, discretização, seleção dependente da entrada e
    os primos recorrentes modernos (xLSTM, RWKV, atenção linear).

13. **Neural ODEs e liquid networks: tempo contínuo**
    Camadas como equações diferenciais, profundidade adaptativa e
    neurônios líquidos que reagem ao ritmo da entrada.

14. **KANs e arquiteturas de função: aprendendo a ativação**
    Splines nas arestas em vez de pesos, interpretabilidade e o debate
    sobre o que é uma camada.

15. **World models e Dreamer: aprender simulando o mundo**
    Modelos de dinâmica latente, planejamento por imaginação e RL
    baseado em modelo.

16. **JEPA e V-JEPA 2: prever no espaço latente**
    Previsão de representações em vez de pixels, energia e regularização
    contra colapso, e o caminho de LeCun além dos LLMs autorregressivos.

17. **Memória e aprendizado em tempo de teste**
    Titans, test-time training, Hopfield moderno e redes que continuam
    aprendendo depois do deploy.

18. **Fronteiras: spiking, bayesianas e além**
    Redes de spikes e computação neuromórfica, incerteza bayesiana,
    cápsulas, máquinas de Turing neurais e pra onde isso vai.

## Parte 2 — Arquiteturas de ambientes agênticos

Depois das arquiteturas de aprendizado, a série continua com as
arquiteturas de sistemas que usam esses modelos: agentes com ferramentas,
memória, recursividade e ambientes próprios (como o Muse).

19. **Do modelo ao agente: o loop de percepção e ação**
    LLM como núcleo, ambiente, observação, ação e o ciclo que transforma
    um gerador de texto em sistema que faz coisas.

20. **Tool use e function calling: mãos para o modelo**
    Ferramentas como interface, schemas, execução e o retorno ao contexto.

21. **RAG: memória externa e busca semântica**
    Chunking, embeddings, índice vetorial, recuperação e os modos de
    falha (alucinação com citação, contexto irrelevante).

22. **Memória de agente: curto prazo, longo prazo e esquecimento**
    Janela de contexto, memória episódica/semântica, consolidação e
    o que guardar entre sessões.

23. **Planejamento e recursividade: agentes que chamam agentes**
    Decomposição de tarefas, subagentes, delegação, árvores de busca
    (ToT/GoT) e limites de profundidade/custo.

24. **Reflexão e autocrítica: o agente que revisa a si mesmo**
    ReAct, Reflexion, verificação, testes como oráculo e loops de correção.

25. **Multiagentes: sociedades de modelos**
    Papéis, protocolos de comunicação, consenso, enxames e quando
    vários agentes são piores que um só.

26. **MCP e ambientes: o sistema operacional do agente**
    Protocolos de contexto, conectores, permissões, sandbox, arquivos e
    memória persistente como ambiente de trabalho.

27. **Avaliação e segurança de agentes**
    Benchmarks, guardrails, injeção de prompt, autonomia graduada e
    como saber se o agente está realmente melhorando.

## Parte 3 — Arquiteturas dos projetos (AdevProject)

Posts sobre os projetos do Pepper, explicando a arquitetura de código
de forma visual. O padrão do ecossistema é vertical slices ponta a
ponta: `src/features/<feature>/` no back (router, controller,
repository, schema juntos) espelhado no front (`api.ts`, `queries.ts`),
com agentes Go isolados quando há privilégio/protocolo envolvido e um
repo `-ops` por projeto. Connect V2 fica fora (não é do Pepper).

28. **Vertical slices: a feature como unidade de arquitetura**
    O molde da AdevProject; uma requisição descendo pela fatia
    `products` do front ao banco, contra o bolo de camadas clássico.

29. **pepper-site por dentro: o site que publica a si mesmo**
    Slices + MCP + serviço Manim privado; um post nascendo via tool
    call e virando vídeo.

30. **Vitrine multi-tenant: um deploy, muitas lojas**
    Resolução de tenant por domínio, storefront único, auth do cliente
    separado do auth do lojista.

31. **IA Studio e GraphRAG: conhecimento como grafo**
    A slice `knowledge/` completa e o serviço `falkor`; documento
    virando nós e arestas, busca atravessando o grafo.

32. **Webmail: quando o protocolo não cabe no monolito**
    Agente Go LMTP/IMAP ao lado do back TS; um e-mail viajando do
    Postfix à thread na tela.

33. **CodeBench: RBAC, tool registry e o agente dono do socket**
    Grants por ferramenta, MCP próprio e isolamento de privilégio do
    Docker no agente Go.

34. **Cyberlab: arquitetura em Go, labs como topologia**
    Três binários, pacotes internos por capacidade e um lab nascendo
    como grafo de containers com terminal ao vivo.

35. **O ecossistema inteiro: template, design system e ops**
    Como template, design system e repos `-ops` fazem projetos novos
    nascerem com a mesma forma.
