#!/usr/bin/env python3
# Week 19 Morning Meeting content: New Year, Strong Start (back to the Matchbook way, rested and ready, celebrate the Matchbook way)
# Short week: students return Tuesday January 5, 2027. Tuesday to Thursday lessons; Friday Cypher is Friday January 8.
# Lessons 2 and 3 are the lessons held from Week 18 (held_for_january_w18.py), rewritten for students who are back from break.
from held_for_january_w18 import L_HELD as H
WEEK = 19
SLUG = 'week-19-new-year-strong-start'
THEME = ('New Year, Strong Start', 'Año nuevo, comienzo fuerte')
DATES = 'January 5–7, 2027'
DAYS = [
    (1, 'Tuesday January 5', 'tue'),
    (2, 'Wednesday January 6', 'wed'),
    (3, 'Thursday January 7', 'thu'),
]
BANDS = ['k2', '35', '68']
BANDLABEL = {'k2': 'K–2', '35': '3–5', '68': '6–8'}
BANDGRADES = {'k2': 'Grades K–2', '35': 'Grades 3–5', '68': 'Grades 6–8'}

SUBTITLE = 'Practice the routines that make our rooms work, set one small goal for January, and celebrate each other the Matchbook way.'
INTRO_H = 'New Year, Strong Start: Practice, Plan, Celebrate'
INTRO_P = ('The first week back is for practice. On Tuesday, students walk through what Safe, Respectful, and Responsible look like in the room, starting with the first five minutes. '
           'On Wednesday, they choose one calm tool and one small goal for January. On Thursday, they practice celebrating each other with clean words, room for everyone, and safe hands, so Friday Cypher starts the new year right.')
SCHEDULE_PS = ['<b>Students return Tuesday, January 5.</b> Morning Meeting runs Tuesday, Wednesday, and Thursday.',
               '<b>Friday, January 8:</b> Friday Wonder runs as Friday’s Morning Spark, followed by Friday Cypher.']
CARDS_H = 'Tuesday through Thursday lessons'
GUIDE_H = 'Teach New Year, Strong Start'
GUIDE_P = ('Three lessons, one idea each. Tuesday: practice the Matchbook way, starting with the first five minutes. Wednesday: keep one calm tool ready and set one small goal for January. Thursday: celebrate in a way that works for everyone. '
           'Every band hears the same three words all week: practice, plan, celebrate. Friday’s Morning Spark (Friday Wonder) carries the same theme, followed by Friday Cypher.')
PRIVACY_P = ('<b>Respect and privacy, every day:</b> break was different for every student. No one is asked to share trips, gifts, or what happened at home. Students talk about routines, tools, and goals. '
             'Some students are glad to be back, some are tired, and some had a hard break. All of that is okay. Goals stay private unless a student chooses to share. '
             'If a share points to a worry or a safety concern, say: “Thank you for telling me. Let’s talk after,” and follow the school’s support and reporting steps privately. '
             'Welcome responses by writing, drawing, speaking, pointing, signing, or a student’s usual communication tool, and in any language.')
LIVESCHOOL_P = ('<b>LiveSchool points:</b> award during the work, name the Safe, Respectful, or Responsible behavior out loud, then tap. Each lesson script includes the exact words. '
                'This week, connect points to routines students can see: starting the Do Now on their own, making room for someone, using a calm tool, and lifting up a classmate. '
                'About four positives for every correction. Never award points for being quiet or for finishing first.')
BEHAVIOR_P = ('<b>Behavior supports:</b> routines get rusty over a break, so teach before you correct. When a routine slips, stop, model it once, and have the class try it again. '
              'Give one short reminder that names the expectation, then keep teaching. Each day’s Transition note has the exact words for the most likely disruption. Safety comes first: any unsafe behavior gets immediate adult support through the school’s usual steps.')
JUMP_EXTRA = ['Friday January 8: Friday Wonder runs in <b>Morning Spark</b> (Spark and Ember Week 11), then Friday Cypher.']
GUIDE_SUB = 'New Year, Strong Start · differentiated K–8 Morning Meeting'
TOOLKIT = 'New Year, Strong Start Toolkit'
SHOWME = {
 'k2': [('A', 'thumb', 'Choice A', 'Opción A'), ('B', 'stop', 'Choice B', 'Opción B'), ('', 'pictures', 'I can point', 'Puedo señalar'), ('', 'clock', 'I need more time', 'Necesito más tiempo')],
 '35': [('A', 'thumb', 'Choice A', 'Opción A'), ('B', 'stop', 'Choice B', 'Opción B'), ('', 'heart', 'I agree', 'Estoy de acuerdo'), ('', 'chat2', 'I want to add on', 'Quiero agregar')],
 '68': [('', 'heart', 'I agree', 'Estoy de acuerdo'), ('', 'chat2', 'I want to add on', 'Quiero agregar'), ('', 'scale', 'I see it differently', 'Lo veo diferente'), ('', 'clock', 'I need more time', 'Necesito más tiempo')],
}

DAYINFO = {
 1: dict(title=('Back to the Matchbook Way', 'De vuelta al estilo Matchbook'),
         summary='Routines get rusty over a break. We practice what Safe, Respectful, and Responsible look like, starting with the first five minutes.',
         welcome=('Welcome back! Today we practice the routines that make our room work: safe, respectful, and responsible.', '¡Bienvenidos de nuevo! Hoy practicamos las rutinas que hacen que nuestro salón funcione: seguros, respetuosos y responsables.'),
         hero='door', reg3=('Back and ready', 'De regreso y listo'),
         tag='Indiana SEL 2A Self-Management · 4A Relationship Skills',
         ground='Ground rule for the week: we practice, we do not call people out. If a routine is rusty, we try it again together.'),
 2: dict(title=('Rested and Ready', 'Descansados y listos'),
         summary='We keep one calm tool ready and set one small goal for January.',
         welcome=('Yesterday we practiced our routines. Today we choose one calm tool to keep ready and one small goal for January.', 'Ayer practicamos nuestras rutinas. Hoy elegimos una herramienta de calma para tener lista y una meta pequeña para enero.'),
         hero='target', reg3=('Calm and ready', 'Tranquilo y listo'),
         tag='Indiana SEL 1B Self-Awareness · 6B Critical Thinking',
         ground='Ground rule for today: we talk about tools and goals. What we did over break stays private.'),
 3: dict(title=('Celebrate the Matchbook Way', 'Celebramos al estilo Matchbook'),
         summary='Celebrations are for everyone. We hype with clean words, invite people in, and keep bodies safe even when we are excited.',
         welcome=('Friday Cypher is tomorrow. Today we practice how to celebrate so it is fun, safe, and respectful for everyone.', 'Mañana es el Cypher del viernes. Hoy practicamos cómo celebrar para que sea divertido, seguro y respetuoso para todos.'),
         hero='star', reg3=('Excited and in control', 'Emocionado y en control'),
         tag='Indiana SEL 4A Relationship Skills · 2A Self-Management',
         ground='Ground rule for today: we practice hype lines at a normal volume, and we name a put-down without saying it.'),
}

L = {}
T_L = ('Practice it. Plan it. Celebrate it.', 'Practícalo. Planéalo. Celébralo.')

# ---------------- DAY 1 · Back to the Matchbook Way ----------------
L[(1, 'k2')] = dict(
  target=('I can be safe, respectful, and responsible in our room.', 'Puedo ser seguro, respetuoso y responsable en nuestro salón.'),
  oitems=[('walk', 'Safe: walking feet', 'Seguro: camino'), ('ear', 'Respectful: I listen', 'Respetuoso: escucho'), ('pencil', 'Responsible: I start my work', 'Responsable: empiezo mi trabajo')],
  look=('We are back at school! Our bodies remember some of our routines, and some need practice. Walking feet keep us safe. Listening ears show respect. Starting our work is being responsible. If we forget, we just try it again.', '¡Ya regresamos a la escuela! Nuestro cuerpo recuerda algunas rutinas y otras necesitan práctica. Caminar nos mantiene seguros. Escuchar muestra respeto. Empezar nuestro trabajo es ser responsable. Si se nos olvida, lo intentamos otra vez.'),
  lookicons=[('walk', 'Walk', 'Camina'), ('ear', 'Listen', 'Escucha'), ('pencil', 'Start', 'Empieza'), ('loop', 'Try again', 'Otra vez')],
  video=('JOdfvs1Wqkc', 'Stop, Think and Choose!', 'Daniel Tiger’s Neighborhood'),
  watch=('What does Daniel do before he chooses?', '¿Qué hace Daniel antes de elegir?'),
  share=('You walk into our room. Your morning work is on the table. A friend wants to play.', 'Entras a nuestro salón. Tu trabajo de la mañana está en la mesa. Un amigo quiere jugar.'),
  A=('pencil', 'Say hi, sit down, and start my work.', 'Saludo, me siento y empiezo mi trabajo.'), B=('stop', 'Run and play.', 'Corro a jugar.'),
  sframe=('Point to the choice that is the Matchbook way.', 'Señala la opción que es al estilo Matchbook.'),
  answer_share='choice A, “Say hi, sit down, and start my work.”', name_it='We can say hi to a friend and still start our work.',
  ws='I Know the Way',
  steps=[('pencil', 'Color the pictures that show the Matchbook way.', 'Colorea los dibujos que muestran el estilo Matchbook.'), ('star', 'Circle the one you will practice today.', 'Encierra la que vas a practicar hoy.')],
  picons=[('walk', 'Walking feet', 'Camino'), ('ear', 'Listening ears', 'Escucho'), ('pencil', 'Start my work', 'Empiezo mi trabajo')],
  commit=('Today I will practice…', 'Hoy voy a practicar…'),
  home=('I Know the Way', 'What helps our mornings go well?', '¿Qué ayuda a que nuestras mañanas vayan bien?'),
  model='Today I will practice walking feet.',
  trans_h=('Try It Now', 'Inténtalo ahora'),
  trans=('Let’s practice right now. Walking feet to your seat, then start your work.', 'Vamos a practicar ahora. Camina a tu lugar y empieza tu trabajo.'),
  trans_l=T_L, trans_icon='walk',
  behavior='If students run or call out, stop and make it a second try, not a consequence: “That one is rusty. Watch me. Now you try.” Praise the second try out loud.',
  live='Responsible: “Marisol, you sat down and started all by yourself. That’s the Matchbook way.”',
  names=('Keyla', 'Josiah', 'Marisol', 'Darius'),
  evidence='The child colors the pictures and shows the chosen routine when the class practices it.',
  diff='Kindergarten: act out each picture with an adult, then point to one. Grade 1: say “I will practice ___.” Grade 2: write the routine and why it helps.',
  answer='All three pictures show the Matchbook way: walking feet, listening ears, and starting work. Any one a child circles is correct.',
  pfields=['Color the Matchbook way: walking feet · listening ears · start my work', 'Circle the one you will practice today.'],
)
L[(1, '35')] = dict(
  target=('I can show the Matchbook way in the first five minutes, even after a break.', 'Puedo mostrar el estilo Matchbook en los primeros cinco minutos, incluso después de un descanso.'),
  oitems=[('door', 'Enter ready', 'Entra listo'), ('pencil', 'Start the Do Now', 'Empieza el Do Now'), ('friends', 'Help without taking over', 'Ayuda sin hacerlo por otros')],
  look=('Routines get rusty after a break. That is normal: athletes feel it too. The fix is practice. The first five minutes set up everything after: walk in calmly, get your materials, start the Do Now, and let others start too.', 'Las rutinas se oxidan después de un descanso. Es normal: a los atletas también les pasa. La solución es practicar. Los primeros cinco minutos preparan todo lo demás: entra con calma, saca tus materiales, empieza el Do Now y deja que otros empiecen.'),
  video=('RCg-zCbzJbY', 'PBIS Hallway Expectations', 'Sunrise Mountain Elementary'),
  watch=('What do the students do right that the teachers get wrong?', '¿Qué hacen bien los estudiantes que los maestros hacen mal?'),
  share=('It is the first morning back. Sofia walks in talking to three people, drops her bag in the walkway, and says, “Wait, what are we supposed to do?” Malik has already started his Do Now.', 'Es la primera mañana de regreso. Sofia entra hablando con tres personas, deja su mochila en el pasillo y dice: “Esperen, ¿qué tenemos que hacer?” Malik ya empezó su Do Now.'),
  qs=[('What could Sofia do in her first two minutes?', '¿Qué podría hacer Sofia en sus primeros dos minutos?'), ('How could Malik help without doing it for her?', '¿Cómo podría ayudar Malik sin hacerlo por ella?')],
  callout=('Rusty is normal. Practice fixes it.', 'Oxidarse es normal. La práctica lo arregla.'),
  strong='A strong answer has Sofia move her bag, sit down, and read the board, and has Malik point to the board or whisper, “It’s up there,” then get back to work. No one laughs at a rusty routine.',
  ws='My First Five',
  steps=[('clock', 'Number the steps of a strong first five minutes.', 'Numera los pasos de unos buenos primeros cinco minutos.'), ('target', 'Star the step that is rusty for you.', 'Pon una estrella en el paso que te falta practicar.')],
  chips=[('Walk in calmly', 'Entrar con calma'), ('Put my bag away', 'Guardar mi mochila'), ('Get my materials', 'Sacar mis materiales'), ('Read the board', 'Leer el pizarrón'), ('Start on my own', 'Empezar solo')],
  commit=('The step I will practice this week is…', 'El paso que practicaré esta semana es…'),
  home=('My First Five', 'What is one routine that helps your day start well?', '¿Qué rutina te ayuda a empezar bien el día?'),
  model='The step I will practice this week is reading the board before I ask what to do.',
  trans_h=('Run It Once', 'Practícalo una vez'),
  trans=('Let’s run it now. Walk to your seat, get your materials, and start.', 'Vamos a practicarlo ahora. Camina a tu lugar, saca tus materiales y empieza.'),
  trans_l=T_L, trans_icon='door',
  behavior='If the practice run gets silly, stop it early and calmly: “Pause. Back to the start. We’ll run it once more.” Name two students who did a step well before the second run.',
  live='Responsible: “Andre, you read the board and started without being asked. That’s a strong first five.”',
  names=('Lucia', 'Andre', 'Sofia', 'Malik'),
  evidence='The student puts the steps in a workable order, stars one to practice, and shows it in the practice run.',
  diff='Grade 3: number the chips. Grades 4–5: explain which step saves the most learning time and why. Students may draw and dictate.',
  answer='A workable order: walk in calmly, put my bag away, get my materials, read the board, start on my own. Small changes in order are fine if the student can start without help. Any starred step is correct.',
  pfields=['Number the steps 1 to 5: get my materials · walk in calmly · start on my own · put my bag away · read the board', 'Star the step that is rusty for you.', 'Why that step helps the class:'],
)
L[(1, '68')] = dict(
  target=('I can reset my routines fast and explain how the first five minutes affect everyone’s learning.', 'Puedo retomar mis rutinas rápido y explicar cómo los primeros cinco minutos afectan el aprendizaje de todos.'),
  oitems=[('clock', 'Win the first five', 'Gana los primeros cinco'), ('loop', 'Practice on purpose', 'Practica con intención'), ('friends', 'Set the tone', 'Marca el ambiente')],
  look=('Nobody comes back from time off at full speed. Skills fade without repetition, and routines are skills. The fix is not a speech. It is a few good repetitions in a row. In class, that means the first five minutes: seated, materials out, Do Now started, phone away. When five people start, the room starts.', 'Nadie regresa de un descanso a toda velocidad. Las habilidades se pierden sin repetición, y las rutinas son habilidades. La solución no es un discurso. Son unas cuantas buenas repeticiones seguidas. En clase, eso significa los primeros cinco minutos: sentado, materiales afuera, Do Now empezado, teléfono guardado. Cuando cinco personas empiezan, el salón empieza.'),
  video=('f2O6mQkFiiw', 'How to Practice Effectively, for Just About Anything', 'TED-Ed'),
  watch=('What does practice do for a skill?', '¿Qué hace la práctica por una habilidad?'),
  share=('It is the first morning back. The Do Now is on the board. Half the class is still standing and talking. Jordan says, “Relax, the first day back doesn’t count.” Brianna wants to start but does not want to be the only one.', 'Es la primera mañana de regreso. El Do Now está en el pizarrón. La mitad de la clase sigue de pie y hablando. Jordan dice: “Tranquilos, el primer día no cuenta.” Brianna quiere empezar, pero no quiere ser la única.'),
  qs=[('What does Jordan’s line cost the room?', '¿Qué le cuesta al salón la frase de Jordan?'), ('What could Brianna do that makes it easier for others to start?', '¿Qué podría hacer Brianna para que a otros les sea más fácil empezar?')],
  callout=('Somebody sets the tone. It can be you.', 'Alguien marca el ambiente. Puedes ser tú.'),
  strong='A strong answer says Jordan’s line costs learning time and gives everyone permission to wait. Brianna can sit, start, and quietly invite one person: “Come on, let’s knock this out.” One person starting makes it normal for the next.',
  ws='Win the First Five',
  steps=[('scale', 'Rate your first five minutes today, 1 to 5.', 'Califica tus primeros cinco minutos de hoy, del 1 al 5.'), ('target', 'Write one move that would raise your score by one.', 'Escribe una acción que subiría tu calificación un punto.')],
  chips=[('Seated at the bell', 'Sentado al sonar el timbre'), ('Materials out', 'Materiales afuera'), ('Phone away', 'Teléfono guardado'), ('Start without a reminder', 'Empezar sin recordatorio'), ('Invite one person', 'Invitar a una persona')],
  commit=('To raise my first five by one, I will…', 'Para subir un punto mis primeros cinco minutos, voy a…'),
  home=('Win the First Five', 'What routine gets you back on track after time off?', '¿Qué rutina te ayuda a retomar el ritmo después de un descanso?'),
  model='To raise my first five by one, I will have my materials out before the bell and start without a reminder.',
  trans_h=('Set the Tone', 'Marca el ambiente'),
  trans=('Next class is your next rep. Be the first one to start.', 'La próxima clase es tu próxima repetición. Sé el primero en empezar.'),
  trans_l=T_L, trans_icon='loop',
  behavior='If students push back with “it’s the first day,” agree with the feeling and hold the line: “It is hard to come back. We still start.” Do not debate it. Cold call the next stick for one move.',
  live='Responsible: “Camila, you started and then invited someone in. That’s setting the tone.”',
  names=('Camila', 'Jordan', 'Brianna', 'Isaiah'),
  evidence='The student gives an honest rating and names one specific move that would raise it by one.',
  diff='Grade 6: choose the move from the chips. Grades 7–8: explain why one person starting changes what others do. Accept oral responses.',
  answer='Any honest rating is correct. A strong move is specific and in the student’s control, such as materials out before the bell, phone away at the door, or starting without a reminder. “Try harder” is not specific yet.',
  pfields=['My first five today: 1 (slow start) 2 3 4 5 (started strong)', 'What helped or got in the way:', 'One move that raises my score by one:'],
)

# ---------------- DAY 2 · Rested and Ready ----------------
L[(2, 'k2')] = dict(H[(3, 'k2')],
  target=('I can use a calm tool and set one small goal.', 'Puedo usar una herramienta de calma y poner una meta pequeña.'),
  oitems=[('lungs', 'Calm tools', 'Herramientas de calma'), ('heart', 'Kind words', 'Palabras amables'), ('target', 'One small goal', 'Una meta pequeña')],
  look=('Coming back to school can feel happy, sleepy, or a little wiggly. All of those feelings are okay. Our calm tools are still here to help: belly breaths, counting to four, and kind words. Today we also pick one small goal, like reading one book or sharing one kind word each day.', 'Regresar a la escuela se puede sentir alegre, con sueño o con muchas ganas de moverse. Todos esos sentimientos están bien. Nuestras herramientas de calma siguen aquí para ayudar: respirar con la barriga, contar hasta cuatro y las palabras amables. Hoy también elegimos una meta pequeña, como leer un libro o decir una palabra amable cada día.'),
  lookicons=[('lungs', 'Belly breath', 'Respirar con la barriga'), ('clock', 'Count to 4', 'Cuenta hasta 4'), ('heart', 'Kind words', 'Palabras amables'), ('target', 'My goal', 'Mi meta')],
  share=('On the playground, a friend takes the swing you were waiting for. You feel mad.', 'En el patio, un amigo toma el columpio que estabas esperando. Te enojas.'),
  sframe=('Point to the choice that uses a calm tool.', 'Señala la opción que usa una herramienta de calma.'),
  name_it='Our calm tools work everywhere: in class, at lunch, and on the playground.',
  steps=[('pencil', 'Color the tools in your calm backpack.', 'Colorea las herramientas de tu mochila de calma.'), ('target', 'Draw your one small goal.', 'Dibuja tu meta pequeña.')],
  commit=('My calm tool is…', 'Mi herramienta de calma es…'),
  home=('My Calm Backpack', 'What is one small goal we can help each other with?', '¿Con qué meta pequeña nos podemos ayudar?'),
  model='My calm tool is a belly breath. It helps me when I feel wiggly.',
  trans_h=('Use Your Calm Tool', 'Usa tu herramienta de calma'),
  trans=('Today, if you feel wiggly, take one belly breath and count to four.', 'Hoy, si te sientes inquieto, respira con la barriga y cuenta hasta cuatro.'),
  behavior='If students start calling out gifts or trips, redirect kindly: “Today we talk about calm tools and goals. Show me your belly breath.” Keep every share about tools and goals.',
  live='Safe: “Keyla, you showed a slow belly breath. That’s using your calm tool.”',
  evidence='The child colors at least two calm tools, draws one small goal, and shows or names one tool.',
  diff='Kindergarten: point to each tool while an adult models it, then draw a goal. Grade 1: say “My goal is to ___.” Grade 2: write the goal and when you will do it.',
  answer='All three tools are correct: belly breath, counting to four, kind words. Any small, doable goal a child draws is correct: reading a book, sharing, using kind words, putting toys away.',
  pfields=['Color the tools: belly breath · count to 4 · kind words', 'Draw your one small goal.'],
  trans_l=T_L,
)
L[(2, '35')] = dict(H[(3, '35')],
  target=('I can keep one calm tool ready and set one small, specific goal for January.', 'Puedo tener lista una herramienta de calma y fijar una meta pequeña y específica para enero.'),
  oitems=[('lungs', 'Keep a calm tool', 'Ten una herramienta de calma'), ('target', 'Set a January goal', 'Fija una meta para enero'), ('walk', 'Take the first step', 'Da el primer paso')],
  look=('A new year is a good time to work on one thing. Keep one calm tool ready for hard moments. Then set one small goal that is specific and doable, like “read 15 minutes most days,” not “be better.” Pick a first step for today.', 'Un año nuevo es un buen momento para trabajar en una cosa. Ten lista una herramienta de calma para los momentos difíciles. Luego fija una meta pequeña, específica y posible, como “leer 15 minutos casi todos los días,” no “ser mejor.” Elige un primer paso para hoy.'),
  ws='My January Goal',
  steps=[('lungs', 'Choose one calm tool to keep ready.', 'Elige una herramienta de calma para tener lista.'), ('target', 'Write one small, specific goal and your first step.', 'Escribe una meta pequeña y específica y tu primer paso.')],
  commit=('My January goal is to…', 'Mi meta de enero es…'),
  chips=[('Read 15 minutes', 'Leer 15 minutos'), ('Practice math facts', 'Practicar las tablas'), ('Be on time', 'Llegar a tiempo'), ('Do one kind act', 'Hacer un acto amable'), ('Use my calm tool', 'Usar mi herramienta de calma')],
  home=('My January Goal', 'What is one small goal you want to work on this month?', '¿Qué meta pequeña quieres trabajar este mes?'),
  model='My January goal is to practice my 6s facts for five minutes a day.',
  trans_h=('Take the First Step', 'Da el primer paso'),
  trans=('Today, take the first step. Small and specific gets done.', 'Hoy, da el primer paso. Lo pequeño y específico sí se logra.'),
  behavior='If students start comparing breaks or gifts, redirect: “Break stays private. Today we only write tools and goals.” If a student seems worried or upset about being back, check in privately after the lesson and follow the school’s usual support steps.',
  evidence='The student names a calm tool and writes a January goal that says what, how long, and how often, plus a first step for today.',
  pfields=['My calm tool:', 'My January goal (what, how long, how often):', 'My first step today:'],
  trans_l=T_L,
)
L[(2, '68')] = dict(H[(3, '68')],
  target=('I can set a SMART goal for January and name the first step I will take today.', 'Puedo fijar una meta SMART para enero y nombrar el primer paso que daré hoy.'),
  oitems=[('target', 'Set a SMART goal', 'Fija una meta SMART'), ('walk', 'Name the first step', 'Nombra el primer paso'), ('lungs', 'Plan for the hard day', 'Planea para el día difícil')],
  look=('A new semester is a clean start, but only if there is a plan. A SMART goal is Specific, Measurable, Achievable, Relevant, and Time-bound. It turns “do better this semester” into something you can track. Pair it with a first step you can take today and one tool for the day it gets hard.', 'Un semestre nuevo es un comienzo limpio, pero solo si hay un plan. Una meta SMART es específica, medible, alcanzable, relevante y con fecha límite. Convierte “hacerlo mejor este semestre” en algo que puedes seguir. Combínala con un primer paso que puedas dar hoy y una herramienta para el día en que se ponga difícil.'),
  share=('Brianna writes, “This semester I’ll get better grades.” Isaiah writes, “By January 29, I will turn in every math assignment on time, and I will check my grades every Friday.”', 'Brianna escribe: “Este semestre sacaré mejores calificaciones.” Isaiah escribe: “Para el 29 de enero, entregaré a tiempo todas las tareas de matemáticas y revisaré mis calificaciones cada viernes.”'),
  ws='My SMART Start',
  steps=[('target', 'Write a SMART goal for January.', 'Escribe una meta SMART para enero.'), ('walk', 'Write your first step today and your plan for a hard day.', 'Escribe tu primer paso de hoy y tu plan para un día difícil.')],
  home=('My SMART Start', 'What is one goal you want to reach by the end of January?', '¿Qué meta quieres alcanzar para fines de enero?'),
  trans_h=('Start Today', 'Empieza hoy'),
  trans=('Take the first step before the day ends. A goal with no first step is a wish.', 'Da el primer paso antes de que termine el día. Una meta sin primer paso es un deseo.'),
  trans_icon='walk',
  evidence='The student writes a goal with a specific target, a way to measure it, and a date, plus a first step for today and a plan for a hard day.',
  diff='Grade 6: use the chips to check each letter. Grades 7–8: name the obstacle most likely to stop you and the exact move you will make. Accept oral responses.',
  answer='Isaiah’s goal is SMART; Brianna’s is not (no target, no measure, no date). Any goal with a clear target, a measure, and a date is correct, including non-academic goals. A strong first step can happen today, such as writing the due dates in a planner.',
  pfields=['S · What exactly:', 'M · How I will measure it:', 'T · By when:', 'My first step today, and my plan for a hard day:'],
  trans_l=T_L,
)

# ---------------- DAY 3 · Celebrate the Matchbook Way ----------------
L[(3, 'k2')] = dict(H[(2, 'k2')],
  look=('Tomorrow is Friday Cypher! When we feel excited, our bodies want to run, jump, and shout. We can still celebrate safely: cheer for friends, use kind words, and keep our hands and feet safe.', '¡Mañana es el Cypher del viernes! Cuando estamos emocionados, nuestro cuerpo quiere correr, saltar y gritar. Igual podemos celebrar con seguridad: animar a los amigos, usar palabras amables y cuidar las manos y los pies.'),
  share=('At Friday Cypher, music is playing. You feel so excited you want to run around.', 'En el Cypher del viernes hay música. Estás tan emocionado que quieres correr por todas partes.'),
  ws='Cheer Safe',
  commit=('At Cypher, I can celebrate by…', 'En el Cypher, puedo celebrar con…'),
  home=('Cheer Safe', 'How can we celebrate safely together?', '¿Cómo podemos celebrar juntos de forma segura?'),
  model='At Cypher, I can celebrate by dancing in my space and cheering for my friends.',
  trans_l=T_L,
)
L[(3, '35')] = dict(H[(2, '35')],
  look=('Tomorrow is Friday Cypher, our first of the new year. Excitement is great, but a celebration only works when it works for everyone. That means cheering without put-downs, inviting people in, following the adults’ signals even when you are hyped, and keeping hands and bodies safe.', 'Mañana es el Cypher del viernes, el primero del año nuevo. La emoción es buena, pero una celebración solo funciona cuando funciona para todos. Eso significa animar sin insultos, invitar a otros, seguir las señales de los adultos aunque estés muy emocionado y mantener las manos y el cuerpo seguros.'),
  share=('At a class celebration, a group starts a dance circle. Lucia wants to join, but someone says, “Nah, you can’t dance.” Some kids laugh. The music gets louder, and kids start pushing to get in.', 'En una celebración de la clase, un grupo empieza un círculo de baile. Lucia quiere entrar, pero alguien dice: “No, tú no sabes bailar.” Algunos se ríen. La música sube y empiezan a empujarse para entrar.'),
  steps=[('pencil', 'Sort each move: celebrates everyone or ruins it.', 'Clasifica cada acción: celebra a todos o lo arruina.'), ('star', 'Write a hype line you can use at Friday Cypher.', 'Escribe una frase de ánimo que puedas usar en el Cypher del viernes.')],
  commit=('At Friday Cypher, I will…', 'En el Cypher del viernes, yo…'),
  model='At Friday Cypher, I will invite someone in and say, “Let’s go, you’ve got this!”',
  trans_l=T_L,
)
L[(3, '68')] = dict(H[(2, '68')], trans_l=T_L)

LEETEE = {1: ('00-our-morning-meeting', 'Our Morning Meeting'), 2: ('02-calm-corner', 'Calm Corner'), 3: ('11-right-size-voice', 'Right-Size Voice')}
HUB_MM_P = 'Three 15-minute lessons with the established six phases for the first week back: practice the Matchbook way starting with the first five minutes, choose one calm tool and one small goal for January, and celebrate each other with clean words and safe hands. Friday, January 8: Friday Wonder runs as Morning Spark, followed by Friday Cypher.'
HUB_INTRO = 'Students return Tuesday. Lessons on practicing the Matchbook way, setting one small January goal, and celebrating so it works for everyone. Friday Wonder runs in Morning Spark before Friday Cypher.'
