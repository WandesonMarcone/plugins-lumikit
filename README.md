# Plugins LumiKit

Plugins para facilitar o uso do Lumikit SHOW: controle remoto pelo celular, janela personalizada, assistente de timecode e auditor do show.

## Controle Remoto (celular)

Controle remoto simples para o Lumikit SHOW, usando os WebServices oficiais do programa (porta 5000).
Sem 3D, sem edição: só o essencial para operar longe do notebook.

## O que faz
- Lista as timelines do show aberto e dá **play / stop** pelo celular, mostrando o que está tocando
- Dispara **cenas** por página, com os nomes reais do seu show
- Liga/desliga as **funções extras** da janela principal
- **Blackout**, soltar Playback e soltar Cues

## Como usar (recomendado)
1. No Lumikit SHOW: **Opções → Opções gerais → Aceitar conexões remotas** (ligado).
2. Copie o arquivo `index.html` para a pasta `web` dentro da pasta de instalação do Lumikit, renomeando para `controle.html`.
3. No celular, na mesma rede do notebook, abra `http://IP-DO-NOTEBOOK:5000/controle.html`.
   O IP aparece na barra superior do Lumikit. Notebook no cabo + celular no Wi-Fi do mesmo roteador conta como mesma rede.
4. Adicione à tela inicial do celular para virar um "app".

Servir a página de dentro do próprio Lumikit evita bloqueio de navegador (página HTTPS externa não consegue chamar o IP local HTTP).

## Alternativa
Abrir o `index.html` direto no celular e digitar o IP do notebook na tela inicial.

## Janela personalizada no celular (`janela.html`)
Reproduz as janelas personalizadas do show (janela 2 = operação ao vivo, 212 botões/20 faders; janela 1 = TimeCode) nas mesmas posições, acionando via `ff_press`/`ff_release`/`ff_change`. Copie como `janela.html` para a pasta `web` do Lumikit e abra `http://IP-DO-NOTEBOOK:5000/janela.html`. A seção "Diagnóstico da conexão" mostra as respostas de `ff_get_forms`/`ff_get_layout`/`ff_get_status` para ajuste fino após o primeiro teste.

## Assistente de Timecode (`timecode.html`)
Abrir o `.show` + MP3 (`.lumikitdata` opcional; sem ele a onda é gerada do MP3), marcar pontos da música, gravar trilhas tocando nas cenas ao vivo ou pintar trechos arrastando na onda, com fade configurável. Exporta uma **cópia nova** do `.show` com a timeline dentro (nome igual a uma existente substitui aquela na cópia; original intacto). Validar abrindo a cópia no Lumikit antes de usar.

## Auditor do Show (`auditor.html`)
Só leitura, funciona só no celular: abrir o `.show` e ver problemas (cena citando aparelho inexistente, trilha de timeline apontando para cena que não existe, conflito de canais DMX), avisos (timeline/trilha vazia, aparelho sem posição 3D, nome de cena repetido), mapa de canais DMX e buscador de cenas com uso nas timelines.
