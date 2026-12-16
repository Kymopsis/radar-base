---
title: Sensor de nível por radar de 80 GHz
nav: Guia do sensor de nível
group: Level sensor
description: Kit de sensor de nível por radar de 80 GHz da Kymopsis: versões, especificações, ligação UART de 3,3 V e RS-485 Modbus RTU, e ferramentas gratuitas.
---
# Sensor de nível por radar de 80 GHz

Um radar FMCW de 76–81 GHz que mede sem contato a distância até uma superfície líquida ou sólida: tanques, silos, IBCs, poços de drenagem, poços e canais abertos. A placa fornece a distância em metros, uma curva de eco e a intensidade do sinal; as ferramentas de configuração rodam no Chrome ou Edge e no Windows.

> Kit de desenvolvimento para engenheiros, não um transmissor de nível certificado. O firmware de nível é fixo (não reprogramável) e o kit é destinado à medição de nível dentro de tanques e recipientes fechados.

## Qual versão

| | Kit de 20 m | Unidade completa de 60 m | Kit de desenvolvedor de 60 m |
|---|---|---|---|
| Inclui | Placa de radar, radome com lente, adaptador USB-TTL e fios | Placa atrás de uma lente grande, caixa de alumínio, display integrado | A mesma placa e lente grande; você imprime a caixa com o nosso STL |
| Alcance | 15 m típico, 20 m padrão, até 30 m com a lente | Até 60 m | Depende da sua caixa e alinhamento |
| Precisão (nossa bancada) | ±2 mm | ±4 mm | - |
| Feixe | 100° × 80° placa sozinha, mais estreito com a lente | 8° | 8° |
| Saída | UART de 3,3 V, 115200 baud | RS-485 Modbus RTU, 4–20 mA, display | UART de 3,3 V, 115200 baud |
| Alimentação | 3,3 V, 135 mA típico (use fonte de 1 A) | 22–24 VCC, 0,5 W máx. | 3,3 V |
| Montagem | Radome com lente rosqueado | Rosca de processo G1½, IP67 | Rosca de lente G1½ |

![Fotos reais, da esquerda para a direita: kit de 20 m, kit de desenvolvimento de 60 m, unidade completa de 60 m.](img/level-versions-photo.webp)

Escolha o kit de 20 m para baldes, tanques e poços de poucos metros, onde os milímetros importam. Escolha uma versão de 60 m para silos altos e poços: o feixe estreito evita ecos das paredes.

## Ligação

**Kit de 20 m e kit de desenvolvedor de 60 m (UART).** Ajuste o adaptador USB-TTL para **3,3 V** e ligue:

| Adaptador | Placa de radar |
|---|---|
| TXD | RX0 |
| RXD | TX0 |
| GND | GND |
| 3,3 V (ou uma fonte de 3,3 V separada, 1 A) | 3,3 V |

Configuração: 115200 baud, 8N1. Se nada chegar, verifique se TX e RX estão cruzados e se o adaptador está em 3,3 V, não em 5 V.

**Unidade completa de 60 m (RS-485).** Alimente a unidade com 22–24 VCC (24 VCC nominal). Ligue um adaptador USB-RS-485 ao par da esquerda (485+, 485−) do borne de sinal. Padrão: 9600 baud, 8N1, endereço 1. Sem resposta: troque 485+ e 485−. Distância, nível e enchimento são registradores de entrada float de 32 bits (função Modbus 04); o mapa de registradores está nas [notas de protocolo](https://github.com/Kymopsis/radar-level-sensor-gui/blob/main/docs/protocol.md). A saída de 4–20 mA fornece o nível em um par de bornes próprio. Menu do display (idioma, unidades, modo de exibição): veja o [guia do menu do display](https://github.com/Kymopsis/radar-level-sensor-gui/blob/main/docs/display-menu.md) (em inglês).

A unidade de 60 m é enviada sem encapsulamento, então você pode abri-la e usar a UART da placa para todas as configurações e a curva de eco.

## Ferramentas e downloads

| Ferramenta | O que é |
|---|---|
| [Ferramenta de nível](/level/) | Ferramenta de navegador para Chrome ou Edge no computador, sem instalar. UART e RS-485 Modbus, dados de demonstração, CSV |
| [App para Windows](https://github.com/Kymopsis/radar-level-sensor-gui/releases/latest) | As mesmas funções no Windows 10/11, sem instalar |
| [Guia do usuário, protocolo, folhas de dados](https://github.com/Kymopsis/radar-level-sensor-gui) | Repositório GitHub com a documentação e as folhas de dados em PDF |

A seguir: [Usar a ferramenta de nível](level-tool).

## Dicas de montagem

![Por que a lente importa: a placa sozinha emite um feixe largo (esquerda); corneta e lente o estreitam para cerca de 8° (direita), e paredes e escadas geram menos ecos falsos.](img/beam-wide-vs-narrow-3d.webp)

- Monte o sensor perpendicular à superfície, longe do jato de enchimento e da parede.
- Deixe escadas, agitadores e soldas fora do feixe quando possível e use o aprendizado de ecos falsos para o resto.
- Meça primeiro o tanque vazio e guarde a curva de eco como referência.

Comprar o kit ou pedir preço por volume: [página do produto](https://kymopsis.com/product/80-ghz-radar-level-sensor-development-kit/?utm_source=radar-site&utm_medium=docs&utm_campaign=level) · [Kymopsis B2B](https://kymopsis.com/b2b/?utm_source=radar-site&utm_medium=docs&utm_campaign=level)
