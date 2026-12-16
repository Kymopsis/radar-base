---
title: Guias e ferramentas de radar no navegador
nav: Visão geral
description: Guias e ferramentas de navegador para os kits de desenvolvimento de radar Kymopsis: Radar Base de 60 GHz e sensor de nível por radar de 80 GHz. No navegador, sem nuvem.
---
# Guias e ferramentas de radar no navegador

Guias de configuração e ferramentas de navegador para os kits de desenvolvimento de radar Kymopsis: o **sensor de nível por radar de 80 GHz** e o **Radar de 60 GHz de presença e gestos** (presença, gestos com a mão, respiração). Tudo roda no seu navegador ou na sua própria rede.

## Ferramentas de navegador

[[cards]]
- **Ferramenta de nível** | Leia a distância, a curva de eco e as configurações do sensor de nível de 80 GHz por UART ou RS-485 Modbus. | /level/
- **App web Radar Base** | Conecte um Radar Base de 60 GHz por USB, instale o firmware aberto com um clique e veja os resultados ao vivo. | /app/
[[/cards]]

> As duas ferramentas usam Web Serial: Chrome ou Edge no computador. No celular, leia estes guias ou abra uma placa Radar Base pelo Wi-Fi.

## Sensor de nível por radar de 80 GHz

Um radar FMCW de 76–81 GHz para medir sem contato o nível de líquidos e sólidos em tanques, silos, poços de drenagem e poços, com zona morta de 6 cm. O firmware de nível é fixo; o kit é destinado à medição de nível dentro de tanques e recipientes fechados.

![Kits de nível de 80 GHz em 3D: à esquerda a placa de 60 m com corneta e lente de PTFE, à direita a de 20 m com o radome de lente, desmontados e montados.](img/level-kits-3d.webp)

- **Kit de 20 m**: placa de radar + radome com lente, ±2 mm na nossa bancada, UART de 3,3 V (adaptador USB-TTL incluído).
- **Unidade completa de 60 m**: lente grande em caixa de alumínio com display, ±4 mm, RS-485 Modbus RTU e 4–20 mA.
- **Kit de desenvolvedor de 60 m**: a mesma placa e lente grande; você imprime a caixa. UART de 3,3 V.

[[cards]]
- **Guia do sensor de nível** | Qual versão escolher, ligação UART e RS-485, conteúdo da caixa. | level-sensor
- **Usar a ferramenta de nível** | Conectar, ajustar a faixa, aprender ecos falsos, ler Modbus, exportar CSV. | level-tool
[[/cards]]

## Radar de 60 GHz de presença e gestos (Radar Base)

Detecte pessoas, gestos da mão e respiração com um radar de 60 GHz e veja os resultados no computador, no celular ou no Home Assistant. Radar Base é a placa ESP32-S3 do kit que faz isso funcionar.

O Radar Base conecta um módulo de radar mmWave de 60 GHz ao seu computador, ao seu celular e à sua casa inteligente.
O trabalho de radar é feito pelo próprio radar no seu chip; o Radar Base carrega apps de radar nele, transforma os
resultados em um formato JSON simples e os disponibiliza por USB e Wi-Fi.

![Módulos de radar de 60 GHz em 3D, mesma escala: à esquerda a placa com antena PCB usada com o Radar Base, à direita o módulo com antena no encapsulamento (AiP).](img/radar-boards-3d.webp)

[[cards]]
- **Primeiros passos** | Da caixa a resultados ao vivo em cerca de 15 minutos: presença, gestos, respiração (experimental, não médico). | getting-started
- **No navegador via USB** | Conecte, abra o app web no Chrome ou Edge e pronto. Sem Wi-Fi. | usb
- **No Wi-Fi de casa** | Acesse em http://kymradar.local de qualquer celular ou computador em casa. | wifi
- **Home Assistant e ESPHome** | Descoberta automática via MQTT, ou o componente ESPHome. | home-assistant
- **Sua própria integração** | Leia os resultados em JSON por USB ou WebSocket em qualquer programa. | json-api
- **Downloads** | Radar Studio para Windows, firmware aberto, código-fonte. | downloads
[[/cards]]

### Como tudo se encaixa

[[diagram]]

| Parte | O que faz |
|---|---|
| Módulo de radar | Executa os apps de radar: cada app faz toda a cadeia de sinal no radar e informa resultados |
| Radar Base (ESP32-S3) | Carrega apps de radar, traduz resultados para JSON, transmite dados brutos, serve o app web, entra no seu Wi-Fi |
| App web | Escolha uma tarefa, acompanhe resultados ao vivo, mude configurações. O mesmo app por Wi-Fi e por USB, em 11 idiomas |
| Seu próprio código | Lê os resultados JSON por USB ou WebSocket |
| Casa inteligente | Home Assistant via MQTT (descoberta automática), componente ESPHome |

### Hardware testado

| Hardware | Status |
|---|---|
| Kit de desenvolvimento Kymopsis Radar Base | Testado. Funciona logo de início; perfil de placa incluído |
| Montagem DIY da Kymopsis: ESP32-S3 DevKit e o módulo de radar de 60 GHz na sua placa do radar, ligados como em [Primeiros passos](getting-started) | Testado. Funciona logo de início; perfil de placa incluído |
| Outras placas e módulos de radar | Não testado. Confira você mesmo a atribuição de pinos e o perfil de placa; o app então mostra "Placa desconhecida, ângulos não calibrados" |

### Edições aberta e de kit de desenvolvimento

| Recurso | Firmware aberto | Firmware do kit de desenvolvimento |
|---|---|---|
| Executar apps de radar a partir da memória do radar, visualizações ao vivo | Sim | Sim |
| JSON por USB e Wi-Fi, app web em 11 idiomas | Sim | Sim |
| Wi-Fi doméstico, hotspot de reserva, Home Assistant (MQTT) | Sim | Sim |
| Fluxo de dados brutos, ajustes e autoteste | Sim | Sim |
| Gravar um app na flash do próprio radar, com backup | - | Sim |
| Gravação em lote: PASS / FAIL, contador, registro CSV | - | Sim |
| Perfil de placa definido na fábrica | - | Sim |

## Obter o hardware

| Kit | Onde |
|---|---|
| Kit de sensor de nível por radar de 80 GHz | [Página do produto](https://kymopsis.com/product/80-ghz-radar-level-sensor-development-kit/?utm_source=radar-site&utm_medium=docs&utm_campaign=level) |
| Kit de desenvolvimento Radar Base de 60 GHz | [Página do produto](https://kymopsis.com/product/60ghz-ceiling-presence-radar-development-kit/?utm_source=radar-site&utm_medium=docs&utm_campaign=radar-base) |
| Volume, módulos pré-gravados ou firmware sob medida | [Kymopsis B2B](https://kymopsis.com/b2b/?utm_source=radar-site&utm_medium=docs&utm_campaign=radar-base) |

Nenhuma dessas ferramentas precisa de conta na nuvem. Seus dados de radar ficam nos seus dispositivos.
