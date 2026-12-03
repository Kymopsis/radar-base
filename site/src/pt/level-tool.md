---
title: Usar a ferramenta do sensor de nível
nav: Usar a ferramenta de nível
group: Level sensor
description: Como usar a ferramenta de navegador da Kymopsis para o sensor de nível: conectar por UART ou RS-485, ajustar faixa e zona morta, aprender ecos falsos, ler registradores Modbus e exportar CSV.
---
# Usar a ferramenta do sensor de nível

A [ferramenta de nível](/level/) roda inteiramente no seu navegador: nada é enviado. Ela precisa do **Chrome ou Edge** no computador (Web Serial). Sem hardware, clique em **Dados de demonstração** para ver como funciona.

[[cards]]
- **Abrir a ferramenta de nível** | Chrome ou Edge no computador, sem instalar. | /level/
- **Prefere o app para Windows** | As mesmas funções, para PCs sem Chrome ou Edge. | https://github.com/Kymopsis/radar-level-sensor-gui/releases/latest
[[/cards]]

![A ferramenta de nível com dados de demonstração: distância, curva de eco com o pico marcado e tendência de distância.](img/level-tool-demo.webp)

## Primeira medição por UART

1. Ligue a placa como no [guia do sensor de nível](level-sensor) e conecte o adaptador USB-TTL ao computador.
2. Abra a ferramenta, escolha **UART · placa de radar**, 115200 baud, clique em **Conectar…** e selecione a porta serial do adaptador.
3. A distância aparece em metros com mínimo, máximo, média e desvio padrão. A curva de eco mostra cada reflexão; o pico mais alto deve ser a sua superfície.

## Configurações de medição

| Configuração | O que faz |
|---|---|
| Zona morta | Ecos mais próximos são ignorados (padrão 0,06 m) |
| Faixa máxima | Distância mais longe procurada. Mais curta dá uma curva de eco mais fina: 0,04 m por célula até 20 m, 0,16 m acima |
| Offset do sensor | Desloca a distância informada, por exemplo até o flange do tanque |
| Intervalo | Tempo entre medições, 100 ms ou mais |
| Fluxo da curva de eco | Desligue se só precisa da distância |

Depois de conectar, clique em **Ler todas as configurações do dispositivo** para ver o que está gravado na placa.

## Aprendizado de ecos falsos

Objetos fixos no tanque (escadas, soldas, entradas) também refletem. O aprendizado registra esses ecos para ignorá-los:

1. Esvazie o tanque, ou deixe-o em um nível conhecido abaixo da região a aprender.
2. Na aba **Aprendizado**, escolha **Faixa inteira**, uma **Região** ou a **Região restante** e clique em **Aprender ecos falsos**.
3. Mude **Mostrar** para **Curva de ecos falsos** para conferir. Se ecos pequenos ainda vencem, aumente o limiar.

## RS-485 Modbus (unidade completa de 60 m)

Escolha **RS-485 · Modbus RTU**, 9600 baud, 8N1, endereço 1, perfil **Kymopsis 60 m complete unit** e conecte. A ferramenta consulta distância, nível e enchimento. Informe a altura do recipiente para obter nível e enchimento a partir da distância. O modo RS-485 é um mestre Modbus RTU simples: para outro transmissor de nível, escolha a função 03 ou 04, a ordem das palavras e os registradores, ou cole um perfil JSON em **Registradores personalizados**.

## Aba Dispositivo e CSV

- **Dispositivo**: definir o endereço (1–247) e o nível de transmissão, ler a intensidade do sinal, reiniciar ou restaurar padrões de fábrica.
- **Exportar CSV** salva cada leitura com data e hora; **Limpar** começa uma nova série.

Problemas? Veja o [guia do usuário](https://github.com/Kymopsis/radar-level-sensor-gui/blob/main/docs/user-guide.md) ou escreva para support@kymopsis.com.
