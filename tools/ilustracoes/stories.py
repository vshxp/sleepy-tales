import sys, json, os
sys.path.insert(0, os.path.dirname(__file__))
from art import *

def P(**base):
    def make(x, y, s=1, **kw):
        return person(x, y, s, **{**base, **kw})
    return make

STORIES = []

def story(slug, title, summary, cover, cover_alt, pages):
    STORIES.append(dict(slug=slug, title=title, summary=summary, cover=cover, pages=pages, cover_alt=cover_alt))

# =====================================================================
# 1. Lia e o dragãozinho
lia = P(skin="medium", hair="#1a1a1a", dress="#8e5cc9", hair_style="curly")
story("princesa-lia-e-o-dragaozinho",
      ("A Princesa Lia e o Dragãozinho", "Princess Lia and the Little Dragon"),
      ("Um dragãozinho verde está com soluço, e cada soluço vira uma bolha! Será que a Lia consegue ajudar?",
       "A little green dragon has the hiccups, and every hiccup makes a bubble! Can Lia help?"),
      svg(sky("day"), sun(), castle(520, 470, .8), ground(), lia(200, 540, 1.1, arms="wave"), dragon(470, 560, .9, flip=True), bubble(430, 370), bubble(470, 330, 10)),
      ("A Princesa Lia acenando ao lado de um dragãozinho verde, em frente ao castelo", "Princess Lia waving next to a little green dragon in front of the castle"),
      [
        (svg(sky("day"), sun(), castle(470, 470, .95), ground(), lia(160, 540, 1.1, arms="up")),
         "Era uma vez um castelo bem grande, lá no alto do morro. No castelo morava a Princesa Lia. Lia gostava de correr, de pular e de rir bem alto: “Ha, ha, ha!”",
         "Once upon a time, there was a very big castle high up on a hill. Princess Lia lived in the castle. Lia loved to run, to jump, and to laugh out loud: “Ha, ha, ha!”",
         "A Princesa Lia feliz em frente ao castelo", "Princess Lia, happy, in front of the castle"),
        (svg(sky("day"), ground(), bush(560, 490, 1.4), flowers([80, 330, 720]), lia(220, 540, 1.1, eyes="o"), text_fx(560, 300, "Hic!", 54, "#ffd93c", -8), text_fx(660, 250, "Hic!", 40, "#ffd93c", 10)),
         "Um dia, Lia ouviu um barulho estranho no jardim: “Hic! Hic! Hic!” Quem será que está fazendo esse barulho?",
         "One day, Lia heard a funny noise in the garden: “Hic! Hic! Hic!” Who could be making that noise?",
         "Lia ouvindo um barulho atrás de uma moita", "Lia hearing a noise behind a bush"),
        (svg(sky("day"), ground(), bush(140, 490, 1.2), dragon(430, 540, 1.3, mouth="o"), bubble(520, 300, 22), bubble(580, 240, 15), bubble(630, 200, 10), text_fx(640, 330, "Hic!", 48, "#ffd93c")),
         "Atrás de uma moita estava um dragãozinho verde. Ele era pequeno, redondo e estava com soluço. “Hic!” E a cada soluço saía uma bolha!",
         "Behind a bush there was a little green dragon. He was small and round, and he had the hiccups. “Hic!” And every hiccup made a bubble!",
         "Um dragãozinho verde soltando bolhas", "A little green dragon blowing bubbles"),
        (svg(sky("day"), ground(), lia(230, 540, 1.1, arms="wave"), dragon(520, 550, 1.1, flip=True), bubble(470, 330, 16), bubble(420, 280, 10), text_fx(400, 200, "Pop!", 44, "#7ccfff")),
         "“Oi, dragãozinho! Eu sou a Lia. Qual é o seu nome?” “Eu sou o Fumaça. Hic!” Pop! Lá se foi mais uma bolha pelo ar.",
         "“Hi, little dragon! I'm Lia. What's your name?” “I'm Smokey. Hic!” Pop! Off went another bubble into the air.",
         "Lia dando oi para o dragãozinho", "Lia saying hi to the little dragon"),
        (svg(sky("day"), ground(), fountain(400, 500, 1.1), lia(170, 545, 1, arms="out"), dragon(620, 550, 1, flip=True), text_fx(400, 250, "Glub, glub!", 40, "#7ccfff")),
         "Lia teve uma ideia: “Vamos beber água!” Fumaça bebeu um golinho: glub, glub, glub... “Hic!” Ainda estava com soluço.",
         "Lia had an idea: “Let's drink some water!” Smokey took a little sip: glug, glug, glug... “Hic!” He still had the hiccups.",
         "Lia e o dragãozinho perto de uma fonte", "Lia and the little dragon by a fountain"),
        (svg(sky("day"), sun(), ground(), lia(260, 470, 1.1, arms="up"), dragon(540, 460, 1, flip=True), text_fx(400, 150, "Pula, pula!", 48, "#ffd93c"), '<path d="M220,540 Q260,520 300,540 M500,540 Q540,520 580,540" stroke="#3f9a4a" stroke-width="5" fill="none"/>'),
         "“Vamos pular!” Lia e Fumaça pularam bem alto: pula, pula, pula! “Hic!” E o soluço continuava.",
         "“Let's jump!” Lia and Smokey jumped up high: jump, jump, jump! “Hic!” And the hiccups kept going.",
         "Lia e o dragãozinho pulando", "Lia and the little dragon jumping"),
        (svg(sky("day"), ground(), lia(330, 545, 1.2, arms="up", eyes="o"), dragon(530, 540, 1.1, flip=True, mouth="o"), text_fx(420, 170, "BU!", 70, "#ff6b8b", -6)),
         "Então Lia chegou bem pertinho, levantou os braços e disse: “BU!” Fumaça levou um sustinho e deu um pulo!",
         "So Lia came up really close, raised her arms and said: “BOO!” Smokey got a little fright and jumped!",
         "Lia fazendo BU para o dragãozinho", "Lia saying BOO to the little dragon"),
        (svg(sky("day"), ground(), lia(260, 545, 1.1, arms="hug"), dragon(500, 545, 1.1, flip=True), heart(380, 250, 2), heart(320, 190, 1.2), heart(450, 180, 1.4)),
         "Silêncio... Nenhum “hic”. O soluço tinha ido embora! “Obrigado, Lia!”, disse Fumaça, com um sorriso enorme.",
         "Silence... No “hic”. The hiccups were gone! “Thank you, Lia!” said Smokey, with a great big smile.",
         "Lia e o dragãozinho felizes, com corações", "Lia and the little dragon, happy, with hearts"),
        (svg(sky("sunset"), castle(560, 470, .7), ground(), lia(200, 545, 1.1, arms="wave"), dragon(400, 550, 1), bubble(470, 360, 18), text_fx(520, 320, "Pop!", 36, "#ffffff")),
         "Desde aquele dia, Lia e Fumaça são melhores amigos e brincam no jardim do castelo todos os dias. E, às vezes, quando Fumaça ri muito... ainda sai uma bolhinha. Pop!",
         "Ever since that day, Lia and Smokey have been best friends, and they play in the castle garden every day. And sometimes, when Smokey laughs a lot... a little bubble still comes out. Pop!",
         "Lia e o dragãozinho ao pôr do sol", "Lia and the little dragon at sunset"),
      ])

# =====================================================================
# 2. Bia e o gatinho
bia = P(skin="light", hair="#c0392b", dress="#5ec26a", hair_style="bun")
story("princesa-bia-e-o-gatinho-novelo",
      ("A Princesa Bia e o Gatinho Novelo", "Princess Bia and Fluffy the Kitten"),
      ("O gatinho da Bia sumiu! Vamos procurar com ela pela cozinha, pela torre e pelo jardim do castelo?",
       "Bia's kitten is missing! Let's look with her in the kitchen, the tower and the castle garden!"),
      svg(indoor(), banner(150, 60), banner(650, 60, "#5bb8ff"), bia(320, 540, 1.2, arms="hug"), cat(480, 540, 1.1), heart(400, 260, 1.5)),
      ("A Princesa Bia com seu gatinho laranja", "Princess Bia with her orange kitten"),
      [
        (svg(indoor(), banner(150, 60), banner(650, 60, "#5bb8ff"), bia(300, 540, 1.2, arms="wave"), cat(500, 540, 1.1), text_fx(560, 360, "Miau!", 44, "#ffa24c")),
         "A Princesa Bia tinha um gatinho chamado Novelo. Novelo era laranja, peludo e adorava brincar. “Miau!”",
         "Princess Bia had a kitten called Fluffy. Fluffy was orange and furry, and he loved to play. “Meow!”",
         "Bia e o gatinho Novelo no castelo", "Bia and Fluffy the kitten in the castle"),
        (svg(indoor(), banner(150, 60), banner(650, 60, "#5bb8ff"), bia(400, 540, 1.2, arms="out", eyes="o"), qmark(560, 260), qmark(240, 300, .8)),
         "Um dia, Bia procurou e procurou, mas não achou o Novelo em lugar nenhum. “Novelo, cadê você?”",
         "One day, Bia looked and looked, but she couldn't find Fluffy anywhere. “Fluffy, where are you?”",
         "Bia procurando o gatinho", "Bia looking for her kitten"),
        (svg(indoor("#f3e0c8"), oven(640, 470, .9), table(330, 520, 1), cake(330, 420, .5, candle=False), bia(140, 540, 1.1, eyes="o"), mouse(470, 560), '<path d="M455,540 L475,520 L480,540Z" fill="#ffd93c"/>'),
         "Bia foi até a cozinha do castelo. Lá tinha panelas, pães e uma torta cheirosa. “Novelo, você está aqui?” Mas só tinha um ratinho comendo queijo. Nhac, nhac!",
         "Bia went to the castle kitchen. There were pots, bread and a yummy-smelling pie. “Fluffy, are you here?” But there was only a little mouse eating cheese. Munch, munch!",
         "Bia na cozinha com um ratinho", "Bia in the kitchen with a little mouse"),
        (svg(indoor("#d9cbe8", "#8a6a9a", "#cbbcdc"), tower_room_window(520, 250, 260, 300, "night", 3), owl(520, 420, 1, sleeping=True), bia(200, 540, 1.1, arms="out"), text_fx(640, 420, "Uuu...", 34, "#ffffff")),
         "Bia subiu a escada da torre: um degrau, dois degraus, três degraus... “Novelo, você está aqui?” Mas só tinha uma coruja dormindo. “Uuu, uuu.”",
         "Bia climbed the tower stairs: one step, two steps, three steps... “Fluffy, are you here?” But there was only an owl, fast asleep. “Hoo, hoo.”",
         "Bia na torre com uma coruja dormindo", "Bia in the tower with a sleeping owl"),
        (svg(sky("day"), sun(), ground(), pond(560, 530, 180, 45), flowers([60, 120, 760]), butterfly(300, 200), butterfly(420, 150, 1, "#ffd93c"), bia(200, 545, 1.1), frog(560, 520), text_fx(560, 400, "Croac!", 40, "#5ec26a")),
         "Bia foi ao jardim. Lá tinha flores, borboletas e um laguinho. “Novelo, você está aqui?” Mas só tinha um sapo pulando. “Croac!”",
         "Bia went to the garden. There were flowers, butterflies and a little pond. “Fluffy, are you here?” But there was only a frog hopping around. “Ribbit!”",
         "Bia no jardim com um sapo", "Bia in the garden with a frog"),
        (svg(indoor(), bed(560, 470, 1.1, "#ff8fc8"), bia(220, 540, 1.1, eyes="sad")),
         "Bia ficou um pouquinho triste e voltou para o quarto. “Onde será que o Novelo foi?”",
         "Bia felt a little sad and went back to her room. “Where could Fluffy be?”",
         "Bia triste no quarto", "Bia, a little sad, in her room"),
        (svg(indoor(), bed(560, 470, 1.1, "#ff8fc8", lump=True), bia(220, 540, 1.1, eyes="o"), text_fx(610, 300, "Miau!", 36, "#ffa24c")),
         "De repente, ela ouviu um barulhinho bem baixinho... “Miau!” Vinha de dentro da cama!",
         "Suddenly, she heard a tiny little sound... “Meow!” It was coming from inside the bed!",
         "Um volume debaixo do cobertor", "A lump under the blanket"),
        (svg(indoor(), bed(560, 470, 1.1, "#ff8fc8"), cat(600, 395, .9, sleeping=True), bia(260, 540, 1.1, arms="up"), text_fx(620, 250, "Z z z", 34, "#ffffff")),
         "Bia levantou o cobertor e... lá estava o Novelo, enroladinho, dormindo quentinho!",
         "Bia lifted the blanket and... there was Fluffy, all curled up, sleeping nice and warm!",
         "O gatinho dormindo na cama", "The kitten sleeping on the bed"),
        (svg(indoor("#cfc6e8", "#7a6aa0", "#c2b8de"), tower_room_window(200, 230, 200, 240, "night", 4), bed(520, 470, 1.1, "#ff8fc8"), bia(500, 470, .9, arms="hug", eyes="closed"), cat(560, 400, .7, sleeping=True), heart(600, 250, 1.3)),
         "“Achei você!”, disse Bia, dando um abraço bem gostoso. Novelo ronronou: “Rrrrr...” E os dois tiraram uma soneca juntinhos. Boa noite, Bia. Boa noite, Novelo.",
         "“I found you!” said Bia, giving him a big cozy hug. Fluffy purred: “Purrrr...” And the two of them took a nap together. Good night, Bia. Good night, Fluffy.",
         "Bia e o gatinho dormindo juntos", "Bia and the kitten sleeping together"),
      ])

# =====================================================================
# 3. Nina e as cores
nina = P(skin="dark", hair="#1a1a1a", dress="#ffd93c", hair_style="puffs")
story("princesa-nina-e-as-cores-do-reino",
      ("A Princesa Nina e as Cores do Reino", "Princess Nina and the Colors of the Kingdom"),
      ("Depois da chuva, o céu ficou cinza. A Nina sai para procurar as cores: vermelho, laranja, amarelo, verde, azul e roxo!",
       "After the rain, the sky turned gray. Nina goes out to find the colors: red, orange, yellow, green, blue and purple!"),
      svg(sky("day"), rainbow(400, 520, 340), castle(400, 480, .55), ground(), nina(400, 560, 1.1, arms="up")),
      ("A Princesa Nina embaixo de um arco-íris", "Princess Nina under a rainbow"),
      [
        (svg(sky("day"), sun(), castle(470, 470, .9), ground(), flowers([60, 700, 760]), nina(170, 545, 1.1, arms="up")),
         "No Reino das Flores morava a Princesa Nina. Nina adorava cores! Toda manhã ela olhava pela janela do castelo e dizia: “Que dia colorido!”",
         "In the Kingdom of Flowers lived Princess Nina. Nina loved colors! Every morning she looked out of the castle window and said: “What a colorful day!”",
         "A Princesa Nina feliz em frente ao castelo", "Princess Nina, happy, in front of the castle"),
        (svg(sky("rain"), cloud(200, 120, 1.2, "#9aa0ad"), cloud(560, 90, 1.4, "#9aa0ad"), rain_drops(), ground("#9aa69a", "#8a958a"), castle(530, 470, .8, "#d8d8d8", "#9a9a9a", "#b0b0b0", "#7a7a7a"), nina(200, 545, 1.1, eyes="o"), qmark(320, 280)),
         "Mas um dia, depois de muita chuva, o céu ficou todo cinza. “Ué! Cadê as cores?”, perguntou Nina.",
         "But one day, after lots of rain, the sky turned all gray. “Huh! Where did the colors go?” asked Nina.",
         "Céu cinza e chuvoso sobre o castelo", "A gray, rainy sky over the castle"),
        (svg(sky("rain"), cloud(300, 100, 1.3, "#9aa0ad"), ground("#9aa69a", "#8a958a"), puddle(250, 550, 1.3), puddle(560, 530), nina(400, 545, 1.1, arms="out"), text_fx(220, 440, "Ploc!", 40, "#7ca8d9"), text_fx(600, 420, "Ploc!", 40, "#7ca8d9")),
         "Nina calçou as botas e saiu para procurar. Ploc, ploc, ploc, pulando nas poças de água.",
         "Nina put on her boots and went out to look. Splish, splash, splosh, jumping in the puddles.",
         "Nina pulando nas poças", "Nina jumping in puddles"),
        (svg(sky("rain"), ground("#9aa69a", "#8a958a"), tree(520, 500, 1.3, "#7a9a7a", "#ff4d4d"), nina(220, 545, 1.1, arms="hold", holding='<circle cx="0" cy="0" r="16" fill="#ff4d4d"/><path d="M0,-16 Q4,-26 10,-24" stroke="#5a3a2a" stroke-width="3" fill="none"/>'), text_fx(250, 250, "Vermelho!", 46, "#ff4d4d")),
         "Debaixo de uma árvore, ela achou uma maçã. “Vermelho!”, disse Nina. “Que maçã vermelhinha!”",
         "Under a tree, she found an apple. “Red!” said Nina. “What a bright red apple!”",
         "Nina segurando uma maçã vermelha", "Nina holding a red apple"),
        (svg(sky("rain"), ground("#9aa69a", "#8a958a"), pond(470, 530, 260, 60), fish(380, 535, 1.2), duckling(560, 530, 1.4), nina(150, 545, 1.1, arms="out"), text_fx(380, 260, "Laranja!", 42, "#ffa24c"), text_fx(570, 330, "Amarelo!", 42, "#ffe05c")),
         "No laguinho, ela viu um peixinho e um patinho. “Laranja!”, disse Nina, apontando o peixinho. “Amarelo!”, disse, apontando o patinho.",
         "In the little pond, she saw a fish and a duckling. “Orange!” said Nina, pointing at the fish. “Yellow!” she said, pointing at the duckling.",
         "Um peixinho laranja e um patinho amarelo no lago", "An orange fish and a yellow duckling in the pond"),
        (svg(sky("rain"), ground("#9aa69a", "#8a958a"), bush(620, 500, 1.1, "#7a9a7a"), frog(330, 545, 1.3), bird(560, 300, 1.6), nina(130, 545, 1.1, arms="wave"), text_fx(330, 400, "Verde!", 42, "#5ec26a"), text_fx(570, 220, "Azul!", 42, "#5bb8ff")),
         "No jardim, um sapinho pulou: “Verde!” E um passarinho cantou no galho: “Azul!” As cores estavam voltando!",
         "In the garden, a little frog hopped: “Green!” And a bird sang on a branch: “Blue!” The colors were coming back!",
         "Um sapo verde e um passarinho azul", "A green frog and a blue bird"),
        (svg(sky("dawn"), ground(), castle(560, 470, .7), flower(330, 540, 2.4, "#a77bff"), nina(160, 545, 1.1, arms="out"), text_fx(330, 300, "Roxo!", 46, "#a77bff")),
         "E bem pertinho do castelo, uma florzinha abriu as pétalas. “Roxo!”, disse Nina, toda contente.",
         "And right next to the castle, a little flower opened its petals. “Purple!” said Nina, very happy.",
         "Uma flor roxa perto do castelo", "A purple flower near the castle"),
        (svg(sky("day"), sun(), rainbow(400, 500, 360), ground(), nina(400, 545, 1.1, arms="up"), butterfly(150, 300, 1, "#ff8fc8"), bird(650, 330, 1)),
         "Então o sol apareceu, e no céu surgiu um arco-íris enorme! “Vermelho, laranja, amarelo, verde, azul e roxo!”, cantou Nina.",
         "Then the sun came out, and a giant rainbow appeared in the sky! “Red, orange, yellow, green, blue and purple!” sang Nina.",
         "Um arco-íris enorme e a Nina feliz", "A giant rainbow and Nina, happy"),
        (svg(sky("sunset"), castle(520, 470, .8), ground(), flowers([80, 140, 700, 760]), nina(220, 545, 1.1, arms="hug"), heart(300, 280, 1.5, "#ff5f5f"), heart(360, 230, 1, "#ffa24c")),
         "Nina deu uma risada gostosa: “As cores estavam aqui o tempo todo! Só estavam esperando a chuva passar.” E o reino ficou colorido de novo.",
         "Nina laughed a happy laugh: “The colors were here all along! They were just waiting for the rain to stop.” And the kingdom was colorful again.",
         "Nina feliz no reino colorido", "Nina, happy, in the colorful kingdom"),
      ])

# =====================================================================
# 4. Sofia, a cavaleira
sofia = P(skin="fair", hair="#7a4a2a", dress="#c9ccd8", hair_style="ponytail", crown=False, knight=True)
def sofia_on_pony(x, y, s=1, **kw):
    return pony(x, y, s, rider=person(-10, -78, 1, skin="fair", hair="#7a4a2a", dress="#c9ccd8", hair_style="ponytail", crown=False, knight=True, **kw))
story("cavaleira-sofia-e-o-ponei-pipoca",
      ("A Cavaleira Sofia e o Pônei Pipoca", "Sofia the Knight and Popcorn the Pony"),
      ("Sofia é uma menina corajosa e cavaleira do castelo. Com o pônei Pipoca, ela sai numa aventura para achar um carneirinho perdido.",
       "Sofia is a brave girl and a knight of the castle. With Popcorn the pony, she sets off on an adventure to find a lost little lamb."),
      svg(sky("day"), sun(), castle(560, 470, .7), ground(), sofia_on_pony(300, 540, 1.1, arms="wave")),
      ("A cavaleira Sofia montada no pônei Pipoca", "Sofia the knight riding Popcorn the pony"),
      [
        (svg(sky("day"), sun(), castle(520, 470, .85), ground(), sofia(170, 545, 1.1, arms="wave"), pony(330, 555, .8)),
         "No castelo das três torres morava Sofia, uma menina muito corajosa. Sofia era cavaleira! Ela tinha um escudo, uma capa vermelha e um pônei chamado Pipoca.",
         "In the castle with three towers lived Sofia, a very brave girl. Sofia was a knight! She had a shield, a red cape and a pony called Popcorn.",
         "A cavaleira Sofia e o pônei em frente ao castelo", "Sofia the knight and the pony in front of the castle"),
        (svg(sky("day"), ground(), flowers([80, 720, 760]), pony(400, 545, 1.4), text_fx(600, 230, "Iiirrrí!", 46, "#ffffff")),
         "Pipoca era branquinho, com manchinhas marrons, e fazia “Iiirrrí!” quando estava feliz.",
         "Popcorn was white with little brown spots, and he went “Neeeigh!” when he was happy.",
         "O pônei Pipoca", "Popcorn the pony"),
        (svg(sky("day"), castle(400, 470, 1), ground(), sheep(620, 550, 1, flip=True), sofia(170, 545, 1.1), text_fx(640, 380, "Béé! Béé!", 40, "#ffffff")),
         "Um dia, uma ovelha chegou chorando no portão do castelo: “Béé! Béé! Meu carneirinho sumiu!”",
         "One day, a sheep came crying to the castle gate: “Baa! Baa! My little lamb is lost!”",
         "Uma ovelha triste no portão do castelo", "A sad sheep at the castle gate"),
        (svg(sky("day"), sun(), ground(), sofia_on_pony(380, 545, 1.1, arms="up"), text_fx(400, 140, "Pocotó, pocotó!", 46, "#ffd93c"), '<path d="M120,520 q20,-10 40,0 M180,540 q20,-10 40,0" stroke="#5fae55" stroke-width="5" fill="none"/>'),
         "“Deixa comigo!”, disse Sofia. Ela subiu no Pipoca e lá foram eles: pocotó, pocotó, pocotó!",
         "“Leave it to me!” said Sofia. She climbed onto Popcorn and off they went: clip-clop, clip-clop, clip-clop!",
         "Sofia galopando no pônei", "Sofia galloping on the pony"),
        (svg(sky("day"), ground(), river(470), bridge(400, 470, 1.1), sofia_on_pony(400, 450, .8), text_fx(160, 180, "Toc, toc, toc", 36, "#ffffff"), text_fx(640, 560, "Chuá!", 36, "#ffffff")),
         "Eles atravessaram a ponte de madeira: toc, toc, toc. Lá embaixo, o rio fazia: chuá, chuá.",
         "They crossed the wooden bridge: knock, knock, knock. Down below, the river went: swish, swoosh.",
         "Sofia atravessando a ponte sobre o rio", "Sofia crossing the bridge over the river"),
        (svg(sky("day"), ground("#5fae55", "#4f9a48"), pine(80, 520, 1.3), pine(700, 520, 1.4), pine(600, 480, 1), pine(180, 470, .9), sofia_on_pony(380, 550, 1, arms="wave"), text_fx(620, 130, "Fiu, fiu...", 38, "#ffffff")),
         "Eles passaram pela floresta, com árvores bem altas. O vento fazia: fiu, fiu. “Carneirinho! Cadê você?”, chamou Sofia.",
         "They rode through the forest, with very tall trees. The wind went: whoo, whoo. “Little lamb! Where are you?” called Sofia.",
         "Sofia na floresta", "Sofia in the forest"),
        (svg(sky("day"), ground("#5fae55", "#4f9a48"), pine(90, 520, 1.2), rock(520, 520, 1.6), sheep(520, 320, 1, small=True), text_fx(560, 220, "Bééé!", 40, "#ffffff"), sofia(220, 545, 1.1, eyes="o")),
         "Lá em cima de uma pedra, bem pequenininho, estava o carneirinho. “Bééé!” Ele tinha subido, mas não sabia descer.",
         "High up on a rock, tiny as could be, was the little lamb. “Baa!” He had climbed up, but he didn't know how to get down.",
         "O carneirinho em cima de uma pedra", "The little lamb on top of a rock"),
        (svg(sky("day"), ground("#5fae55", "#4f9a48"), rock(560, 520, 1.6), sofia(380, 545, 1.2, arms="hold"), sheep(385, 470, 1, small=True), text_fx(250, 230, "Hop!", 52, "#ffd93c")),
         "Sofia abriu os braços com cuidado. “Pode pular, eu seguro você!” E o carneirinho pulou: hop! Direto no colo dela.",
         "Sofia carefully held out her arms. “You can jump, I'll catch you!” And the little lamb jumped: hop! Right into her arms.",
         "Sofia segurando o carneirinho", "Sofia catching the little lamb"),
        (svg(sky("day"), castle(520, 470, .7), ground(), sheep(560, 555, 1, flip=True), sheep(420, 560, 1, flip=True, small=True), sofia(170, 545, 1.1, arms="wave"), heart(480, 330, 1.5), heart(540, 290, 1)),
         "Pocotó, pocotó... Sofia e Pipoca levaram o carneirinho de volta. A mamãe ovelha ficou tão feliz! “Bééé! Obrigada, cavaleira Sofia!”",
         "Clip-clop, clip-clop... Sofia and Popcorn brought the little lamb back home. Mommy sheep was so happy! “Baa! Thank you, Sofia the knight!”",
         "A ovelha e o carneirinho juntos de novo", "The sheep and the little lamb together again"),
        (svg(sky("night"), moon(), night_ground(), castle(560, 470, .7, "#bdb3d9", "#5a4a9a"), sofia(220, 545, 1.1, arms="hug"), pony(380, 555, .8, flip=True), heart(300, 300, 1.3)),
         "Naquela noite, Sofia fez carinho no Pipoca e disse: “Hoje nós fomos muito corajosos.” E Pipoca respondeu baixinho: “Iiirrrí...” Boa noite, cavaleira!",
         "That night, Sofia petted Popcorn and said: “We were very brave today.” And Popcorn answered softly: “Neeeigh...” Good night, brave knight!",
         "Sofia e o pônei à noite", "Sofia and the pony at night"),
      ])

# =====================================================================
# 5. Mel e o bolo do rei
mel = P(skin="tan", hair="#e0b040", dress="#ff8fc8", hair_style="long")
king = P(skin="light", hair="#8a8a8a", dress="#c0392b", hair_style="none", beard=True)
story("princesa-mel-e-o-bolo-do-rei",
      ("A Princesa Mel e o Bolo do Rei", "Princess Mel and the King's Cake"),
      ("É aniversário do Rei! A Mel quer fazer um bolo e pede ajuda às galinhas, à vaca e ao jardim de morangos.",
       "It's the King's birthday! Mel wants to bake a cake, and she gets help from the hens, the cow and the strawberry garden."),
      svg(indoor(), banner(120, 50), banner(680, 50, "#5bb8ff"), table(400, 520, 1.2), cake(400, 400, .8), mel(200, 540, 1.1, arms="up"), king(620, 540, 1.1)),
      ("A Princesa Mel e o Rei com um bolo de aniversário", "Princess Mel and the King with a birthday cake"),
      [
        (svg(sky("day"), sun(), castle(470, 470, .95, flag="#ffd93c"), ground(), mel(160, 545, 1.1, arms="up"), heart(270, 260, 1.2)),
         "Hoje é um dia muito especial no castelo: é aniversário do Rei, o papai da Princesa Mel!",
         "Today is a very special day at the castle: it's the King's birthday, and the King is Princess Mel's daddy!",
         "A Princesa Mel animada em frente ao castelo", "Princess Mel, excited, in front of the castle"),
        (svg(indoor("#f3e0c8"), oven(600, 470, .9), table(300, 540, 1), bowl(300, 440, .8), mel(130, 545, 1.1, arms="out")),
         "“Eu vou fazer um bolo para o papai!”, disse Mel. Mas, para fazer um bolo, a gente precisa de muitas coisas...",
         "“I'm going to bake a cake for Daddy!” said Mel. But to bake a cake, you need lots of things...",
         "Mel na cozinha do castelo", "Mel in the castle kitchen"),
        (svg(sky("day"), ground(), '<path d="M520,470 V300 L640,240 L760,300 V470Z" fill="#c48a4a"/><path d="M500,310 L640,220 L780,310" stroke="#8a5a2a" stroke-width="14" fill="none"/>', chicken(450, 560, 1), chicken(600, 560, 1, flip=True), chicken(720, 555, .8),
              mel(170, 545, 1.1, arms="hold", holding=basket(0, 30, .5, eggs(-30, -45, 3))), text_fx(520, 380, "Có, có, có!", 40, "#ffffff")),
         "Primeiro, ovos. Mel foi até o galinheiro. “Có, có, có!”, disseram as galinhas. E deram três ovos para a Mel: um, dois, três!",
         "First, eggs. Mel went to the hen house. “Cluck, cluck, cluck!” said the hens. And they gave Mel three eggs: one, two, three!",
         "Mel com uma cesta de ovos e as galinhas", "Mel with a basket of eggs and the hens"),
        (svg(sky("day"), sun(), ground(), '<rect x="20" y="440" width="760" height="10" fill="#a0703f"/><rect x="20" y="410" width="760" height="10" fill="#a0703f"/>', cow(500, 560, 1.4), milk_pail(300, 560), mel(150, 545, 1.1, arms="wave"), text_fx(560, 250, "Muuu!", 48, "#ffffff")),
         "Depois, leite. Mel foi visitar a vaca Mimosa. “Muuu!” E a Mimosa deu um baldinho de leite fresquinho.",
         "Next, milk. Mel went to visit Daisy the cow. “Moooo!” And Daisy gave her a little pail of fresh milk.",
         "Mel e a vaca Mimosa com um balde de leite", "Mel and Daisy the cow with a pail of milk"),
        (svg(sky("day"), ground(), "".join(bush(x, 520, .6, "#4fae5a") for x in (420, 560, 700)), "".join(strawberry(x, y, 1.2) for x, y in [(400, 470), (450, 490), (540, 465), (600, 490), (690, 470), (730, 495)]),
              mel(180, 545, 1.1, arms="hold", holding=strawberry(0, 0, 1)), text_fx(260, 240, "Nham!", 46, "#ff4d5e")),
         "Por último, morangos! Mel achou morangos vermelhinhos no jardim. Um para o bolo, um para a boca... nham!",
         "Last of all, strawberries! Mel found bright red strawberries in the garden. One for the cake, one for her mouth... yum!",
         "Mel colhendo morangos", "Mel picking strawberries"),
        (svg(indoor("#f3e0c8"), oven(640, 470, .9), table(320, 540, 1), bowl(320, 440, .8), flour_cloud(300, 300), mel(150, 545, 1.1, arms="up", dress="#ffd1e1"), text_fx(360, 200, "Mexe, mexe!", 42, "#ffffff")),
         "Na cozinha, Mel misturou tudo: mexe, mexe, mexe. A farinha voou para todo lado, e ela ficou toda branquinha! Ha, ha, ha!",
         "In the kitchen, Mel mixed everything together: stir, stir, stir. The flour flew everywhere, and she was all covered in white! Ha, ha, ha!",
         "Mel misturando a massa, com farinha voando", "Mel mixing the batter, with flour flying"),
        (svg(indoor("#f3e0c8"), oven(560, 470, .9, glow=True), table(250, 540, 1), cake(250, 440, .7), mel(110, 545, 1, arms="out")),
         "O bolo foi para o forno. Que cheirinho bom! Quando ficou pronto, Mel colocou os morangos por cima e uma vela bem bonita.",
         "The cake went into the oven. What a lovely smell! When it was ready, Mel put the strawberries on top and a pretty candle.",
         "O bolo pronto com morangos e uma vela", "The finished cake with strawberries and a candle"),
        (svg(indoor(), banner(120, 50), banner(680, 50, "#5bb8ff"), banner(400, 40, "#ffd93c"), mel(280, 540, 1.1, arms="hold", holding=cake(0, -10, .45)), king(540, 540, 1.1), note(150, 260), note(660, 240, 1.2), note(420, 320, .9)),
         "À noite, todo mundo se reuniu no salão do castelo. Mel entrou com o bolo, e todos cantaram: “Parabéns pra você!”",
         "That evening, everyone gathered in the castle hall. Mel came in with the cake, and everybody sang: “Happy birthday to you!”",
         "Mel levando o bolo para o Rei", "Mel bringing the cake to the King"),
        (svg(indoor(), banner(120, 50), banner(680, 50, "#5bb8ff"), table(560, 540, .9), cake(560, 450, .5, lit=False), mel(260, 540, 1.1, arms="hug"), king(360, 540, 1.1, flip=True), heart(310, 240, 1.8), text_fx(600, 270, "Fuuu!", 40, "#ffffff")),
         "O Rei soprou a vela: fuuu! E deu um abraço bem apertado na Mel. “Esse é o bolo mais gostoso do mundo inteiro!”",
         "The King blew out the candle: whoosh! And he gave Mel a great big hug. “This is the yummiest cake in the whole wide world!”",
         "O Rei abraçando a Mel", "The King hugging Mel"),
      ])

# =====================================================================
# 6. Luna e as estrelas
luna = P(skin="medium", hair="#3a2210", dress="#7cc8ff", hair_style="wavy")
queen = P(skin="medium", hair="#3a2210", dress="#5b6ee1", hair_style="wavy", queen=True)
story("princesa-luna-e-as-estrelas-da-torre",
      ("A Princesa Luna e as Estrelas da Torre", "Princess Luna and the Tower Stars"),
      ("Antes de dormir, a Luna olha pela janela da torre e conta as estrelas: uma, duas, três... Uma história para a hora de dormir.",
       "Before bed, Luna looks out of the tower window and counts the stars: one, two, three... A bedtime story."),
      svg(sky("night"), moon(), night_ground(), castle(400, 470, .9, "#bdb3d9", "#5a4a9a"), star(150, 120, 1.4, face=True), star(260, 200, 1, face=True), star(560, 220, 1.2, face=True)),
      ("O castelo à noite com estrelas sorridentes", "The castle at night with smiling stars"),
      [
        (svg(sky("sunset"), castle(400, 470, 1.05), ground(), luna(620, 545, 1, arms="wave")),
         "A Princesa Luna morava no quarto mais alto da torre do castelo. Lá de cima, dava para ver o reino inteirinho.",
         "Princess Luna lived in the very highest room of the castle tower. From up there, she could see the whole kingdom.",
         "O castelo com uma torre alta ao entardecer", "The castle with a tall tower at sunset"),
        (svg(indoor("#cfc6e8", "#7a6aa0", "#c2b8de"), tower_room_window(620, 240, 200, 240, "night", 0), bed(330, 470, 1.1, "#7cc8ff"), luna(220, 540, 1), queen(400, 540, 1.1, flip=True), heart(310, 210, 1.3)),
         "Quando o sol foi dormir, o céu ficou azul-escuro. “Está na hora de dormir, Luna”, disse a Rainha, com um beijinho.",
         "When the sun went to sleep, the sky turned dark blue. “It's time for bed, Luna,” said the Queen, with a little kiss.",
         "A Rainha dando um beijo de boa noite na Luna", "The Queen giving Luna a good night kiss"),
        (svg(indoor("#cfc6e8", "#7a6aa0", "#c2b8de"), tower_room_window(450, 260, 300, 320, "night", 0), luna(180, 545, 1.1, arms="out")),
         "Mas a Luna ainda não estava com sono. Ela foi até a janela e olhou para o céu.",
         "But Luna wasn't sleepy yet. She went to the window and looked up at the sky.",
         "Luna olhando pela janela da torre", "Luna looking out of the tower window"),
        (svg(indoor("#cfc6e8", "#7a6aa0", "#c2b8de"), tower_room_window(450, 260, 300, 320, "night", 1), luna(180, 545, 1.1, arms="wave"), text_fx(450, 520, "1", 60, "#ffe066")),
         "“Uma estrela!”, contou Luna. A estrela piscou para ela: pisca, pisca.",
         "“One star!” counted Luna. The star twinkled at her: twinkle, twinkle.",
         "Uma estrela na janela", "One star in the window"),
        (svg(indoor("#cfc6e8", "#7a6aa0", "#c2b8de"), tower_room_window(450, 260, 300, 320, "night", 3), luna(180, 545, 1.1, arms="up"), text_fx(450, 520, "2, 3", 60, "#ffe066")),
         "“Duas, três estrelas!” Elas brilhavam bem pertinho da lua.",
         "“Two, three stars!” They were shining right next to the moon.",
         "Três estrelas na janela", "Three stars in the window"),
        (svg(indoor("#cfc6e8", "#7a6aa0", "#c2b8de"), tower_room_window(450, 260, 300, 320, "night", 5), luna(180, 545, 1.1, arms="up"), text_fx(450, 520, "4, 5", 60, "#ffe066")),
         "“Quatro, cinco estrelas!” Agora o céu estava cheio de luzinhas.",
         "“Four, five stars!” Now the sky was full of tiny lights.",
         "Cinco estrelas na janela", "Five stars in the window"),
        (svg(indoor("#cfc6e8", "#7a6aa0", "#c2b8de"), tower_room_window(450, 260, 300, 320, "night", 10), luna(180, 545, 1.1, arms="wave", eyes="closed"), text_fx(200, 230, "Aaaah...", 36, "#ffffff")),
         "Luna bocejou: “Aaaah...” E disse boa noite para tudo: “Boa noite, lua. Boa noite, estrelas. Boa noite, castelo.”",
         "Luna yawned: “Aaaah...” And she said good night to everything: “Good night, moon. Good night, stars. Good night, castle.”",
         "Luna bocejando na janela", "Luna yawning at the window"),
        (svg(sky("night"), moon(), night_ground(), tree(420, 520, 1.5, "#2f6a4a"), owl(430, 330, 1.2), text_fx(600, 300, "Uuu, uuu!", 40, "#ffffff")),
         "Lá fora, uma coruja na árvore respondeu: “Uuu, uuu! Boa noite, princesa.”",
         "Outside, an owl in a tree answered: “Hoo, hoo! Good night, princess.”",
         "Uma coruja na árvore à noite", "An owl in a tree at night"),
        (svg(indoor("#a99fcf", "#5a4a80", "#9a90c4"), tower_room_window(170, 230, 180, 220, "night", 6), bed(480, 470, 1.3, "#7cc8ff"), luna(380, 445, .85, eyes="closed", arms="hug"), '<path d="M330,400 H640 V440 H330Z" fill="#7cc8ff"/>', text_fx(560, 280, "Z z z", 40, "#ffffff")),
         "Luna deitou na sua cama quentinha, fechou os olhos devagar... e sonhou com estrelas. Boa noite, Luna. Boa noite, você também.",
         "Luna lay down in her cozy bed, slowly closed her eyes... and dreamed of stars. Good night, Luna. Good night to you too.",
         "Luna dormindo na cama", "Luna asleep in her bed"),
      ])

# =====================================================================
# 7. Clara e os patinhos
clara = P(skin="brown", hair="#1a1a1a", dress="#ffa24c", hair_style="braids")
def ducklings(n, x0, y, gap=55, flip=False):
    return "".join(duckling(x0 + i * gap, y + (i % 2) * 8, 1, flip) for i in range(n))
story("princesa-clara-e-os-patinhos",
      ("A Princesa Clara e os Patinhos", "Princess Clara and the Ducklings"),
      ("A Clara conta os patinhos do lago todo dia: um, dois, três, quatro, cinco. Mas hoje está faltando um!",
       "Every day, Clara counts the ducklings in the pond: one, two, three, four, five. But today one is missing!"),
      svg(sky("day"), sun(), castle(560, 420, .6), ground(), pond(420, 530, 330, 60), duck(300, 530, .9), ducklings(5, 390, 525), clara(120, 545, 1.1, arms="wave")),
      ("A Princesa Clara com a pata e os patinhos no lago", "Princess Clara with the mother duck and ducklings in the pond"),
      [
        (svg(sky("day"), sun(), castle(400, 440, .8), ground(), pond(400, 540, 380, 55), duck(260, 545, .8), ducklings(5, 360, 545), clara(90, 545, 1)),
         "Em volta do castelo da Princesa Clara tinha um laguinho de água azul. Lá morava a Dona Pata com seus cinco patinhos.",
         "Around Princess Clara's castle there was a little pond of blue water. Mrs. Duck lived there with her five ducklings.",
         "O castelo com um lago e patinhos", "The castle with a pond and ducklings"),
        (svg(sky("day"), ground(), pond(500, 530, 280, 60), duck(420, 530, 1), ducklings(5, 510, 530), clara(150, 545, 1.1, arms="wave"), text_fx(500, 330, "Quá, quá, quá!", 44, "#ffffff")),
         "Toda manhã, Clara ia dar bom dia: “Bom dia, Dona Pata! Bom dia, patinhos!” E eles respondiam: “Quá, quá, quá!”",
         "Every morning, Clara went to say good morning: “Good morning, Mrs. Duck! Good morning, ducklings!” And they answered: “Quack, quack, quack!”",
         "Clara dando bom dia aos patinhos", "Clara saying good morning to the ducklings"),
        (svg(sky("day"), ground(), pond(470, 530, 300, 60), ducklings(5, 300, 530, 80), "".join(text_fx(316 + i * 80, 450, str(i + 1), 40, "#ffe05c") for i in range(5)), clara(120, 545, 1.1, arms="out")),
         "Clara contava os patinhos: um, dois, três, quatro, cinco. Todos ali!",
         "Clara counted the ducklings: one, two, three, four, five. All there!",
         "Cinco patinhos contados", "Five ducklings, counted"),
        (svg(sky("day"), ground(), pond(470, 530, 300, 60), ducklings(4, 300, 530, 80), "".join(text_fx(316 + i * 80, 450, str(i + 1), 40, "#ffe05c") for i in range(4)), qmark(636, 470, .8), clara(120, 545, 1.1, eyes="o")),
         "Mas um dia ela contou: um, dois, três, quatro... “Ué! Está faltando um patinho!”",
         "But one day she counted: one, two, three, four... “Oh no! One duckling is missing!”",
         "Só quatro patinhos no lago", "Only four ducklings in the pond"),
        (svg(sky("day"), ground(), pond(520, 530, 240, 55), duck(520, 530, 1.1, flip=True), clara(200, 545, 1.1, arms="out"), text_fx(540, 330, "Quá! Quá!", 44, "#ffffff")),
         "A Dona Pata ficou preocupada: “Quá! Quá!” E Clara disse: “Não se preocupe, Dona Pata. Eu vou procurar!”",
         "Mrs. Duck was worried: “Quack! Quack!” And Clara said: “Don't worry, Mrs. Duck. I'll go and look!”",
         "Clara conversando com a Dona Pata", "Clara talking to Mrs. Duck"),
        (svg(sky("day"), ground(), river(500), bridge(560, 480, .9), flowers([60, 110, 160, 210]), clara(330, 545, 1.1, arms="out"), qmark(150, 330, .8), qmark(560, 300, .8)),
         "Clara procurou atrás das flores. Não estava lá. Procurou embaixo da ponte. Também não estava.",
         "Clara looked behind the flowers. It wasn't there. She looked under the bridge. It wasn't there either.",
         "Clara procurando perto das flores e da ponte", "Clara looking by the flowers and the bridge"),
        (svg(sky("day"), ground(), bucket(500, 545, 1.4), duckling(500, 430, 1.2), clara(220, 545, 1.1, eyes="o"), text_fx(560, 330, "Piu, piu!", 40, "#ffe05c")),
         "Então ela ouviu um “piu, piu” bem fininho... Vinha de dentro de um balde! O patinho tinha caído lá dentro e não conseguia sair.",
         "Then she heard a tiny little “peep, peep”... It was coming from inside a bucket! The duckling had fallen in and couldn't get out.",
         "Um patinho dentro de um balde", "A duckling inside a bucket"),
        (svg(sky("day"), ground(), pond(500, 530, 250, 60), duck(560, 530, 1, flip=True), duckling(430, 520, 1.1), clara(200, 545, 1.1, arms="out"), text_fx(430, 430, "Splash!", 44, "#7cc8ff")),
         "Clara pegou o patinho com muito cuidado e levou de volta para o lago. Splash! Ele nadou direto para a mamãe.",
         "Clara picked up the duckling very carefully and took it back to the pond. Splash! It swam straight to its mommy.",
         "O patinho nadando de volta para a mamãe", "The duckling swimming back to its mommy"),
        (svg(sky("sunset"), castle(560, 420, .6), ground(), pond(470, 530, 300, 60), duck(330, 530, .9), ducklings(5, 410, 528, 60), clara(110, 545, 1.1, arms="up"), heart(470, 360, 1.5), heart(530, 320, 1)),
         "Clara contou de novo: um, dois, três, quatro, cinco! “Todos aqui!” E os patinhos fizeram uma festa: “Quá, quá, quá!”",
         "Clara counted again: one, two, three, four, five! “Everyone's here!” And the ducklings had a party: “Quack, quack, quack!”",
         "Todos os patinhos juntos e a Clara feliz", "All the ducklings together and Clara, happy"),
      ])

# =====================================================================
# 8. Duda e a coroa sumida
duda = P(skin="light", hair="#1a1a1a", dress="#2fb3a0", hair_style="short")
story("princesa-duda-e-a-coroa-sumida",
      ("A Princesa Duda e a Coroa Sumida", "Princess Duda and the Missing Crown"),
      ("A coroa da Duda sumiu! Ela pergunta para o cachorro, para o cavalo e para o passarinho. Quem será que pegou?",
       "Duda's crown is gone! She asks the dog, the horse and the little bird. Who could have taken it?"),
      svg(sky("day"), sun(), ground(), flowers([80, 700, 750]), duda(260, 545, 1.1, arms="wave", crown=False, flower_crown=True), bunny(500, 550, 1.1, crown=True)),
      ("A Princesa Duda com uma coroa de flores e um coelhinho de coroa", "Princess Duda with a flower crown and a bunny wearing a crown"),
      [
        (svg(sky("day"), sun(), castle(480, 470, .9), ground(), duda(170, 545, 1.1, arms="up"), sparkle(140, 310), sparkle(200, 300, .7)),
         "A Princesa Duda tinha uma coroa dourada, brilhante e muito bonita. Ela usava a coroa todos os dias.",
         "Princess Duda had a golden crown, shiny and very pretty. She wore her crown every single day.",
         "A Princesa Duda com sua coroa dourada", "Princess Duda with her golden crown"),
        (svg(indoor(), mirror(560, 470, 1.1), bed(220, 470, .9, "#2fb3a0"), duda(420, 545, 1.1, arms="up", crown=False, eyes="o"), qmark(420, 280)),
         "Uma manhã, Duda acordou, olhou no espelho e... “Cadê a minha coroa?” A coroa tinha sumido!",
         "One morning, Duda woke up, looked in the mirror and... “Where's my crown?” The crown was gone!",
         "Duda sem a coroa em frente ao espelho", "Duda without her crown, in front of the mirror"),
        (svg(sky("day"), castle(560, 440, .6), ground(), duda(200, 545, 1.1, crown=False, arms="out"), dog(470, 555, 1.2, flip=True), text_fx(470, 360, "Au, au!", 44, "#ffffff")),
         "Duda perguntou para o cachorro do castelo: “Você viu a minha coroa?” “Au, au! Não vi, não.”",
         "Duda asked the castle dog: “Have you seen my crown?” “Woof, woof! No, I haven't.”",
         "Duda conversando com o cachorro", "Duda talking to the dog"),
        (svg(sky("day"), ground(), '<rect x="380" y="440" width="400" height="10" fill="#a0703f"/><rect x="380" y="400" width="400" height="10" fill="#a0703f"/>', pony(540, 555, 1.1, "#a0703f", "#7a5030", "#3b2a2a", flip=True), duda(180, 545, 1.1, crown=False, arms="out"), text_fx(480, 280, "Iiirrrí!", 44, "#ffffff")),
         "Perguntou para o cavalo: “Você viu a minha coroa?” “Iiirrrí! Não vi, não.”",
         "She asked the horse: “Have you seen my crown?” “Neeeigh! No, I haven't.”",
         "Duda conversando com o cavalo", "Duda talking to the horse"),
        (svg(sky("day"), ground(), tree(520, 500, 1.3), bird(510, 300, 1.6, flip=True), duda(200, 545, 1.1, crown=False, arms="out"), sparkle(660, 470), text_fx(360, 240, "Piu, piu!", 40, "#5bb8ff")),
         "Perguntou para o passarinho: “Você viu a minha coroa?” “Piu, piu! Eu vi uma coisa brilhando lá no jardim!”",
         "She asked the little bird: “Have you seen my crown?” “Tweet, tweet! I saw something shiny over in the garden!”",
         "Duda conversando com o passarinho na árvore", "Duda talking to the bird in the tree"),
        (svg(sky("day"), ground(), bush(560, 500, 1.2), flowers([80, 140, 720]), sparkle(560, 380, 1.4), sparkle(610, 410), duda(260, 545, 1.1, crown=False, eyes="o")),
         "Duda correu para o jardim. Ela olhou para um lado, olhou para o outro... e viu uma coisa dourada pulando atrás da moita!",
         "Duda ran to the garden. She looked this way, she looked that way... and saw something golden hopping behind a bush!",
         "Algo dourado brilhando atrás da moita", "Something golden shining behind a bush"),
        (svg(sky("day"), ground(), flowers([80, 700, 760]), bunny(470, 550, 1.4, crown=True), duda(200, 545, 1.1, crown=False, arms="out", eyes="o")),
         "Era um coelhinho! E na cabeça dele estava... a coroa da Duda! “Desculpa”, disse o coelhinho, envergonhado. “Eu só queria ser rei por um dia.”",
         "It was a little bunny! And on his head was... Duda's crown! “Sorry,” said the bunny, a bit shy. “I just wanted to be king for one day.”",
         "Um coelhinho usando a coroa da Duda", "A bunny wearing Duda's crown"),
        (svg(sky("day"), ground(), flowers([60, 120, 680, 740]), duda(260, 545, 1.1, crown=False, flower_crown=True, arms="up"), bunny(500, 550, 1.2, crown=True), text_fx(380, 230, "Ha, ha!", 44, "#ffd93c")),
         "Duda riu: “Ha, ha! Tudo bem, coelhinho. Vamos brincar de reis juntos?” Ela fez uma coroa de flores para ela e deixou o coelhinho ficar com a coroa dourada até a hora do lanche.",
         "Duda laughed: “Ha, ha! That's okay, little bunny. Shall we play kings and queens together?” She made a flower crown for herself and let the bunny keep the golden crown until snack time.",
         "Duda com coroa de flores e o coelhinho de coroa", "Duda with a flower crown and the bunny with a crown"),
        (svg(sky("sunset"), castle(560, 440, .6), ground(), duda(230, 545, 1.1, crown=False, flower_crown=True, arms="hug"), bunny(400, 550, 1, crown=True), heart(320, 280, 1.6)),
         "E naquela tarde, o jardim teve uma princesa e um rei coelho, brincando felizes até o sol se pôr.",
         "And that afternoon, the garden had a princess and a bunny king, playing happily until the sun went down.",
         "Duda e o coelhinho brincando ao pôr do sol", "Duda and the bunny playing at sunset"),
      ])

# =====================================================================
# 9. Alice e o baile dos bichinhos
alice = P(skin="tan", hair="#6a3a1a", dress="#e84a5f", hair_style="wavy")
story("princesa-alice-e-o-baile-dos-bichinhos",
      ("A Princesa Alice e o Baile dos Bichinhos", "Princess Alice and the Animal Ball"),
      ("Choveu e os convidados não vieram ao baile. Mas quem bate na porta? Um sapo, um coelho, um pato e um ratinho!",
       "It rained and the guests couldn't come to the ball. But who's knocking at the door? A frog, a bunny, a duck and a little mouse!"),
      svg(indoor(), banner(120, 50, "#e84a5f"), banner(680, 50, "#ffd93c"), alice(400, 540, 1.1, arms="up"), frog(160, 555), bunny(260, 560, .8), duck(570, 560, .8), mouse(680, 565), note(300, 250), note(520, 230, 1.2)),
      ("A Princesa Alice dançando com os bichinhos", "Princess Alice dancing with the animals"),
      [
        (svg(indoor(), banner(120, 50, "#e84a5f"), banner(680, 50, "#ffd93c"), alice(400, 540, 1.2, arms="up"), sparkle(280, 400), sparkle(520, 380), text_fx(400, 230, "Gira, gira!", 44, "#e84a5f")),
         "No castelo ia ter um baile! A Princesa Alice estava muito animada. Ela colocou o seu vestido vermelho, que gira, gira, gira.",
         "There was going to be a ball at the castle! Princess Alice was so excited. She put on her red dress, the one that twirls, twirls, twirls.",
         "Alice girando com o vestido vermelho", "Alice twirling in her red dress"),
        (svg(indoor(), throne_hall_window(250, 330, True), throne_hall_window(550, 330, True), alice(400, 545, 1.1, eyes="sad")),
         "Mas começou uma chuva bem forte, e os convidados não puderam vir. O salão ficou vazio. “Ah, que pena...”, disse Alice.",
         "But a big storm started, and the guests couldn't come. The hall was empty. “Oh, what a shame...” said Alice.",
         "Alice triste no salão vazio com chuva na janela", "Alice, sad, in the empty hall with rain at the window"),
        (svg(indoor(), door(200, 470, 1.2, open_=True), frog(220, 560, 1), alice(480, 545, 1.1, arms="out"), text_fx(220, 200, "Toc, toc!", 40, "#ffffff")),
         "Então alguém bateu na porta: toc, toc, toc! Era um sapo, todo molhado. “Posso entrar? Está chovendo muito!” “Claro!”, disse Alice.",
         "Then someone knocked on the door: knock, knock, knock! It was a frog, all wet. “May I come in? It's raining so hard!” “Of course!” said Alice.",
         "Um sapo molhado na porta do castelo", "A wet frog at the castle door"),
        (svg(indoor(), door(130, 470, 1.1, open_=True), frog(260, 560, .8), bunny(370, 560, .9), duck(500, 560, .8), mouse(620, 565), alice(720, 545, 1, arms="wave", flip=True), text_fx(400, 230, "Toc, toc!", 40, "#ffffff")),
         "Toc, toc, toc! Era um coelho. Toc, toc, toc! Era um pato. Toc, toc! Era um ratinho bem pequenininho. “Entrem, entrem!”",
         "Knock, knock, knock! It was a bunny. Knock, knock, knock! It was a duck. Knock, knock! It was a teeny tiny mouse. “Come in, come in!”",
         "O coelho, o pato e o ratinho chegando", "The bunny, the duck and the mouse arriving"),
        (svg(indoor(), banner(120, 50, "#e84a5f"), banner(680, 50, "#ffd93c"), alice(400, 545, 1.1, arms="up"), frog(170, 560, .8), bunny(620, 560, .9), note(260, 280), note(540, 250, 1.2), note(400, 180), text_fx(400, 120, "Lá, lá, lá!", 40, "#5b4bb5")),
         "Alice teve uma ideia: “Vamos fazer o baile dos bichinhos!” E a música começou: lá, lá, lá!",
         "Alice had an idea: “Let's have an animal ball!” And the music began: la, la, la!",
         "Alice começando o baile com música", "Alice starting the ball with music"),
        (svg(indoor(), banner(400, 40, "#ffd93c"), frog(250, 470, 1.2), bunny(540, 560, 1.2), note(150, 250), note(660, 260), text_fx(250, 290, "Hop, hop!", 40, "#5ec26a"), '<path d="M200,540 q50,-30 100,0" stroke="#8a6440" stroke-width="4" fill="none" stroke-dasharray="6 6"/>'),
         "O sapo dançou pulando: hop, hop! E o coelho dançou balançando as orelhas: balança, balança.",
         "The frog danced by hopping: hop, hop! And the bunny danced by wiggling his ears: wiggle, wiggle.",
         "O sapo pulando e o coelho dançando", "The frog hopping and the bunny dancing"),
        (svg(indoor(), banner(400, 40, "#ffd93c"), duck(250, 560, 1.2), mouse(550, 560, 1.5), '<path d="M500,470 a50,20 0 1,0 100,0 a50,20 0 1,0 -100,0" stroke="#8a6440" stroke-width="4" fill="none" stroke-dasharray="6 6"/>', text_fx(260, 340, "Quá, quá!", 40, "#ffffff"), text_fx(560, 380, "Roda, roda!", 36, "#ffffff")),
         "O pato dançou rebolando: quá, quá! E o ratinho dançou rodando, rodando, até ficar tontinho.",
         "The duck danced by waddling: quack, quack! And the little mouse danced by spinning around and around, until he was all dizzy.",
         "O pato rebolando e o ratinho rodando", "The duck waddling and the mouse spinning"),
        (svg(indoor(), banner(120, 50, "#e84a5f"), banner(680, 50, "#ffd93c"), alice(400, 545, 1.1, arms="up"), frog(150, 560, .7), bunny(250, 560, .7), duck(560, 560, .7), mouse(670, 565, .9), text_fx(400, 200, "Clap, clap, clap!", 42, "#ffd93c"), sparkle(300, 380), sparkle(500, 360)),
         "E a Alice? A Alice girou, girou com o seu vestido vermelho, e todos bateram palmas: clap, clap, clap!",
         "And Alice? Alice twirled and twirled in her red dress, and everybody clapped: clap, clap, clap!",
         "Alice girando e os bichinhos aplaudindo", "Alice twirling and the animals clapping"),
        (svg(sky("night"), moon(), night_ground(), castle(560, 470, .7, "#bdb3d9", "#5a4a9a"), alice(200, 545, 1, arms="wave"), frog(330, 560, .6), bunny(400, 560, .6), duck(470, 565, .6), mouse(530, 570, .8)),
         "Quando a chuva parou, os bichinhos voltaram para casa, cansados e felizes. “Foi o melhor baile de todos!”, disse Alice. Boa noite, bichinhos!",
         "When the rain stopped, the animals went home, tired and happy. “That was the best ball ever!” said Alice. Good night, little animals!",
         "Alice dando tchau para os bichinhos à noite", "Alice waving goodbye to the animals at night"),
      ])

# =====================================================================
# 10. Zoe e a sementinha
zoe = P(skin="brown", hair="#2a1a10", dress="#c39be0", hair_style="curly")
story("princesa-zoe-e-a-sementinha-magica",
      ("A Princesa Zoe e a Sementinha Mágica", "Princess Zoe and the Magic Seed"),
      ("A Zoe planta uma sementinha e cuida dela todo dia. Ela cresce, cresce, cresce... até virar a maior flor do reino!",
       "Zoe plants a little seed and takes care of it every day. It grows, and grows, and grows... into the biggest flower in the kingdom!"),
      svg(sky("day"), castle(620, 470, .6), ground(), stem_plant(380, 500, 360, 90), zoe(180, 545, 1.1, arms="up"), butterfly(520, 150), butterfly(250, 200, 1, "#ffd93c")),
      ("A Princesa Zoe e uma flor gigante colorida", "Princess Zoe and a giant colorful flower"),
      [
        (svg(sky("day"), sun(), castle(560, 460, .7), ground(), flowers([80, 380, 440, 720]), butterfly(300, 250), butterfly(460, 200, 1, "#ffd93c"), zoe(200, 545, 1.1, arms="out")),
         "A Princesa Zoe adorava o jardim do castelo. Lá tinha flores, borboletas e minhoquinhas que faziam cócegas.",
         "Princess Zoe loved the castle garden. There were flowers, butterflies and little worms that tickled.",
         "Zoe no jardim do castelo com borboletas", "Zoe in the castle garden with butterflies"),
        (svg(sky("day"), ground(), tree(560, 500, 1.2), bird(420, 250, 1.4, flip=True), seed(320, 330, 1.2), sparkle(350, 300, .7), zoe(260, 545, 1.1, arms="up"), text_fx(450, 180, "Piu!", 40, "#5bb8ff")),
         "Um dia, um passarinho deixou cair uma sementinha bem na mão da Zoe. “Piu! É uma semente mágica!”",
         "One day, a little bird dropped a tiny seed right into Zoe's hand. “Tweet! It's a magic seed!”",
         "Um passarinho dando uma semente para a Zoe", "A bird giving Zoe a seed"),
        (svg(sky("day"), ground(), mound(470, 520), seed(470, 505), sparkle(480, 460), zoe(300, 545, 1.1, arms="hold"), text_fx(500, 300, "Cresça, sementinha!", 38, "#5ec26a")),
         "Zoe fez um buraquinho na terra e plantou a semente. “Cresça, sementinha!”",
         "Zoe made a little hole in the ground and planted the seed. “Grow, little seed!”",
         "Zoe plantando a semente", "Zoe planting the seed"),
        (svg(sky("day"), sun(660, 110, 60), ground(), mound(430, 525), zoe(220, 545, 1.1, arms="out"), watering_can(320, 480, 1, pouring=True), text_fx(480, 330, "Chuá, chuá!", 38, "#5bb8ff")),
         "Todo dia, Zoe regava a sementinha: chuá, chuá. E o sol esquentava a terra, bem quentinho.",
         "Every day, Zoe watered the little seed: splish, splash. And the sun warmed up the ground, nice and cozy.",
         "Zoe regando a terra com o sol brilhando", "Zoe watering the ground with the sun shining"),
        (svg(sky("dawn"), ground(), sprout(470, 520, 1.3), zoe(260, 545, 1.1, arms="up", eyes="o"), sparkle(500, 430), sparkle(440, 410, .7)),
         "Uma manhã, apareceu um brotinho verde! Ele era pequenininho, do tamanho de um dedinho.",
         "One morning, a little green sprout popped up! It was teeny tiny, as small as a little finger.",
         "Um brotinho verde nascendo", "A little green sprout coming up"),
        (svg(sky("day"), ground(), stem_plant(480, 520, 200), zoe(330, 545, 1.1, arms="out"), text_fx(620, 300, "Cresce, cresce!", 38, "#5ec26a")),
         "O brotinho cresceu, cresceu... até ficar do tamanho da Zoe!",
         "The sprout grew and grew... until it was as tall as Zoe!",
         "A planta do tamanho da Zoe", "The plant as tall as Zoe"),
        (svg(sky("day"), castle(640, 470, .55), ground(), stem_plant(400, 520, 480), zoe(230, 545, 1, arms="up", eyes="o"), text_fx(600, 160, "Mais alto!", 40, "#5ec26a")),
         "E cresceu mais ainda! Ficou mais alta que o muro, mais alta que a torre do castelo...",
         "And it grew even more! Taller than the wall, taller than the castle tower...",
         "A planta mais alta que o castelo", "The plant taller than the castle"),
        (svg(sky("day"), ground(), stem_plant(420, 520, 360, 110), zoe(200, 545, 1.1, arms="up"), butterfly(560, 160, 1.2), butterfly(620, 240, 1, "#ffd93c"), butterfly(280, 140, 1, "#7cc8ff"), sparkle(560, 300), sparkle(300, 240)),
         "Lá em cima, abriu uma flor gigante, de todas as cores! E de dentro da flor saíram muitas borboletas brilhantes.",
         "At the very top, a giant flower opened up, with every color there is! And lots of shiny butterflies flew out of it.",
         "Uma flor gigante colorida com borboletas", "A giant colorful flower with butterflies"),
        (svg(sky("sunset"), castle(650, 470, .55), ground(), stem_plant(420, 520, 330, 100), zoe(240, 545, 1.1, arms="hug"), bunny(560, 555, .7), bird(520, 260, 1), heart(320, 320, 1.4)),
         "Agora, todo mundo do reino vem visitar a flor da Zoe. E a Zoe sempre diz: “Tudo começa com uma sementinha... e muito carinho.”",
         "Now everyone in the kingdom comes to visit Zoe's flower. And Zoe always says: “Everything starts with a tiny seed... and lots of love.”",
         "Zoe feliz ao lado da flor gigante", "Zoe, happy, next to the giant flower"),
      ])

# =====================================================================
def write_all(root):
    slugs = []
    for st in STORIES:
        d = os.path.join(root, "stories", st["slug"])
        os.makedirs(os.path.join(d, "assets"), exist_ok=True)
        open(os.path.join(d, "assets", "capa.svg"), "w").write(st["cover"])
        import shutil
        shutil.copyfile(os.path.join(root, "stories", "a-estrela-sonolenta", "index.html"), os.path.join(d, "index.html"))
        pages, pt_pages, en_pages, pt_alts, en_alts = [], {}, {}, {}, {}
        for i, (art_svg, pt, en, pt_alt, en_alt) in enumerate(st["pages"], 1):
            pid = f"p{i}"
            name = f"pagina-{i}.svg"
            open(os.path.join(d, "assets", name), "w").write(art_svg)
            pages.append({"id": pid, "image": f"assets/{name}"})
            pt_pages[pid], en_pages[pid], pt_alts[pid], en_alts[pid] = pt, en, pt_alt, en_alt
        data = {
            "id": st["slug"],
            "defaultLanguage": "pt-BR",
            "ageRating": {"min": 2},
            "cover": "assets/capa.svg",
            "pages": pages,
            "translations": {
                "pt-BR": {"languageName": "Português", "title": st["title"][0], "author": "Sleepy Tales",
                          "summary": st["summary"][0], "coverAlt": st["cover_alt"][0], "pages": pt_pages,
                          "imageAlts": pt_alts, "end": "Fim"},
                "en": {"languageName": "English", "title": st["title"][1], "author": "Sleepy Tales",
                       "summary": st["summary"][1], "coverAlt": st["cover_alt"][1], "pages": en_pages,
                       "imageAlts": en_alts, "end": "The End"},
            },
        }
        txt = json.dumps(data, ensure_ascii=False, indent=2)
        # mantém cada página em uma linha, como na primeira história
        import re
        txt = re.sub(r'\{\n\s+"id": "(p\d+)",\n\s+"image": "([^"]+)"\n\s+\}', r'{ "id": "\1", "image": "\2" }', txt)
        txt = re.sub(r'"ageRating": \{\n\s+"min": 2\n\s+\}', '"ageRating": { "min": 2 }', txt)
        open(os.path.join(d, "story.json"), "w").write(txt + "\n")
        slugs.append(st["slug"])
    return slugs

if __name__ == "__main__":
    root = sys.argv[1]
    slugs = write_all(root)
    idx_path = os.path.join(root, "stories", "index.json")
    idx = json.load(open(idx_path))
    for s in slugs:
        if s not in idx["stories"]:
            idx["stories"].append(s)
    open(idx_path, "w").write(json.dumps(idx, ensure_ascii=False, indent=2) + "\n")
    print(len(slugs), "stories,", sum(len(s["pages"]) for s in STORIES), "pages")
