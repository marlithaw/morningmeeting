SE_WEEK = 11
ART = 'art8'
SE_SLUG = 'week-11-new-year-strong-start'
IXL_WEEK = 19
THEME = ('New Year, Strong Start', 'Año nuevo, comienzo fuerte')
SDAYS = ['tue', 'wed', 'thu', 'fri']
DATE = {'tue': ('Tuesday January 5', 'martes'), 'wed': ('Wednesday January 6', 'miércoles'), 'thu': ('Thursday January 7', 'jueves'), 'fri': ('Friday January 8', 'viernes')}
SHORT = {'tue': ('Tuesday, Jan 5', 'martes 5 ene'), 'wed': ('Wednesday, Jan 6', 'miércoles 6 ene'), 'thu': ('Thursday, Jan 7', 'jueves 7 ene'), 'fri': ('Friday, Jan 8', 'viernes 8 ene')}
DAYN = {'mon': 1, 'tue': 2, 'wed': 3, 'thu': 4, 'fri': 5}
DAYNUM = {'tue': 5, 'wed': 6, 'thu': 7, 'fri': 8}
RANGE = 'January 5–8'
RANGE_ASCII = 'January 5-8'
FIRST_DAY = 5
FRI_LABEL = 'Friday, January 8'
MM = {'tue': (1, 'Back to the Matchbook Way', 'De vuelta al estilo Matchbook'), 'wed': (2, 'Rested and Ready', 'Descansados y listos'), 'thu': (3, 'Celebrate the Matchbook Way', 'Celebramos al estilo Matchbook')}
MMSLUG = 'week-19-new-year-strong-start'
SBANDS = ['k1', '23', '45', '68']
SBL = {'k1': 'K–1', '23': '2–3', '45': '4–5', '68': '6–8'}
GRADES = {'k1': [], '23': ['3'], '45': ['4', '5'], '68': ['6', '7', '8']}
SUB = 'Four school days. Practice the routines, choose one small goal, celebrate each other, and start the year strong.'

# Students return Tuesday, so there is no Monday check-in this week.
MON_REV = {}; MON_KEY = {}; SPARK_MON = {}

# Tuesday Picture of the Day
TUE_DO = {
 'k1': ('Look at the line. What are their feet doing? What are their hands doing? Point and tell a friend.', 'Mira la fila. ¿Qué hacen sus pies? ¿Qué hacen sus manos? Señala y dile a un amigo.'),
 '23': ('Look at the picture. One student is sharing. What are the other students doing? Write one sentence.', 'Mira la imagen. Un estudiante está compartiendo. ¿Qué hacen los demás? Escribe una oración.'),
 '45': ('What time of day is it, and what routine do you see? Use two clues from the picture.', '¿Qué hora del día es y qué rutina ves? Usa dos pistas de la imagen.'),
 '68': ('There is one minute until class. Make a claim: who is handling it best? Then argue for the other side.', 'Falta un minuto para la clase. Haz una afirmación: ¿quién lo maneja mejor? Luego argumenta el otro lado.'),
}
TUE_REV = {
 'k1': ('Their feet are walking. Their hands are at their sides. That is a safe line! Let’s show walking feet today.', 'Sus pies caminan. Sus manos están a los lados. ¡Esa es una fila segura! Hoy mostremos cómo caminar.'),
 '23': ('They are sitting, looking, and listening. That is respect, and it helps the speaker feel brave. We can listen like that today.', 'Están sentados, mirando y escuchando. Eso es respeto, y ayuda a quien habla a sentirse valiente. Hoy podemos escuchar así.'),
 '45': ('It is 7:15, the start of the day. The clock, the Do Now on the board, and the student walking in are clues. Two students already started on their own. That is a strong first five minutes.', 'Son las 7:15, el comienzo del día. El reloj, el Do Now en el pizarrón y el estudiante que entra son pistas. Dos estudiantes ya empezaron solos. Esos son unos buenos primeros cinco minutos.'),
 '68': ('The student on the right kept the friendship and still made it to class: “Tell me at lunch!” The other side has a point too, because friends matter. The skill is doing both.', 'El estudiante de la derecha cuidó la amistad y aun así llega a clase: “¡Dime en el almuerzo!” El otro lado también tiene razón, porque los amigos importan. La habilidad es hacer las dos cosas.'),
}
TUE_KEY = {
 'k1': ('What are their feet doing?', '“Their feet are ___.”', 'Accept pointing or showing. After the reveal, students show walking feet in place and hands at their sides.'),
 '23': ('What are the listeners doing?', '“They are ___.”', 'Grade 2 points and says; grade 3 writes one sentence. Push for something seen: eyes on the speaker, hands still, sitting.'),
 '45': ('What routine do you see, and what are your two clues?', '“I see ___ because ___ and ___.”', 'Push for two clues: the clock, the board, the student at the door, the students working. Connect to today’s Morning Meeting: the first five minutes.'),
 '68': ('Who is handling it best, and what would the other side say?', '“___ is handling it best because ___. The other side would say ___.”', 'Push for evidence from the picture and a fair counterargument. Keep it on the picture, not on real students.'),
}
TUE_LAB = {'k1': 'Lee, Tee, and classmates walk down the school hallway in a line while their teacher watches.',
           '23': 'A student stands at the front of the room holding up a drawing while classmates sit and listen.',
           '45': 'A classroom at 7:15. The board says Do Now: materials out, read the board, start on your own. Two students are working and a third is walking in with a backpack.',
           '68': 'A school hallway with a sign that says next class in 1:00. Two students stand talking, and one says, Wait, one more thing! A third student walks on, waves, and says, Tell me at lunch!'}

# Wednesday Zoom In
WED_FROM = {'k1': '330 320 230 143', '23': '530 195 160 100', '45': '530 190 320 199', '68': '60 150 180 112'}
WED_DO = {
 'k1': ('Look closely. What do you see? What is the hand doing? Tell a friend.', 'Mira de cerca. ¿Qué ves? ¿Qué hace la mano? Dile a un amigo.'),
 '23': ('Zoom in. What does this note say? What do you think it is for?', 'Mira de cerca. ¿Qué dice esta nota? ¿Para qué crees que es?'),
 '45': ('Zoom in. Use two clues to infer what these notes are for.', 'Mira de cerca. Usa dos pistas para inferir para qué son estas notas.'),
 '68': ('Zoom in. Make a claim about this sign. What can it tell you, and what can it not tell you yet?', 'Mira de cerca. Haz una afirmación sobre este letrero. ¿Qué te dice y qué todavía no te puede decir?'),
}
WED_REV = {
 'k1': ('It is Tee! His hand is on his belly. He is taking a slow belly breath to feel calm. Try one with him.', '¡Es Tee! Tiene la mano en la barriga. Está respirando despacio para sentirse tranquilo. Inténtalo con él.'),
 '23': ('It is a goal! The class is putting up small goals for January, like reading 15 minutes most days. Small goals are goals you can really do.', '¡Es una meta! La clase está poniendo metas pequeñas para enero, como leer 15 minutos casi todos los días. Las metas pequeñas son metas que de verdad puedes cumplir.'),
 '45': ('They are January goals. Each one is specific: what to do and how often. There is a calm tool too, for the hard days.', 'Son metas para enero. Cada una es específica: qué hacer y con qué frecuencia. También hay una herramienta de calma para los días difíciles.'),
 '68': ('The sign says “Back. Ready.” The full picture shows what ready looks like: goals with numbers in them. Words on a door are easy. A plan is what makes them true.', 'El letrero dice “Back. Ready.”: de regreso y listos. La imagen completa muestra cómo se ve estar listo: metas con números. Las palabras en una puerta son fáciles. Un plan las hace realidad.'),
}
WED_KEY = {
 'k1': ('What is the hand doing?', '“The hand is ___.”', 'Accept “on his tummy” or showing it. After the reveal, take one slow belly breath together.'),
 '23': ('What does the note say, and what is it for?', '“The note says ___. I think it is for ___.”', 'Grade 2 reads the note with a partner; grade 3 writes a guess and a clue.'),
 '45': ('Which two clues helped you infer?', '“The clues ___ and ___ tell me ___.”', 'Push for the words “January goal” and the amounts on the notes. Connect to today’s Morning Meeting: a small, specific goal.'),
 '68': ('What did you claim at first, and what changed after the reveal?', '“At first I claimed ___. After the reveal, ___.”', 'Name what a crop leaves out: the plan behind the sign. Connect to today’s Morning Meeting: a SMART goal and a first step.'),
}

# Thursday Would You Rather
THU = {
 'k1': ('Would you rather give a big cheer or a silent cheer? Point to your choice.', '¿Prefieres dar un gran grito de ánimo o un ánimo en silencio? Señala tu opción.'),
 '23': ('Would you rather give a shout-out to a friend or get a shout-out from a friend? Tell why.', '¿Prefieres darle un reconocimiento a un amigo o recibir uno de un amigo? Di por qué.'),
 '45': ('Would you rather celebrate a goal you reached on your own or a goal your whole class reached together? Give a reason and an example.', '¿Prefieres celebrar una meta que lograste tú o una meta que logró toda tu clase? Da una razón y un ejemplo.'),
 '68': ('Would you rather start the year with one big goal or three small daily habits? Defend your choice and the other side.', '¿Prefieres empezar el año con una meta grande o con tres hábitos pequeños diarios? Defiende tu opción y el otro lado.'),
}
THU_REV = {
 'k1': ('Both are great! A big cheer is for Cypher. A silent cheer is for when friends are working. Wiggle your fingers and try a silent cheer now.', '¡Las dos son muy buenas! El gran grito de ánimo es para el Cypher. El ánimo en silencio es para cuando los amigos trabajan. Mueve los dedos e inténtalo ahora.'),
 '23': ('Both feel good! Giving a shout-out makes someone else shine. Getting one shows your hard work was noticed. Tomorrow at Cypher, give one away.', '¡Los dos se sienten bien! Dar un reconocimiento hace brillar a otra persona. Recibir uno muestra que se notó tu esfuerzo. Mañana en el Cypher, regala uno.'),
 '45': ('Both are worth celebrating. Your own goal shows your effort. A class goal shows what a team can do when everyone shows up. Tomorrow at Cypher, we can celebrate both.', 'Las dos valen la pena. Tu propia meta muestra tu esfuerzo. Una meta de la clase muestra lo que puede hacer un equipo cuando todos participan. Mañana en el Cypher podemos celebrar las dos.'),
 '68': ('Both can work. One big goal gives you direction. Small daily habits are how big goals get reached. The strongest plan uses both.', 'Las dos pueden funcionar. Una meta grande te da dirección. Los hábitos pequeños de cada día son la forma en que se logran las metas grandes. El plan más fuerte usa las dos.'),
}
THU_KEY = {
 'k1': ('Which one did you pick? Show me A or B.', '“I pick ___.”', 'Both answers are right. Practice one silent cheer now and save the big cheer for Cypher.'),
 '23': ('Which did you pick, and why?', '“I pick ___ because ___.”', 'Grade 2 points and says; grade 3 writes a reason. A shout-out names what a classmate did.'),
 '45': ('Which did you choose, and what is your example?', '“I would rather ___ because ___.”', 'Accept either side with a reason. Listen for a class goal the room could celebrate at Cypher.'),
 '68': ('Which did you choose, and what is the strongest argument for the other side?', '“I would rather ___ because ___. The other side would say ___.”', 'Push for a counterargument. Connect to Wednesday’s SMART goal: daily habits are what carry it.'),
}
WYR_LAB = {'k1': 'Choice A: a girl gives a big cheer with her arms up. Choice B: a boy gives a silent cheer, wiggling his fingers.',
           '23': 'Choice A: give a shout-out to a friend. Choice B: get a shout-out from a friend.',
           '45': 'Choice A: celebrate my own goal. Choice B: celebrate our class goal together.',
           '68': 'Choice A: one big goal. Choice B: three small daily habits.'}

# Friday Wonder
FRI = {
 'k1': (('I wonder: how do you help a friend feel welcome? Show me!', 'Me pregunto: ¿cómo ayudas a un amigo a sentirse bienvenido? ¡Muéstrame!'),
        ('You can wave, smile, say “Hi!”, or make room. Today at Friday Cypher, make room for a friend.', 'Puedes saludar con la mano, sonreír, decir “¡Hola!” o hacer lugar. Hoy en el Cypher del viernes, hazle lugar a un amigo.')),
 '23': (('Wonder: why is the second try sometimes better than the first?', 'Pregunta: ¿por qué a veces el segundo intento sale mejor que el primero?'),
        ('Your brain learns from the first try. It keeps what worked and fixes what did not. This week we practiced our routines again, and they got better. Today at Friday Cypher, shout out someone who tried again.', 'Tu cerebro aprende del primer intento. Guarda lo que funcionó y arregla lo que no. Esta semana practicamos nuestras rutinas otra vez y mejoraron. Hoy en el Cypher del viernes, reconoce a alguien que lo intentó de nuevo.')),
 '45': (('Wonder: a drumline sounds like one drum. How do so many people learn to move and play together?', 'Pregunta: una línea de tambores suena como un solo tambor. ¿Cómo aprenden tantas personas a moverse y tocar juntas?'),
        ('They practice small parts slowly, listen to each other, and repeat until it feels easy. A class works the same way. This week’s routines were our rehearsal. Today at Friday Cypher, we play together.', 'Practican partes pequeñas despacio, se escuchan y repiten hasta que se siente fácil. Una clase funciona igual. Las rutinas de esta semana fueron nuestro ensayo. Hoy en el Cypher del viernes, tocamos juntos.')),
 '68': (('Wonder: hip-hop producers flip old records into something new. What from last semester would you keep, and what would you flip?', 'Pregunta: el hip-hop convierte discos viejos en algo nuevo. ¿Qué conservarías del semestre pasado y qué cambiarías?'),
        ('A good flip keeps what already works and changes the part that does not. That is a strong plan for a semester too. Today at Friday Cypher, bring something you kept, or something you flipped.', 'Una buena mezcla conserva lo que ya funciona y cambia lo que no. También es un buen plan para un semestre. Hoy en el Cypher del viernes, trae algo que conservaste o algo que cambiaste.')),
}
FRI_KEY = {
 'k1': ('Show me one way to welcome a friend.', '“I can ___.”', 'Accept a wave, a smile, words, or making room. Practice one welcome with a neighbor before Cypher.'),
 '23': ('Why can the second try be better?', '“The second try is better because ___.”', 'Grade 2 says the answer; grade 3 writes it. Shout-outs name what someone did, never what they got wrong.'),
 '45': ('How do so many people learn to play as one?', '“They ___, so ___.”', 'Push for practice, listening, and repeating. Connect each one to a class routine from this week.'),
 '68': ('What would you keep, and what would you flip?', '“I would keep ___ and flip ___ because ___.”', 'Keep it about habits and routines. No one has to share grades or anything private from home.'),
}

BARS = {
 'tue': {'k1': ('Walking feet and hands just so: safe and ready, here we go!', '¡Pies que caminan, manos aquí: seguros y listos, vamos así!'),
         '23': ('Eyes on the speaker, hands are still: we listen with respect, and we always will!', '¡Ojos en quien habla, manos en calma: escuchamos con respeto y con el alma!'),
         '45': ('Bag down, board read, pencil in my hand: first five minutes, just like we planned.', 'Mochila en su lugar, lápiz en la mano: los primeros cinco van como los planeamos.'),
         '68': ('Clock says one minute, so I make my move: catch you at lunch, I’m in my groove.', 'El reloj marca un minuto y yo ya me voy: nos vemos en el almuerzo, a clase voy hoy.')},
 'wed': {'k1': ('Hand on my belly, breathe in slow: calm is a tool, and I let it grow!', '¡Mano en la barriga, respiro sin prisa: la calma me ayuda y me da una sonrisa!'),
         '23': ('One small goal, I say it loud: a little each day, and I’ll be proud!', '¡Una meta pequeña, la digo con ganas: un poquito cada día, todas las semanas!'),
         '45': ('Small and specific, that’s my plan: one step today, because I can.', 'Pequeña y específica, así es mi meta: un paso hoy, y queda completa.'),
         '68': ('Goal with a number, goal with a date: first step today, no need to wait.', 'Meta con número, meta con fecha: el primer paso hoy, y la meta va derecha.')},
 'thu': {'k1': ('Big cheer, small cheer, both are fun: we make room for everyone!', '¡Grito fuerte o en silencio, los dos están bien: hacemos lugar para todos también!'),
         '23': ('Give a shout-out, make them shine: there’s room for your light right next to mine!', '¡Da un reconocimiento, hazlos brillar: junto a mi luz la tuya tiene lugar!'),
         '45': ('Hype lifts up and roasts push out: lift each other, that’s what it’s about.', 'El ánimo levanta, la burla aleja: apoyarnos juntos es lo que nos deja.'),
         '68': ('Win it loud, but keep it clean: say “good game” to the other team.', 'Celebra con fuerza y con palabras sanas: “buen juego” al otro equipo cuando ganas.')},
 'fri': {'k1': ('Wave hello and make some room: Cypher time is coming soon!', '¡Saluda a tu amigo y hazle un lugar: el Cypher del viernes va a empezar!'),
         '23': ('Try it once and try again: practice helps us in the end!', '¡Inténtalo una vez y otra después: con la práctica sale, ya lo ves!'),
         '45': ('Many drums but just one beat: practice made the class complete.', 'Muchos tambores, un solo compás: practicamos juntos y sonamos más.'),
         '68': ('Keep what works and flip the rest: new year, new cut, this one’s our best.', 'Guarda lo que sirve, cambia lo demás: año nuevo, ritmo nuevo, y vamos por más.')},
}

# Ember
EMBER = {
 'k1': {
  'videos': [
   ['_mZbzDOpylA', 'Common and Colbie Caillat Sing “Belly Breathe” with Elmo', 'Sesame Street'],
   ['_BQYzXL2tHE', 'Elmo Feels Proud', 'Sesame Street'],
   ['kGAuaY5Dexs', 'Heart to Heart with Wes and Elijah', 'Sesame Street and Kohl’s'],
   ['cyVzjoj96vs', 'What I Am, with will.i.am', 'Sesame Street'],
  ],
  'prompts': [
   ['Draw one way you were safe today.', 'Dibuja una forma en que te cuidaste hoy.', 'I was safe when I ___.', 'Me cuidé cuando ___.'],
   ['Draw your small goal.', 'Dibuja tu meta pequeña.', 'My goal is to ___.', 'Mi meta es ___.'],
   ['Draw a friend you cheered for.', 'Dibuja a un amigo a quien animaste.', 'I cheered for ___.', 'Animé a ___.'],
   ['Draw the best part of your week at school.', 'Dibuja la mejor parte de tu semana en la escuela.', 'I liked ___.', 'Me gustó ___.'],
  ],
  'bridges': [
   'Hand on your belly. Breathe with Elmo. Then draw.',
   'Watch Elmo feel proud. Think about your goal. Then draw.',
   'Hand on your heart. Slow down with Wes. Then draw.',
   'Listen. Think of something you do well. Then draw.',
  ],
 },
 '23': {
  'videos': [
   ['kGAuaY5Dexs', 'Heart to Heart with Wes and Elijah', 'Sesame Street and Kohl’s'],
   ['ixeuFRqzlNk', 'Swirling', 'GoNoodle'],
   ['_mZbzDOpylA', 'Common and Colbie Caillat Sing “Belly Breathe” with Elmo', 'Sesame Street'],
   ['lXPzyQpTj50', 'Big Feelings: Here for Each Other', 'Sesame Street'],
  ],
  'prompts': [
   ['Which routine did you do well today?', '¿Qué rutina hiciste bien hoy?', 'I did ___ well today.', 'Hoy hice bien ___.'],
   ['What small step did you take toward your goal?', '¿Qué pequeño paso diste hacia tu meta?', 'My small step was ___.', 'Mi pequeño paso fue ___.'],
   ['Who did you lift up today, and how?', '¿A quién animaste hoy y cómo?', 'I lifted up a classmate by ___.', 'Animé a un compañero cuando ___.'],
   ['What got better this week because we practiced?', '¿Qué mejoró esta semana porque practicamos?', '___ got better because we practiced.', '___ mejoró porque practicamos.'],
  ],
  'bridges': [
   'Slow down with Wes and his dad, Elijah. Then write.',
   'Settle your swirling thoughts with Flow. Then write.',
   'Belly breathe with the music. Then write.',
   'Watch friends help with big feelings. Then write.',
  ],
 },
 '45': {
  'videos': [
   ['ritwlNtHNrY', 'Greatness Lies on the Other Side of Sleep, with LeBron James', 'Calm'],
   ['c1Ndym-IsQg', 'Mini Meditation: Let Go of Stress', 'Headspace'],
   ['l-gQLqv9f4o', 'A Pep Talk from Kid President to You', 'SoulPancake'],
   ['Oum3rCh81kI', 'The Calm for Your Storm, with LeBron James', 'Calm'],
  ],
  'prompts': [
   ['Which part of your first five minutes went well today?', '¿Qué parte de tus primeros cinco minutos salió bien hoy?', '___ went well because I ___.', '___ salió bien porque yo ___.'],
   ['What first step did you take toward your January goal?', '¿Qué primer paso diste hacia tu meta de enero?', 'My first step was ___. Next, I will ___.', 'Mi primer paso fue ___. Después voy a ___.'],
   ['What hype line did you use or hear today?', '¿Qué frase de ánimo usaste o escuchaste hoy?', 'The line was “___.” It helped because ___.', 'La frase fue “___.” Ayudó porque ___.'],
   ['What did our class get better at this week?', '¿En qué mejoró nuestra clase esta semana?', 'We got better at ___ because ___.', 'Mejoramos en ___ porque ___.'],
  ],
  'bridges': [
   'Great athletes rest. Watch, take three slow breaths, then write.',
   'Sit tall, look down, and let the day settle. Then write.',
   'Listen for words that lift people up. Then write.',
   'Slow your breathing with LeBron. Then write.',
  ],
 },
 '68': {
  'videos': [
   ['QHkXvPq2pQE', 'Reset: Decompress Your Body and Mind', 'Headspace'],
   ['ritwlNtHNrY', 'Greatness Lies on the Other Side of Sleep, with LeBron James', 'Calm'],
   ['HrZT-KxWc-U', 'Feeling Overwhelmed? Try This Quick Meditation', 'Headspace'],
   ['t20y5mOCabI', 'A Guided Meditation with Naomi Osaka', 'Modern Health'],
  ],
  'prompts': [
   ['Where did you set the tone today, and where could you next time?', '¿Dónde marcaste el ambiente hoy y dónde podrías hacerlo la próxima vez?', 'I set the tone when ___. Next time, I will ___.', 'Marqué el ambiente cuando ___. La próxima vez voy a ___.'],
   ['What first step did you take toward your SMART goal?', '¿Qué primer paso diste hacia tu meta SMART?', 'I ___. The next step is ___.', 'Yo ___. El siguiente paso es ___.'],
   ['How did you show respect to someone outside your circle today?', '¿Cómo mostraste respeto hoy a alguien fuera de tu grupo?', 'I showed respect by ___.', 'Mostré respeto cuando ___.'],
   ['What will you keep from this week, and what will you flip?', '¿Qué vas a conservar de esta semana y qué vas a cambiar?', 'I will keep ___ and flip ___.', 'Voy a conservar ___ y cambiar ___.'],
  ],
  'bridges': [
   'First day back takes energy. Use this reset, then write.',
   'Rest is part of the work. Three slow breaths, then write.',
   'Follow the voice or just breathe slowly. Then write.',
   'Breathe with Naomi Osaka. Let the week settle. Then write.',
  ],
 },
}

FMT = {'mon': ('Check-In', '¿Cómo estás?'), 'tue': ('Picture of the Day', 'Imagen del día'), 'wed': ('Zoom In', 'De cerca'), 'thu': ('Would You Rather?', '¿Qué prefieres?'), 'fri': ('Friday Wonder', 'La pregunta del viernes')}
GUIDE_INTRO = ('Students return on Tuesday, January 5, so January 5 to January 8, 2027 has four school days. Morning Spark and Ember carry the same through-line as Morning Meeting: New Year, Strong Start, which means practice the routines, set one small goal, and celebrate each other. '
               'Spark keeps its fixed format rotation: Tuesday Picture of the Day, Wednesday Zoom In, Thursday Would You Rather, and Friday Wonder, followed by the Time for Friday Cypher slide. The private check-in slips return the following Monday.')
GUIDE_MM = ('Tuesday through Thursday Spark end on a hand-off slide that names that day’s Morning Meeting lesson (Back to the Matchbook Way; Rested and Ready; and Celebrate the Matchbook Way) with a button that opens your band’s Morning Meeting deck. '
            'Grades 2–3 rooms see two buttons: grade 2 uses the K–2 lesson and grade 3 uses the 3–5 lesson.')
GUIDE_IXL = ('Arrival at 7:15. Spark is a 3–5 minute independent task; then K–2 read and grades 3–8 use IXL. In the 2–3 deck, grade 2 reads and grade 3 uses IXL. The day’s IXL codes are on the slide, top right, from IXL Week 19 (January 5 to January 8). '
             'Announcements are around 7:37, followed by a reveal of two minutes or less. Morning Meeting starts at 7:45; on Friday, advance to Time for Friday Cypher and students report to the hallway once the announcement is made.')
GUIDE_KEYS = ('Use the day buttons (Tue to Fri), arrows, and bilingual read aloud, and turn on Repeat aloud for late arrivals. Wednesday’s reveal zooms out before the answer appears; reduced-motion mode reveals immediately. Thursday votes start at zero; explanations matter more than vote totals.')
GUIDE_BARS = ('Every reveal ends with a Chant of the Day (K–3) or Bar of the Day (4–8) on the day’s focus. Read it once, have the class echo it, and post it by the door. On Friday, the four lines become the class’s set for Friday Cypher. '
              'The scenes show routines students know: a walking line, a class listening to a speaker, a 7:15 start, a hallway with one minute left, and a wall of January goals.')
GUIDE_EMBER = ('Ember videos help students settle after the first days back: Sesame Street breathing and feelings clips for K–3, GoNoodle Flow for 2–3, and LeBron James, Naomi Osaka, Kid President, and Headspace for 4–8. '
               'Each day’s reflection returns to the day’s lesson. Preview each clip before 2:05; if YouTube is blocked, the board switches to the breathing guide.')
GUIDE_LIVE = ('Every reveal follows Show, Think (ten silent seconds), Call (one or two equity sticks), Talk (30-second turn and talk if time allows). The daily keys below give the exact cold-call question and stem for each band. '
              'Talk moves: “Say more.” “Who can add on?” “What did your partner say?” Award LiveSchool points during the work period for routines students can see, said out loud: “Responsible: Amara read the board and got started.” '
              '“Respectful: Dante made room for someone at his table.” Never award points for being quiet or finishing first.')
GUIDE_PRIV = ('Break was different for every student. No prompt asks about trips, gifts, or home, and no one has to explain how break went. Goals and reflections stay private unless a student chooses to share. '
              'If a share points to a worry or a safety concern, thank the student, continue, and follow up privately through the school’s support steps.')
HEADER_SUB = 'Four school days. Practice the routines, choose one small goal, celebrate each other, and start the year strong.'
MEDIA_NOTE = 'Seven Ember clips are new this week. Others return from earlier weeks. Three clips play in two bands on different days. School days are Tuesday to Friday.'

SCENE_LAB = {b: 'A classroom door sign reads Room 63, Back, Ready. Two students stand by a January goal board with notes: read 15 minutes most days, 6s facts 5 minutes a day, on time every day, and calm tool, belly breath.' for b in SBANDS}
SCENE_LAB['k1'] = 'Tee sits at his desk with his eyes closed and a hand on his belly, taking a slow breath while classmates work.'
HUDDLE_LAB = 'Students gather under a Strong Start banner, saying Welcome back and Bienvenidos.'
HUB_SPARK_P = 'Students return Tuesday, January 5. Tuesday through Thursday use the usual formats on New Year, Strong Start: practicing routines, one small goal, and celebrating each other, and hand off to that day’s Morning Meeting lesson. Friday Wonder carries the same theme, then Friday Cypher.'
