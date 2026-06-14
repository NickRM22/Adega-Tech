import os
import random
def clear_screen() ->None:
    os.system('cls' if os.name == 'nt' else 'clear')

clear_screen()

def init() ->str:
    return """
    ░█▀▀█ ▒█▀▀▄ ▒█▀▀▀ ▒█▀▀█ ░█▀▀█ 　 ▒█▀▀▄ ▒█▀▀▀█ 　 ▒█▀▀█ ▒█░░▒█ ▀▀█▀▀ ▒█░▒█ ▒█▀▀▀█ ▒█▄░▒█ 
    ▒█▄▄█ ▒█░▒█ ▒█▀▀▀ ▒█░▄▄ ▒█▄▄█ 　 ▒█░▒█ ▒█░░▒█ 　 ▒█▄▄█ ▒█▄▄▄█ ░▒█░░ ▒█▀▀█ ▒█░░▒█ ▒█▒█▒█ 
    ▒█░▒█ ▒█▄▄▀ ▒█▄▄▄ ▒█▄▄█ ▒█░▒█ 　 ▒█▄▄▀ ▒█▄▄▄█ 　 ▒█░░░ ░░▒█░░ ░▒█░░ ▒█░▒█ ▒█▄▄▄█ ▒█░░▀█
        
    Seja bem-vindo(a) à Adega do Python.
    Aqui você pode obter informações legais e curiosas sobre qualquer linguagem de programação.
    Caso queira informações sobre uma linguagem que não esteja presente, solicite-as na aba "Solicitação".
    
    Digite uma das seguintes opções:

    1 - Informações de Linguagens de Programação
    
    2 - Informações de Tecnologias

    3 - Informações de IA/LLMs

    4 - Informações de Hardware
    
    5 - Sair
    """

def main():
    clear_screen()
    print(init())
    try:
        opcao = int(input("Escolha uma opção: "))
        opcoes(opcao)
    except ValueError as e:
        print(f"Erro! {e} identificado.")

def llms():
    clear_screen()
    return"""

█ █▄░█ ▀█▀ █▀▀ █░░ █ █▀▀ █▀▀ █▄░█ █▀▀ █ ▄▀█
█ █░▀█ ░█░ ██▄ █▄▄ █ █▄█ ██▄ █░▀█ █▄▄ █ █▀█

▄▀█ █▀█ ▀█▀ █ █▀▀ █ █▀▀ █ ▄▀█ █░░
█▀█ █▀▄ ░█░ █ █▀░ █ █▄▄ █ █▀█ █▄▄

1 - CLAUDE

2 - CHATGPT

3 - GEMINI

4 - PERPLEXITY

5 - DEEPSEEK

6 - VOLTAR PARA OPÇÕES

"""

def linguagens() ->str:
    clear_screen()
    return """

█░░ █ █▄░█ █▀▀ █░█ ▄▀█ █▀▀ █▀▀ █▄░█ █▀   █▀▄ █▀▀   █▀█ █▀█ █▀█ █▀▀ █▀█ ▄▀█ █▀▄▀█ ▄▀█ █▀▀ ▄▀█ █▀█
█▄▄ █ █░▀█ █▄█ █▄█ █▀█ █▄█ ██▄ █░▀█ ▄█   █▄▀ ██▄   █▀▀ █▀▄ █▄█ █▄█ █▀▄ █▀█ █░▀░█ █▀█ █▄▄ █▀█ █▄█

1 - PYTHON 🐍

2 - JAVA ☕

3 - JAVASCRIPT 🟨                                                             

4 - C 🔵

5 - C++ ⚙️

6 - C# 🎵

7 - GO (Golang) 🐹

8 - RUBY 💎

9 - PHP 🐘

10 - SWIFT 🐦 

11 - VOLTAR PARA OPÇÕES
"""
    
def tecnologias():
    clear_screen()
    return """

▀█▀ █▀▀ █▀▀ █▄░█ █▀█ █░░ █▀█ █▀▀ █ ▄▀█ █▀
░█░ ██▄ █▄▄ █░▀█ █▄█ █▄▄ █▄█ █▄█ █ █▀█ ▄█

1 - BLUETOOTH

2 - WI-FI

3 - GPS

4 - RÁDIO

5 - VOLTAR PARA OPÇÕES
"""

def sobre_linguagens(linguagem: int) ->None:

    match linguagem:
        case 1:
            clear_screen()
            print("""

▒█▀▀█ ▒█░░▒█ ▀▀█▀▀ ▒█░▒█ ▒█▀▀▀█ ▒█▄░▒█ 
▒█▄▄█ ▒█▄▄▄█ ░▒█░░ ▒█▀▀█ ▒█░░▒█ ▒█▒█▒█ 
▒█░░░ ░░▒█░░ ░▒█░░ ▒█░▒█ ▒█▄▄▄█ ▒█░░▀█
                  
Criador: Guido van Rossum

Ano de lançamento: 1991
                  
Python foi criada para ser uma linguagem simples, legível e produtiva, capaz de substituir linguagens 
mais complexas em tarefas do dia a dia — priorizando código limpo e fácil de entender por humanos.

Principais características:
    - Sintaxe simples;
    - Multiplataforma;
    - Interpretada;
    - Open source;
    - Indentação obrigatória.
                  
Áreas de aplicação:
    - Data Science;
    - Machine learning (ML);
    - Automação;
    - Análise de dados;
    - Cibersegurança.
    
Principais Frameworks:
    - Django;
    - Pandas;
    - Flask;

Curiosidades: 
 • O nome Python não veio da cobra: seu criador, Guido van Rossum, era fã do grupo humorístico britânico Monty Python's Flying Circus.
• A linguagem possui o Zen of Python (PEP 20), um conjunto de 19 princípios de design que pode ser visualizado ao executar import this no terminal.
• Desde 2021, Python figura entre as linguagens mais populares do mundo em rankings como TIOBE e pesquisas do Stack Overflow.
• O Python 2 foi oficialmente descontinuado em 2020, sendo o Python 3 a versão atual e recomendada para desenvolvimento.
                  

            """)
            input("Pressione ENTER para voltar ao menu")
            main()
        case 2:
            clear_screen()
            print("""

░░░▒█ ░█▀▀█ ▒█░░▒█ ░█▀▀█ 
░▄░▒█ ▒█▄▄█ ░▒█▒█░ ▒█▄▄█ 
▒█▄▄█ ▒█░▒█ ░░▀▄▀░ ▒█░▒█

Criador: James Gosling / Sun Microsystems

Ano de lançamento: 1995

Java foi criada para ser uma linguagem portável e multiplataforma, capaz de rodar em qualquer
dispositivo ou sistema operacional — seguindo o princípio "escreva uma vez, execute em qualquer lugar".

Principais características:
    - Fortemente tipada;
    - Multiplataforma (JVM);
    - Compilada para bytecode;
    - Garbage collection;
    - Orientada a objetos.

Áreas de aplicação:
    - Aplicações corporativas;
    - Desenvolvimento Android;
    - Back-end web;
    - Sistemas financeiros;
    - Big Data.

Principais Frameworks:
    - Spring Boot;
    - Hibernate;
    - Quarkus;

Curiosidades:
 - O nome Java veio de um tipo de café indonésio, escolhido informalmente pela equipe durante o desenvolvimento.
 - Foi a linguagem mais popular do mundo por mais de uma década e ainda domina o mercado corporativo global.
 - É amplamente utilizada por grandes empresas como Google, Amazon, Netflix e Oracle.
                  """)
            input("Pressione ENTER para voltar ao menu")
            main()
        case 3:
            clear_screen()
            print("""

░░░▒█ ░█▀▀█ ▒█░░▒█ ░█▀▀█ ▒█▀▀▀█ ▒█▀▀█ ▒█▀▀█ ▀█▀ ▒█▀▀█ ▀▀█▀▀ 
░▄░▒█ ▒█▄▄█ ░▒█▒█░ ▒█▄▄█ ░▀▀▀▄▄ ▒█░░░ ▒█▄▄▀ ▒█░ ▒█▄▄█ ░▒█░░ 
▒█▄▄█ ▒█░▒█ ░░▀▄▀░ ▒█░▒█ ▒█▄▄▄█ ▒█▄▄█ ▒█░▒█ ▄█▄ ▒█░░░ ░▒█░░
                  
Criador: Brendan Eich / Netscape

Ano de lançamento: 1995

JavaScript foi criada para adicionar interatividade e lógica dinâmica às páginas web 
— permitindo que os navegadores respondessem a ações do usuário sem recarregar a página.

Principais características:
    - Interpretada;
    - Tipagem dinâmica;
    - Multi-paradigma;
    - Assincronicidade nativa (async/await);
    - Roda no navegador e no servidor (Node.js).

Áreas de aplicação:
    - Front-end web;
    - Back-end (Node.js);
    - Mobile (React Native);
    - Desktop (Electron);
    - Jogos web.

Principais Frameworks:
    - React;
    - Next.js;
    - Node.js;

Curiosidades:
 - JavaScript foi criado em apenas 10 dias e não tem nenhuma relação com Java — o nome foi uma estratégia de marketing da época.
 - É a única linguagem de programação nativa dos navegadores, sendo indispensável para o desenvolvimento web.
 - O TypeScript surgiu como uma extensão do JavaScript para resolver os problemas causados pela tipagem dinâmica.
""")
            input("Pressione ENTER para voltar ao menu")
            main()
        case 4:
            clear_screen()
            print("""

▒█▀▀█ 
▒█░░░ 
▒█▄▄█
                  
Criador: Dennis Ritchie / Bell Labs

Ano de lançamento: 1972

C foi criada para desenvolver o sistema operacional Unix com controle de baixo nível e maior 
produtividade que o assembly — tornando-se a base para quase todas as linguagens de programação modernas.

Principais características:
    - Compilada;
    - Acesso direto à memória;
    - Altíssima performance;
    - Uso de ponteiros;
    - Portável entre arquiteturas.

Áreas de aplicação:
    - Sistemas operacionais;
    - Firmware;
    - Sistemas embarcados;
    - Drivers de hardware;
    - Compiladores.

Principais Frameworks:
    - GCC;
    - Clang;
    - FreeRTOS;

Curiosidades:
 - C e Unix foram desenvolvidos juntos no Bell Labs, sendo inseparáveis na história da computação.
 - Praticamente todos os sistemas operacionais modernos, incluindo Linux, Windows e macOS, têm grandes partes escritas em C.
 - É considerada a linguagem mais influente da história, servindo de base para C++, Java, Python e diversas outras.
""")
            input("Pressione ENTER para voltar ao menu")
            main()
        case 5:
            clear_screen()
            print("""

╔═══╗
║╔═╗║
║║─╚╝╔╗─╔╗
║║─╔╦╝╚╦╝╚╗
║╚═╝╠╗╔╩╗╔╝
╚═══╝╚╝─╚╝

Criador: Bjarne Stroustrup / Bell Labs

Ano de lançamento: 1983

C++ foi criada para estender a linguagem C com orientação a objetos, mantendo 
performance máxima — sendo originalmente chamada de "C com classes".

Principais características:
    - Compilada;
    - Gerenciamento manual de memória;
    - Templates genéricos;
    - Alta performance;
    - Compatível com C.

Áreas de aplicação:
    - Jogos e game engines;
    - Sistemas embarcados;
    - Navegadores;
    - Computação gráfica;
    - Finanças (HFT).

Principais Frameworks:
    - Unreal Engine;
    - Qt;
    - OpenCV;

Curiosidades:
 - O nome usa o operador de incremento do próprio C (++), uma piada interna entre programadores.
 - Chrome, Firefox e grande parte do Photoshop são escritos em C++.
 - É amplamente utilizada por empresas como Adobe, Epic Games, Microsoft e NASA.
""")
            input("Pressione ENTER para voltar ao menu")
            main()
        case 6:
            clear_screen()
            print("""

░█████╗░░░░██╗░██╗░
██╔══██╗██████████╗
██║░░╚═╝╚═██╔═██╔═╝
██║░░██╗██████████╗
╚█████╔╝╚██╔═██╔══╝
░╚════╝░░╚═╝░╚═╝░░░

Criador: Anders Hejlsberg / Microsoft

Ano de lançamento: 2000

C# foi criada para ser uma linguagem moderna dentro do ecossistema .NET — 
oferecendo produtividade e performance para competir diretamente com Java.

Principais características:
    - Tipagem estática forte;
    - Garbage collection;
    - LINQ nativo;
    - Open-source;
    - Interoperável com o ecossistema .NET.

Áreas de aplicação:
    - Jogos (Unity);
    - Aplicações .NET/Windows;
    - Back-end web (ASP.NET);
    - Enterprise;
    - Realidade aumentada.

Principais Frameworks:
    - ASP.NET Core;
    - Unity;
    - Blazor;

Curiosidades:
 - O nome foi inspirado no símbolo musical ♯ (sustenido), representando uma evolução acima do C++.
 - Foi criada por Anders Hejlsberg, o mesmo desenvolvedor por trás do Turbo Pascal e do Delphi.
 - Hoje é open-source e roda em Linux e macOS, indo além de suas origens no ecossistema Microsoft.
""")
            input("Pressione ENTER para voltar ao menu")
            main()
        case 7:
            clear_screen()
            print("""

▒█▀▀█ █▀▀█ ▒█░░░ █▀▀█ █▀▀▄ █▀▀▀ 
▒█░▄▄ █░░█ ▒█░░░ █▄▄█ █░░█ █░▀█ 
▒█▄▄█ ▀▀▀▀ ▒█▄▄█ ▀░░▀ ▀░░▀ ▀▀▀▀
                  
Criador: Robert Griesemer, Rob Pike, Ken Thompson / Google

Ano de lançamento: 2009

Go foi criada para resolver desafios internos do Google — priorizando 
compilação rápida, concorrência simples e legibilidade em sistemas de grande escala.

Principais características:
    - Compilada;
    - Goroutines para concorrência;
    - Binário único sem dependências;
    - Tipagem estática;
    - Garbage collection.

Áreas de aplicação:
    - Back-end e APIs de alta performance;
    - Microsserviços;
    - Cloud e DevOps;
    - CLI tools;
    - Sistemas distribuídos.

Principais Frameworks:
    - Gin;
    - Fiber;
    - gRPC;

Curiosidades:
 - Docker e Kubernetes — as duas ferramentas mais importantes de containers — foram escritos em Go.
 - A linguagem foi idealizada enquanto os engenheiros do Google esperavam o C++ compilar, nascendo da frustração com ferramentas lentas.
 - É amplamente adotada por empresas como Uber, Dropbox, Cloudflare e HashiCorp.
""")
            input("Pressione ENTER para voltar ao menu")
            main()
        case 8:
            clear_screen()
            print("""

▒█▀▀█ ▒█░▒█ ▒█▀▀█ ▒█░░▒█ 
▒█▄▄▀ ▒█░▒█ ▒█▀▀▄ ▒█▄▄▄█ 
▒█░▒█ ░▀▄▄▀ ▒█▄▄█ ░░▒█░░
                  
Criador: Yukihiro "Matz" Matsumoto / Japão

Ano de lançamento: 1995

Ruby foi criada para ser uma linguagem prazerosa de usar — priorizando a 
felicidade do programador acima da eficiência da máquina, com sintaxe expressiva e elegante.

Principais características:
    - Interpretada;
    - Tudo é um objeto;
    - Tipagem dinâmica;
    - Sintaxe expressiva;
    - Altamente flexível.

Áreas de aplicação:
    - Desenvolvimento web (Ruby on Rails);
    - Automação e scripts;
    - Prototipação rápida;
    - APIs e back-end.

Principais Frameworks:
    - Ruby on Rails;
    - Sinatra;
    - RSpec;

Curiosidades:
 - Ruby on Rails revolucionou o desenvolvimento web ao popularizar o princípio de "convenção sobre configuração".
 - GitHub, Shopify e o Twitter original foram construídos com Ruby on Rails.
 - Seu criador, Matz, afirmou que o objetivo era criar uma linguagem que fosse divertida de programar — não apenas eficiente.
""")
            input("Pressione ENTER para voltar ao menu")
            main()
        case 9:
            clear_screen()
            print("""

▒█▀▀█ ▒█░▒█ ▒█▀▀█ 
▒█▄▄█ ▒█▀▀█ ▒█▄▄█ 
▒█░░░ ▒█░▒█ ▒█░░░
                  
Criador: Rasmus Lerdorf

Ano de lançamento: 1995

PHP foi criada para facilitar o desenvolvimento de páginas web dinâmicas — nascendo como uma ferramenta pessoal 
para gerenciar o próprio site do criador e evoluindo para uma das linguagens mais utilizadas na web.

Principais características:
    - Interpretada;
    - Open source;
    - Tipagem dinâmica;
    - Integração nativa com HTML;
    - Multiplataforma.

Áreas de aplicação:
    - Desenvolvimento web back-end;
    - Criação de sites dinâmicos;
    - E-commerce;
    - APIs e serviços web;
    - Sistemas de gerenciamento de conteúdo (CMS).

Principais Frameworks:
    - Laravel;
    - Symfony;
    - CodeIgniter;

Curiosidades:
 - O nome PHP originalmente significava "Personal Home Page", criado para gerenciar o currículo online do próprio Rasmus Lerdorf — só depois virou o acrônimo recursivo "PHP: Hypertext Preprocessor".
 - Grandes plataformas como Facebook, WordPress e Wikipedia foram construídas com PHP, consolidando sua presença na web.
 - O PHP é a linguagem back-end mais utilizada na web, presente em mais de 75'%' dos sites com linguagem server-side conhecida, segundo a W3Techs.
""")
            input("Pressione ENTER para voltar ao menu")
            main()
        case 10:
            clear_screen()
            print("""

▒█▀▀▀█ █░░░█ ░▀░ █▀▀ ▀▀█▀▀ 
░▀▀▀▄▄ █▄█▄█ ▀█▀ █▀▀ ░░█░░ 
▒█▄▄▄█ ░▀░▀░ ▀▀▀ ▀░░ ░░▀░░
                  
Criador: Chris Lattner / Apple

Ano de lançamento: 2014

Swift foi criada para substituir o Objective-C no ecossistema Apple — oferecendo uma sintaxe mais 
simples, segura e moderna para o desenvolvimento de aplicativos em iOS, macOS, watchOS e tvOS.

Principais características:
    - Compilada;
    - Tipagem estática forte;
    - Gerenciamento automático de memória;
    - Suporte a opcionais (optionals);
    - Open source.

Áreas de aplicação:
    - Desenvolvimento iOS;
    - Aplicativos macOS;
    - watchOS e tvOS;
    - Desenvolvimento back-end (Vapor);
    - Sistemas embarcados Apple.

Principais Frameworks:
    - SwiftUI;
    - Vapor;
    - Combine;

Curiosidades:
 - O desenvolvimento do Swift teve início em julho de 2010 por Chris Lattner — o mesmo criador do sistema de compilação LLVM — mas só foi revelado ao público em 2014.
 - Em apenas três anos após seu lançamento, já figurava entre as dez linguagens mais populares do mundo segundo o TIOBE Index e a RedMonk.
 - Swift costuma ser até 2,6x mais rápida que o Objective-C, a linguagem que veio substituir no ecossistema Apple.
""")
            input("Pressione ENTER para voltar ao menu")
            main()
        case 11:
            input("Pressione ENTER para voltar ao menu de opções")
            main()
        case _:
            print("Opção inválida.")
            input("Pressione ENTER para voltar ao menu")
            main()

def sobre_tecnologias(tecnologia: int):

    match tecnologia:
        case 1:
            clear_screen()
            print("""

█▀▀▄ █░░ █░░█ █▀▀ ▀▀█▀▀ █▀▀█ █▀▀█ ▀▀█▀▀ █░░█ 
█▀▀▄ █░░ █░░█ █▀▀ ░░█░░ █░░█ █░░█ ░░█░░ █▀▀█ 
▀▀▀░ ▀▀▀ ░▀▀▀ ▀▀▀ ░░▀░░ ▀▀▀▀ ▀▀▀▀ ░░▀░░ ▀░░▀
                  
Criador: Ericsson (iniciado por Jaap Haartsen)

Ano de lançamento: 1994

Bluetooth foi criado para eliminar cabos curtos entre dispositivos eletrônicos — permitindo a troca de dados sem fio em curta distância por meio de ondas de rádio de baixa potência.

Principais características:
    - Comunicação sem fio de curto alcance;
    - Baixo consumo de energia;
    - Opera na frequência de 2,4 GHz;
    - Padronizado pelo Bluetooth SIG;
    - Compatível com múltiplos dispositivos simultaneamente.

Áreas de aplicação:
    - Fones de ouvido e caixas de som;
    - Transferência de arquivos;
    - Periféricos (mouse, teclado);
    - Dispositivos vestíveis (smartwatches);
    - Automação residencial e IoT.

Versões notáveis:
    - Bluetooth 1.0 (1999);
    - Bluetooth 4.0 — Low Energy (2010);
    - Bluetooth 5.0 (2016);

Curiosidades:
 - O nome foi inspirado no rei viking Harald "Bluetooth" (Dente Azul), da Dinamarca — famoso por unir povos rivais, assim como a tecnologia une dispositivos diferentes.
 - Em seus primeiros 10 anos, quase 2 bilhões de produtos com Bluetooth foram comercializados; em 2020, esse número havia dobrado para 4 bilhões.
 - O logotipo do Bluetooth é a fusão das iniciais rúnicas do rei Harald: "H" e "B".

""")   
            input("Pressione ENTER para voltar ao menu")
            main()
        case 2:
            clear_screen()
            print("""

█░░░█ ░▀░ ░░ █▀▀ ░▀░ 
█▄█▄█ ▀█▀ ▀▀ █▀▀ ▀█▀ 
░▀░▀░ ▀▀▀ ░░ ▀░░ ▀▀▀
                  
Criador: IEEE / Wi-Fi Alliance

Ano de lançamento: 1997

Wi-Fi foi criado para permitir a conexão de dispositivos à internet e entre si sem o uso de cabos — estabelecendo um padrão universal de comunicação sem fio para redes locais.

Principais características:
    - Comunicação sem fio de médio alcance;
    - Opera nas frequências de 2,4 GHz e 5 GHz;
    - Alta velocidade de transmissão de dados;
    - Compatível entre diferentes gerações e fabricantes;
    - Baseado no padrão IEEE 802.11.

Áreas de aplicação:
    - Conexão doméstica à internet;
    - Redes corporativas;
    - Dispositivos móveis e IoT;
    - Streaming de vídeo e áudio;
    - Ambientes públicos (hotspots).

Gerações notáveis:
    - Wi-Fi 4 — 802.11n (2009);
    - Wi-Fi 5 — 802.11ac (2013);
    - Wi-Fi 6 — 802.11ax (2019);

Curiosidades:
 - O nome "Wi-Fi" não significa nada — foi criado por uma agência de marketing para tornar o nome técnico "IEEE 802.11b" mais atraente ao público.
 - A base tecnológica do Wi-Fi tem raízes na Segunda Guerra Mundial: a atriz Hedy Lamarr patenteou em 1942 um sistema de comunicação por rádio que anos depois inspiraria o desenvolvimento da tecnologia.
 - O logotipo do Wi-Fi foi inspirado no símbolo do Yin e Yang do taoísmo, representando a capacidade de conectar dispositivos completamente diferentes.
""")
            input("Pressione ENTER para voltar ao menu")
            main()
        case 3:
            clear_screen()
            print("""

█▀▀▀ █▀▀█ █▀▀ 
█░▀█ █░░█ ▀▀█ 
▀▀▀▀ █▀▀▀ ▀▀▀
                  
Criador: Departamento de Defesa dos EUA

Ano de lançamento: 1973 (operacional completo em 1993)

GPS foi criado para fornecer posicionamento preciso em qualquer ponto do planeta — desenvolvido inicialmente para uso militar durante a Guerra Fria e liberado gradualmente para uso civil.

Principais características:
    - Cobertura global 24 horas por dia;
    - Utiliza constelação de 24 satélites em órbita;
    - Funciona em qualquer condição atmosférica;
    - Sistema passivo — o receptor apenas "ouve" os satélites;
    - Precisão de metros para uso civil.

Áreas de aplicação:
    - Navegação e mapas (carros, celulares);
    - Aviação e navegação marítima;
    - Rastreamento de veículos e frotas;
    - Agricultura de precisão;
    - Sincronização de tempo em redes digitais.

Sistemas equivalentes:
    - GLONASS (Rússia);
    - Galileo (Europa);
    - BeiDou (China);

Curiosidades:
 - A ideia do GPS surgiu em 1957, quando cientistas do MIT perceberam que podiam rastrear o satélite soviético Sputnik pelo efeito Doppler nos seus sinais de rádio.
 - Até o ano 2000, o governo dos EUA inseria erros propositais no sinal civil para limitar a precisão a 90 metros — o presidente Bill Clinton assinou o fim dessa interferência.
 - O funcionamento do GPS exige correções da teoria da relatividade de Einstein: sem elas, o sistema acumularia erros de quilômetros por dia.                 
""")        
            input("Pressione ENTER para voltar ao menu")
            main()
        case 4:
            clear_screen()
            print("""

█▀▀█ █▀▀█ █▀▀▄ ░▀░ █▀▀█ 
█▄▄▀ █▄▄█ █░░█ ▀█▀ █░░█ 
▀░▀▀ ▀░░▀ ▀▀▀░ ▀▀▀ ▀▀▀▀
                  
Criador: Guglielmo Marconi

Ano de lançamento: 1896

O rádio foi criado para permitir a comunicação a distância sem o uso de fios — sendo o primeiro meio eletrônico de comunicação de massa da história, revolucionando a transmissão de informações pelo mundo.

Principais características:
    - Transmissão por ondas eletromagnéticas;
    - Alcance de curta a longa distância;
    - Comunicação unidirecional (broadcast);
    - Independe de infraestrutura física;
    - Opera em diversas faixas de frequência (AM, FM, ondas curtas).

Áreas de aplicação:
    - Radiodifusão (notícias, música, entretenimento);
    - Comunicação militar e emergencial;
    - Navegação aérea e marítima;
    - Radioamadorismo;
    - Origem do Wi-Fi, Bluetooth e comunicações móveis.

Marcos históricos:
    - Primeira transmissão transatlântica (1901);
    - Primeira transmissão radiofônica no Brasil (1922);
    - Nobel de Física concedido a Marconi (1909);

Curiosidades:
 - Marconi recebeu o Prêmio Nobel de Física em 1909 sem jamais ter concluído um curso superior — aprendeu de forma autodidata em um celeiro da casa de sua família.
 - Foi graças ao rádio que parte dos passageiros do Titanic, em 1912, conseguiu ser resgatada a tempo — o sinal de socorro foi enviado pela tecnologia de telegrafia sem fio de Marconi.
 - A paternidade da invenção é disputada: Nikola Tesla teve sua patente reconhecida pela Suprema Corte dos EUA em 1943, e o padre brasileiro Roberto Landell de Moura também realizou transmissões sem fio antes de Marconi.
""")
            input("Pressione ENTER para voltar ao menu")
            main()
        case 5:
            input("Pressione ENTER para voltar ao menu de opções")
            main()
        case _:
            print("Opção inválida.")
            input("Pressione ENTER para voltar ao menu")
            main()

def sobre_ia(artificial: int):
    match artificial:
        case 1:
            clear_screen()
            print("""

█▀▀ █░░ █▀▀█ █░░█ █▀▀▄ █▀▀ 
█░░ █░░ █▄▄█ █░░█ █░░█ █▀▀ 
▀▀▀ ▀▀▀ ▀░░▀ ░▀▀▀ ▀▀▀░ ▀▀▀
                  
Criador: Anthropic (Dario Amodei e Daniela Amodei)

Ano de lançamento: 2023

Claude foi criado para ser uma IA segura, confiável e alinhada com valores humanos — desenvolvida por ex-pesquisadores da OpenAI que priorizaram segurança e ética desde a fundação da Anthropic, em 2021.

Principais características:
    - Grande janela de contexto (até 200 mil tokens);
    - Constitutional AI (IA Constitucional);
    - Multimodal (texto e imagens);
    - Foco em segurança e alinhamento;
    - Disponível via API, web, iOS, Android e desktop.

Áreas de aplicação:
    - Assistência e produtividade geral;
    - Programação e desenvolvimento;
    - Análise de documentos e dados;
    - Pesquisa e redação;
    - Automação de tarefas via agentes.

Modelos da família:
    - Claude Haiku (leve e rápido);
    - Claude Sonnet (equilibrado);
    - Claude Opus (máxima capacidade);

Curiosidades:
 - O diferencial técnico do Claude é o Constitutional AI — uma técnica em que o próprio modelo é treinado a partir de princípios éticos, reduzindo respostas incorretas ou prejudiciais sem depender apenas de revisão humana.
 - A Anthropic foi fundada em 2021 por ex-pesquisadores da OpenAI, incluindo alguns dos criadores do GPT-3, após divergências sobre a direção de segurança da empresa.
 - Em menos de três anos, a Anthropic passou de US$ 1 bilhão para US$ 19 bilhões em receita anualizada — um dos crescimentos mais rápidos da história do software B2B.
""")
            input("Pressione ENTER para voltar ao menu")
            main()
        case 2:
            clear_screen()
            print("""

█▀▀ █░░█ █▀▀█ ▀▀█▀▀ █▀▀▀ █▀▀█ ▀▀█▀▀ 
█░░ █▀▀█ █▄▄█ ░░█░░ █░▀█ █░░█ ░░█░░ 
▀▀▀ ▀░░▀ ▀░░▀ ░░▀░░ ▀▀▀▀ █▀▀▀ ░░▀░░

Criador: OpenAI (Sam Altman, Greg Brockman, Ilya Sutskever e outros)

Ano de lançamento: 2022

ChatGPT foi criado para tornar os modelos de linguagem da OpenAI acessíveis ao público em geral — sendo lançado como uma interface conversacional sobre o GPT-3.5 e popularizando a IA generativa no mundo inteiro.

Principais características:
    - Geração de texto em linguagem natural;
    - Multimodal (texto, imagens, arquivos e voz);
    - Memória e personalização de conversas;
    - Arquitetura Transformer (GPT);
    - Treinado com RLHF (aprendizado por reforço com feedback humano).

Áreas de aplicação:
    - Assistência e produtividade geral;
    - Programação e depuração de código;
    - Criação de conteúdo e redação;
    - Educação e pesquisa;
    - Atendimento ao cliente e automação.

Modelos da família:
    - GPT-3.5 (base do lançamento original);
    - GPT-4 / GPT-4o (multimodal);
    - o1 / o3 (raciocínio avançado);

Curiosidades:
 - O ChatGPT atingiu 1 milhão de usuários em apenas 5 dias após o lançamento — um recorde histórico de adoção de produto, levando anos para ser superado por qualquer outra plataforma.
 - A OpenAI foi fundada em 2015 como uma organização sem fins lucrativos, tendo entre seus fundadores Elon Musk — que mais tarde se afastou da empresa e se tornou um crítico público dela.
 - GPT significa "Generative Pre-Trained Transformer" — uma referência à arquitetura Transformer, publicada pelo Google em 2017, que se tornou a base de praticamente todos os grandes modelos de linguagem modernos.                 
""")
            input("Pressione ENTER para voltar ao menu")
            main()
        case 3:
            clear_screen()
            print("""

█▀▀▀ █▀▀ █▀▄▀█ ░▀░ █▀▀▄ ░▀░ 
█░▀█ █▀▀ █░▀░█ ▀█▀ █░░█ ▀█▀ 
▀▀▀▀ ▀▀▀ ▀░░░▀ ▀▀▀ ▀░░▀ ▀▀▀
                  
Criador: Google DeepMind (Sundar Pichai e Demis Hassabis)

Ano de lançamento: 2023

Gemini foi criado para ser o modelo de IA mais avançado do Google — multimodal desde sua concepção, capaz de processar texto, imagens, áudio e vídeo, e integrado a todo o ecossistema de produtos da empresa.

Principais características:
    - Nativo multimodal (texto, imagem, áudio e vídeo);
    - Integrado ao ecossistema Google (Search, Gmail, Drive);
    - Múltiplos tamanhos de modelo (Flash, Pro, Ultra);
    - Funciona offline em dispositivos móveis (versão Nano);
    - Desenvolvido pelo Google DeepMind.

Áreas de aplicação:
    - Busca inteligente e assistência pessoal;
    - Criação e edição de conteúdo;
    - Análise de imagens e documentos;
    - Programação e depuração de código;
    - Integração com produtividade (Workspace).

Modelos da família:
    - Gemini Flash (rápido e leve);
    - Gemini Pro (uso geral);
    - Gemini Ultra / Deep Think (tarefas complexas);

Curiosidades:
 - Antes de se chamar Gemini, o chatbot do Google se chamava Bard — renomeado em fevereiro de 2024 para unificar a identidade da IA sob o nome do modelo subjacente.
 - Em março de 2025, o Google anunciou a substituição completa do Google Assistente pelo Gemini em seus dispositivos, encerrando oficialmente a era do assistente de voz lançado em 2016.
 - O Gemini Nano é capaz de rodar diretamente no dispositivo, sem conexão com a nuvem — um feito técnico que permite privacidade e respostas rápidas mesmo offline.
""")
            input("Pressione ENTER para voltar ao menu")
            main()
        case 4:
            clear_screen()
            print("""

█▀▀█ █▀▀ █▀▀█ █▀▀█ █░░ █▀▀ █░█ ░▀░ ▀▀█▀▀ █░░█ 
█░░█ █▀▀ █▄▄▀ █░░█ █░░ █▀▀ ▄▀▄ ▀█▀ ░░█░░ █▄▄█ 
█▀▀▀ ▀▀▀ ▀░▀▀ █▀▀▀ ▀▀▀ ▀▀▀ ▀░▀ ▀▀▀ ░░▀░░ ▄▄▄█

Criador: Aravind Srinivas, Denis Yarats, Johnny Ho e Andy Konwinski

Ano de lançamento: 2022

Perplexity foi criado para reinventar a busca na internet — combinando mecanismos de pesquisa em tempo real com modelos de linguagem para entregar respostas diretas, contextualizadas e com fontes citadas.

Principais características:
    - Busca conversacional em tempo real;
    - Respostas com citação de fontes;
    - Integra múltiplos LLMs (GPT, Claude, Gemini);
    - Modo de busca acadêmica e especializada;
    - Disponível em web, iOS e Android.

Áreas de aplicação:
    - Pesquisa e verificação de informações;
    - Estudo e síntese de conteúdo acadêmico;
    - Jornalismo e fact-checking;
    - Substituição da busca tradicional;
    - Pesquisa técnica e científica.

Modos de busca:
    - Quick Search (busca rápida);
    - Pro Search (pesquisa aprofundada);
    - Deep Research (análise extensa);

Curiosidades:
 - Perplexity se autodenomina um "motor de respostas" — não um chatbot nem um buscador tradicional, mas um híbrido que lê a web por você e entrega o resumo com as fontes embutidas.
 - Seus quatro fundadores vieram de grandes empresas de IA: OpenAI, Meta AI, Google Brain e Databricks — reunindo experiência das principais frentes da pesquisa em inteligência artificial.
 - Tanto a Apple quanto a Meta chegaram a discutir internamente a aquisição da Perplexity, sinalizando o interesse das big techs no modelo de busca conversacional como substituto do Google.                  
""")
            input("Pressione ENTER para voltar ao menu")
            main()
        case 5:
            clear_screen()
            print("""

█▀▀▄ █▀▀ █▀▀ █▀▀█ █▀▀ █▀▀ █▀▀ █░█ 
█░░█ █▀▀ █▀▀ █░░█ ▀▀█ █▀▀ █▀▀ █▀▄ 
▀▀▀░ ▀▀▀ ▀▀▀ █▀▀▀ ▀▀▀ ▀▀▀ ▀▀▀ ▀░▀
                  
Criador: Liang Wenfeng / DeepSeek (China)

Ano de lançamento: 2023

DeepSeek foi criado para provar que é possível desenvolver modelos de IA de ponta com muito menos recursos computacionais — desafiando o domínio americano na corrida global pela inteligência artificial com código aberto e custo reduzido.

Principais características:
    - Código aberto (open source);
    - Arquitetura de Mixture of Experts (MoE);
    - Custo de treinamento drasticamente menor;
    - Janela de contexto de até 128 mil tokens;
    - Alto desempenho em matemática e programação.

Áreas de aplicação:
    - Assistência geral e conversacional;
    - Programação e raciocínio lógico;
    - Matemática e ciências exatas;
    - Integração em produtos e APIs;
    - Pesquisa e desenvolvimento de IA.

Modelos da família:
    - DeepSeek-V3 (uso geral);
    - DeepSeek-R1 (raciocínio avançado);
    - DeepSeek Coder (programação);

Curiosidades:
 - O DeepSeek afirmou ter desenvolvido o modelo V3 com apenas US$ 5,6 milhões — uma fração dos bilhões investidos por OpenAI e Google — causando quedas históricas nas ações da Nvidia e outras gigantes de tecnologia.
 - O lançamento do R1, em janeiro de 2025, fez o valor de mercado da Nvidia despencar US$ 589 bilhões em um único dia, o maior colapso de valor de mercado em um dia na história da bolsa americana.
 - O fundador Liang Wenfeng começou a comprar milhares de chips Nvidia em 2021, antes das sanções dos EUA, prevendo o que viria a seguir — e usando esse estoque para treinar os modelos mesmo com as restrições de exportação.
""")
            input("Pressione ENTER para voltar ao menu")
            main()
        case 6:
            input("Pressione ENTER para voltar ao menu de opções")
            main()
        case _:
            print("Opção inválida.")
            input("Pressione ENTER para voltar ao menu")
            main()
            
def opcoes(opcao: int) ->None:
    match opcao:
        case 1:
            while True:
                print(linguagens())

                try:
                    linguagem = int(input("Escolha a linguagem: "))

                    if linguagem == 11:
                        main()
                        return

                    sobre_linguagens(linguagem)
                    return

                except ValueError:
                    input("Digite um número válido.")
        case 2:
            while True:
                print(tecnologias())

                try:
                    tecnologia = int(input('Escolha uma tecnologia: '))

                    if tecnologia == 5:  # opção VOLTAR
                        main()
                        return

                    sobre_tecnologias(tecnologia)
                    return

                except ValueError:
                    input("Digite um número válido.")
        case 3:
            while True:
                print(llms())

                try:
                    artificial = int(input('Escolha uma IA: '))

                    if artificial == 6:  # opção VOLTAR
                        main()
                        return

                    sobre_ia(artificial)
                    return

                except ValueError:
                    input("Digite um número válido.")
        case 5:
            print("Encerrando...")
        case 4:
            print("Opção de hardware ainda não disponível.")
            input("Pressione ENTER para voltar ao menu")
            main()
        case _:
            print("Opção inválida.")
            input("Pressione ENTER para voltar ao menu")
            main()

if __name__ == "__main__":
    main()
