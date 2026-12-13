#!/usr/bin/env python3
# Week 18 Morning Meeting content: Finish Strong, Shine Bright (look how far we have come, celebrate the Matchbook way, ready to rest and ready to return)
# Short week: Monday to Wednesday lessons; Thursday December 17 is the last school day (Spark, then Friday Cypher moves to Thursday); no school for students Friday December 18.
WEEK = 18
WINTER = True
SLUG = 'week-18-finish-strong-shine-bright'
THEME = ('Finish Strong, Shine Bright', 'Terminamos fuertes, brillamos')
DATES = 'December 14–16, 2026'
DAYS = [
    (1, 'Monday December 14', 'mon'),
    (2, 'Tuesday December 15', 'tue'),
    (3, 'Wednesday December 16', 'wed'),
]
BANDS = ['k2', '35', '68']
BANDLABEL = {'k2': 'K–2', '35': '3–5', '68': '6–8'}
BANDGRADES = {'k2': 'Grades K–2', '35': 'Grades 3–5', '68': 'Grades 6–8'}

SUBTITLE = 'Look back at how far we have come, celebrate the Matchbook way, and get ready to rest and return strong.'
INTRO_H = 'Finish Strong, Shine Bright: Growth, Celebration, and a Strong Return'
INTRO_P = ('The last week before winter break is full of celebrations and big energy. This short week helps students see their own growth since August, '
           'celebrate in ways that are safe, respectful, and include everyone, and leave for break with a calm tool and one small goal to come back to. '
           'Every student compares to their own starting line, not to a classmate, and every student has something to celebrate.')
SCHEDULE_PS = ['<b>Short week:</b> Morning Meeting runs Monday through Wednesday, December 14 to December 16.',
               '<b>Thursday, December 17:</b> the last school day before break. Morning Spark runs (Would You Rather), then Friday Cypher moves to Thursday at the usual Morning Meeting time.',
               '<b>Friday, December 18:</b> no school for students.']
CARDS_H = 'Monday through Wednesday lessons'
GUIDE_H = 'Teach Finish Strong, Shine Bright'
GUIDE_P = ('Monday through Wednesday, each grade band practices one part of finishing the semester well: look how far we have come (growth measured from your own starting line), '
           'celebrate the Matchbook way (hype that lifts people up, clean words, safe hands, everyone included), and ready to rest, ready to return (a calm tool for break and one small, specific goal for January). '
           'The same three words run all week in every band: look back, celebrate, get ready. Thursday’s Morning Spark carries the same theme, followed by Friday Cypher on Thursday.')
PRIVACY_P = ('<b>Respect and privacy, every day:</b> growth is measured against each student’s own starting line, never against a classmate, and scorecards and goals stay private unless a student chooses to share. '
             'Winter break looks different for every family. Students do not share travel, gifts, or home plans; the lessons stay on calm tools, kind acts, and goals. Some students feel excited about break and some feel worried or will miss school, and both are okay. '
             'If a share points to a worry about break or a safety concern, say: “Thank you for telling me. Let’s talk after,” and follow the school’s support and reporting steps privately. '
             'Welcome responses by writing, drawing, speaking, pointing, signing, or a student’s usual communication tool, and in any language.')
LIVESCHOOL_P = ('<b>LiveSchool points:</b> award during the work, name the Safe, Respectful, or Responsible behavior out loud, then tap. Each lesson script includes the exact words. '
                'This week, connect points to growth and celebration students can see: naming the effort behind their own growth, a hype line that lifts someone up, inviting a classmate in, a calm body during an exciting moment, and a goal with a clear first step. '
                'About four positives for every correction. Never award points for being quiet or for finishing first.')
BEHAVIOR_P = ('<b>Behavior supports:</b> the last week before break brings big energy. Keep the lesson moving: give one short reminder that names the expectation, then tally it and keep teaching. Each day’s Transition note has the exact words for the most likely disruption. '
              'Practice hype lines at a normal volume; model it once, then call on a student who is using it. Keep celebration role-plays seated. Safety comes first: any unsafe behavior gets immediate adult support through the school’s usual steps.')
JUMP_EXTRA = ['Thursday December 17: Morning Spark (Would You Rather) runs in <b>Morning Spark</b> (Spark and Ember Week 10), then Friday Cypher moves to Thursday.',
              'Friday December 18: no school for students.']
GUIDE_SUB = 'Finish Strong, Shine Bright · differentiated K–8 Morning Meeting'
TOOLKIT = 'Finish Strong, Shine Bright Toolkit'
SHOWME = {
 'k2': [('A', 'thumb', 'Choice A', 'Opción A'), ('B', 'stop', 'Choice B', 'Opción B'), ('', 'pictures', 'I can point', 'Puedo señalar'), ('', 'clock', 'I need more time', 'Necesito más tiempo')],
 '35': [('A', 'thumb', 'Choice A', 'Opción A'), ('B', 'stop', 'Choice B', 'Opción B'), ('', 'heart', 'I agree', 'Estoy de acuerdo'), ('', 'chat2', 'I want to add on', 'Quiero agregar')],
 '68': [('', 'heart', 'I agree', 'Estoy de acuerdo'), ('', 'chat2', 'I want to add on', 'Quiero agregar'), ('', 'scale', 'I see it differently', 'Lo veo diferente'), ('', 'clock', 'I need more time', 'Necesito más tiempo')],
}

DAYINFO = {
 1: dict(title=('Look How Far We’ve Come', 'Mira cuánto hemos crecido'),
         summary='Growth happens a little at a time. We look back to August, name what we can do now, and name the effort that made it happen.',
         welcome=('This is our last week before winter break. Today we look back to the first day of school and see how much we have grown.', 'Esta es nuestra última semana antes de las vacaciones de invierno. Hoy miramos atrás al primer día de clases y vemos cuánto hemos crecido.'),
         hero='sunflower', reg3=('Proud of my growth', 'Orgulloso de mi crecimiento'),
         tag='Indiana SEL 1B Self-Awareness · 2C Self-Management',
         ground='Ground rule for the week: we compare ourselves to our own starting line, never to a classmate.'),
 2: dict(title=('Celebrate the Matchbook Way', 'Celebramos al estilo Matchbook'),
         summary='Celebrations are for everyone. We hype with clean words, invite people in, and keep bodies safe even when we are excited.',
         welcome=('This week has parties and celebrations. Today we practice how to celebrate so it is fun, safe, and respectful for everyone.', 'Esta semana hay fiestas y celebraciones. Hoy practicamos cómo celebrar para que sea divertido, seguro y respetuoso para todos.'),
         hero='star', reg3=('Excited and in control', 'Emocionado y en control'),
         tag='Indiana SEL 4A Relationship Skills · 2A Self-Management',
         ground='Ground rule for today: we practice hype lines at a normal volume, and we name a put-down without saying it.'),
 3: dict(title=('Ready to Rest, Ready to Return', 'Listos para descansar, listos para regresar'),
         summary='Break is a time to rest. We pack one calm tool, choose one kind act, and set one small goal to come back to in January.',
         welcome=('Winter break is almost here. Today we get ready to rest, keep our calm tools with us, and plan how we will come back strong.', 'Las vacaciones de invierno ya casi llegan. Hoy nos preparamos para descansar, llevar nuestras herramientas de calma y planear cómo regresaremos fuertes.'),
         hero='target', reg3=('Calm and ready', 'Tranquilo y listo'),
         tag='Indiana SEL 1B Self-Awareness · 6B Critical Thinking',
         ground='Ground rule for today: break plans stay private. We share tools, kind acts, and goals, not trips or gifts.'),
}

L = {}
T_L = ('Look back. Celebrate. Get ready.', 'Mira atrás. Celebra. Prepárate.')

# ---------------- DAY 1 · Look How Far We've Come ----------------
L[(1, 'k2')] = dict(
  target=('I can name something I learned to do this year.', 'Puedo nombrar algo que aprendí a hacer este año.'),
  oitems=[('seed', 'I started', 'Empecé'), ('effort', 'I practiced', 'Practiqué'), ('sunflower', 'I grew', 'Crecí')],
  look=('Think back to the first day of school. Now you know our routines, your friends’ names, and how to calm your body. At first it was new. You practiced, and you grew. That is something to celebrate!', 'Piensa en el primer día de clases. Ahora conoces nuestras rutinas, los nombres de tus amigos y cómo calmar tu cuerpo. Al principio era nuevo. Practicaste y creciste. ¡Eso hay que celebrarlo!'),
  lookicons=[('seed', 'First day', 'Primer día'), ('effort', 'Practice', 'Práctica'), ('sunflower', 'I grew', 'Crecí'), ('star', 'Celebrate', 'Celebra')],
  video=('vW_b25YnPmc', 'Keep Trying, You’ll Get Better', 'Daniel Tiger’s Neighborhood · PBS KIDS'),
  watch=('What does Daniel do when something is hard?', '¿Qué hace Daniel cuando algo es difícil?'),
  share=('On the first day, Keyla did not know where to line up. She practiced every day. Now she lines up fast and helps a friend.', 'El primer día, Keyla no sabía dónde hacer fila. Practicó todos los días. Ahora hace fila rápido y ayuda a un amigo.'),
  A=('sunflower', '“I practiced, and I grew!”', '“¡Practiqué y crecí!”'), B=('stop', '“I am just lucky.”', '“Solo tengo suerte.”'),
  sframe=('Point to the choice that shows how Keyla grew.', 'Señala la opción que muestra cómo creció Keyla.'),
  answer_share='choice A, “I practiced, and I grew!”', name_it='We grow when we practice. Our hard work is something to celebrate.',
  ws='I Grew!',
  steps=[('pencil', 'Draw you on the first day of school.', 'Dibújate el primer día de clases.'), ('sunflower', 'Draw you now, doing something you learned.', 'Dibújate ahora, haciendo algo que aprendiste.')],
  picons=[('door', 'Lining up', 'Hacer fila'), ('lungs', 'Calm breathing', 'Respirar con calma'), ('book', 'Reading', 'Leer')],
  commit=('This year I learned to…', 'Este año aprendí a…'),
  home=('I Grew!', 'What is something you learned to do this year?', '¿Qué es algo que aprendiste a hacer este año?'),
  model='This year I learned to take a belly breath when I feel mad.',
  trans_h=('Keep Growing', 'Sigue creciendo'),
  trans=('Today, notice one thing you can do now that was hard on the first day.', 'Hoy, nota una cosa que puedes hacer ahora y que era difícil el primer día.'),
  trans_l=T_L, trans_icon='sunflower',
  behavior='If students start comparing (“I’m better than you”), use the quiet signal and say once: “We grow against ourselves, not each other. You versus you.” Then call on a student who named their own growth.',
  live='Responsible: “Marisol, you said you practiced lining up every day. That’s owning your growth.”',
  names=('Keyla', 'Josiah', 'Marisol', 'Darius'),
  evidence='The child draws a first-day picture and a now picture, and points to or names one thing they learned to do.',
  diff='Kindergarten: point to the pictures (lining up, calm breathing, reading) while an adult names them. Grade 1: say “Now I can ___.” Grade 2: write one word under the now picture.',
  answer='Any skill a child names is correct: routines, reading, counting, friends’ names, calm-down tools, writing their name. Keyla grew because she practiced.',
  pfields=['Draw you on the first day of school.', 'Draw you now, doing something you learned.'],
)
L[(1, '35')] = dict(
  target=('I can look back at my growth since August and name the effort that made it happen.', 'Puedo mirar mi crecimiento desde agosto y nombrar el esfuerzo que lo hizo posible.'),
  oitems=[('clock', 'Look back to August', 'Mira atrás hasta agosto'), ('effort', 'Name the effort', 'Nombra el esfuerzo'), ('star', 'Celebrate growth', 'Celebra el crecimiento')],
  look=('Growth is easy to miss because it happens a little at a time. Since August, you have learned new routines, new skills in reading and math, and new ways to handle big feelings. Growth does not come from luck. It comes from practice, mistakes, and trying again. Looking back helps you see how far you have come.', 'El crecimiento es fácil de pasar por alto porque sucede poco a poco. Desde agosto, aprendiste rutinas nuevas, habilidades nuevas en lectura y matemáticas, y formas nuevas de manejar sentimientos grandes. Crecer no viene de la suerte. Viene de practicar, equivocarse y volver a intentar. Mirar atrás te ayuda a ver cuánto has avanzado.'),
  video=('52ASxqViblo', 'What is Growth Mindset for Kids?', 'LittleYellowStar'),
  watch=('What does Baxter do when the guitar is harder than he expected?', '¿Qué hace Baxter cuando la guitarra es más difícil de lo que esperaba?'),
  share=('In August, Andre froze on multiplication facts and said, “I’m just bad at math.” He practiced a few minutes on most days. Now he knows his 5s and 10s and is working on his 6s.', 'En agosto, Andre se trababa con las tablas de multiplicar y decía: “Soy malo en matemáticas.” Practicó unos minutos casi todos los días. Ahora sabe las tablas del 5 y del 10 y está trabajando en la del 6.'),
  qs=[('What changed for Andre, and what caused the change?', '¿Qué cambió para Andre y qué causó el cambio?'), ('What could Andre say to himself now instead of “I’m bad at math”?', '¿Qué podría decirse Andre ahora en vez de “Soy malo en matemáticas”?')],
  callout=('Growth is not luck. It is practice you can see.', 'Crecer no es suerte. Es práctica que se nota.'),
  strong='A strong answer says Andre went from freezing to knowing his 5s and 10s, and the cause was steady practice, not luck. A new self-talk line: “I’m not done yet. I’m getting better at math.”',
  ws='Then and Now',
  steps=[('clock', 'Write one thing that was hard for you in August.', 'Escribe una cosa que era difícil para ti en agosto.'), ('star', 'Write what you can do now and the effort that got you there.', 'Escribe lo que puedes hacer ahora y el esfuerzo que te trajo hasta aquí.')],
  chips=[('Routines', 'Rutinas'), ('Reading', 'Lectura'), ('Math facts', 'Tablas de matemáticas'), ('Calm-down tools', 'Herramientas para calmarme'), ('Making friends', 'Hacer amigos')],
  commit=('One thing I grew in this year is…, because I…', 'Algo en lo que crecí este año es…, porque yo…'),
  home=('Then and Now', 'What is one thing you can do now that was hard in August?', '¿Qué es algo que puedes hacer ahora y que era difícil en agosto?'),
  model='One thing I grew in this year is reading longer chapters, because I kept reading even when it was hard.',
  trans_h=('See Your Growth', 'Mira tu crecimiento'),
  trans=('Today, catch yourself doing something that used to be hard. That is growth.', 'Hoy, nota cuando hagas algo que antes era difícil. Eso es crecer.'),
  trans_l=T_L, trans_icon='sunflower',
  behavior='If a student says, “I didn’t grow in anything,” answer privately during the worksheet: “Let’s look together. What can you do in this room now that you couldn’t on day one?” Point to the chips. Cold call the next stick and keep moving.',
  live='Responsible: “Sofia, you named the effort, not just the result. That’s owning your growth.”',
  names=('Lucia', 'Andre', 'Sofia', 'Malik'),
  evidence='The student names one thing that was hard in August, one thing they can do now, and a specific effort that caused the change.',
  diff='Grade 3: use the chips to name the skill. Grades 4–5: add one mistake that helped you grow. Students may draw and dictate.',
  answer='Andre went from freezing on facts to knowing his 5s and 10s; the cause was steady practice. A strong self-talk line uses “yet” or “getting better.” Any honest personal growth is correct: academic, social, or calm-down skills.',
  pfields=['In August, this was hard for me:', 'Now I can:', 'The effort that got me here:'],
)
L[(1, '68')] = dict(
  target=('I can measure my growth against my own starting line and explain the effort behind it.', 'Puedo medir mi crecimiento desde mi propio punto de partida y explicar el esfuerzo detrás de él.'),
  oitems=[('target', 'Your starting line', 'Tu punto de partida'), ('effort', 'The effort behind it', 'El esfuerzo detrás'), ('star', 'Own your progress', 'Reconoce tu progreso')],
  look=('The semester is almost done. The only fair comparison is you against your own starting line, not the person next to you. Growth shows up in grades, and it also shows up in habits: getting to class on time, staying calm in a conflict, asking for help, finishing work. Your brain changes when you practice, so progress is earned, not given.', 'El semestre casi termina. La única comparación justa eres tú contra tu propio punto de partida, no contra la persona de al lado. El crecimiento se ve en las calificaciones y también en los hábitos: llegar a tiempo a clase, mantener la calma en un conflicto, pedir ayuda, terminar el trabajo. Tu cerebro cambia cuando practicas, así que el progreso se gana, no se regala.'),
  video=('JC82Il2cjqA', 'You Can Learn Anything', 'Khan Academy'),
  watch=('What does the video say about people who seem “naturally” good at something?', '¿Qué dice el video sobre las personas que parecen “naturalmente” buenas en algo?'),
  share=('Jordan started the year missing assignments and arguing when a teacher corrected him. Now he turns in most of his work and takes feedback without arguing. His grades are not where he wants them yet.', 'Jordan empezó el año sin entregar tareas y discutiendo cuando un maestro lo corregía. Ahora entrega casi todo su trabajo y acepta comentarios sin discutir. Sus calificaciones todavía no están donde él quiere.'),
  qs=[('Did Jordan grow? What is your evidence?', '¿Creció Jordan? ¿Cuál es tu evidencia?'), ('Why does comparing yourself to other people hide your real growth?', '¿Por qué compararte con otras personas esconde tu crecimiento real?')],
  callout=('Measure from your own starting line.', 'Mide desde tu propio punto de partida.'),
  strong='A strong answer says yes: turning in work and taking feedback calmly are real growth, and grades usually catch up to habits. Comparing to others hides growth because everyone starts from a different place.',
  ws='My Semester Scorecard',
  steps=[('target', 'Rate yourself in August and now on three habits.', 'Califícate en agosto y ahora en tres hábitos.'), ('pencil', 'Write the effort behind your biggest jump.', 'Escribe el esfuerzo detrás de tu mayor avance.')],
  chips=[('On time', 'A tiempo'), ('Finishing work', 'Terminar el trabajo'), ('Calm in a conflict', 'Calma en un conflicto'), ('Asking for help', 'Pedir ayuda'), ('Taking feedback', 'Aceptar comentarios')],
  commit=('My biggest jump this semester was…, and the effort behind it was…', 'Mi mayor avance este semestre fue…, y el esfuerzo detrás fue…'),
  home=('My Semester Scorecard', 'What is one habit you got better at this semester?', '¿En qué hábito mejoraste este semestre?'),
  model='My biggest jump this semester was taking feedback without arguing, and the effort behind it was pausing before I respond.',
  trans_h=('Own Your Progress', 'Reconoce tu progreso'),
  trans=('Today, keep using the habit that got you here. Finish the semester strong.', 'Hoy, sigue usando el hábito que te trajo hasta aquí. Termina el semestre fuerte.'),
  trans_l=T_L, trans_icon='target',
  behavior='If students start roasting each other’s “starting line,” shut it down in one line: “We score ourselves, not each other.” Scorecards stay private; no one reads another student’s page. Cold call the next stick.',
  live='Responsible: “Brianna, you named a habit and the effort behind it. That’s owning your progress.”',
  names=('Camila', 'Jordan', 'Brianna', 'Isaiah'),
  evidence='The student rates three habits for August and now, circles the biggest jump, and names a specific effort behind it.',
  diff='Grade 6: choose habits from the chips. Grades 7–8: explain in one sentence why habits usually change before grades do. Accept oral responses.',
  answer='Jordan grew: turning in most work and taking feedback calmly are evidence. Comparing to others hides growth because starting lines differ. Any honest ratings are correct; the effort should be something the student did, such as pausing, using a planner, or asking for help.',
  pfields=['Habit 1: August 1 2 3 4 5 · Now 1 2 3 4 5', 'Habit 2: August 1 2 3 4 5 · Now 1 2 3 4 5', 'Habit 3: August 1 2 3 4 5 · Now 1 2 3 4 5', 'The effort behind my biggest jump:'],
)

# ---------------- DAY 2 · Celebrate the Matchbook Way ----------------
L[(2, 'k2')] = dict(
  target=('I can celebrate with a happy body that stays safe.', 'Puedo celebrar con un cuerpo feliz que se mantiene seguro.'),
  oitems=[('star', 'Cheer for friends', 'Animo a mis amigos'), ('hand', 'Safe hands and feet', 'Manos y pies seguros'), ('speech', 'Kind words', 'Palabras amables')],
  look=('Parties and celebrations are so fun! When we feel excited, our bodies want to run, jump, and shout. We can still celebrate safely: cheer for friends, use kind words, keep hands and feet safe, and use an inside voice when we are inside.', '¡Las fiestas y celebraciones son muy divertidas! Cuando estamos emocionados, nuestro cuerpo quiere correr, saltar y gritar. Igual podemos celebrar con seguridad: animar a los amigos, usar palabras amables, mantener las manos y los pies seguros y usar la voz de adentro cuando estamos adentro.'),
  lookicons=[('star', 'Cheer', 'Anima'), ('hand', 'Safe hands', 'Manos seguras'), ('speech', 'Kind words', 'Palabras amables'), ('ear', 'Inside voice', 'Voz de adentro')],
  video=('us-YYAviWq8', 'Be a Good Sport', 'Jack Hartmann Kids Music Channel'),
  watch=('What can you say to a friend to be a good sport?', '¿Qué le puedes decir a un amigo para ser buen compañero?'),
  share=('At the class party, music is playing. You feel so excited you want to run around the room.', 'En la fiesta de la clase hay música. Estás tan emocionado que quieres correr por todo el salón.'),
  A=('star', 'Dance in my space and cheer.', 'Bailo en mi espacio y animo.'), B=('stop', 'Run and crash into friends.', 'Corro y choco con mis amigos.'),
  sframe=('Point to the choice that celebrates safely.', 'Señala la opción que celebra con seguridad.'),
  answer_share='choice A, “Dance in my space and cheer.”', name_it='We can be excited and safe at the same time.',
  ws='Party Safe',
  steps=[('pencil', 'Color the safe ways to celebrate.', 'Colorea las formas seguras de celebrar.'), ('stop', 'Cross out the unsafe one.', 'Tacha la que no es segura.')],
  picons=[('star', 'Cheer for friends', 'Animo a mis amigos'), ('hand', 'Safe hands', 'Manos seguras'), ('ear', 'Inside voice', 'Voz de adentro')],
  commit=('At a party, I can celebrate by…', 'En una fiesta, puedo celebrar así:…'),
  home=('Party Safe', 'How can we celebrate safely together?', '¿Cómo podemos celebrar juntos de forma segura?'),
  model='At a party, I can celebrate by dancing in my space and cheering for my friends.',
  trans_h=('Celebrate Safely', 'Celebra con seguridad'),
  trans=('Today, if you feel excited, celebrate in your space with kind words.', 'Hoy, si te emocionas, celebra en tu espacio con palabras amables.'),
  trans_l=T_L, trans_icon='star',
  behavior='If excitement rises during the lesson, use the quiet signal and lead a silent cheer together: wiggle your fingers in the air with no sound. Say, “That’s excited and safe.” Then call on a student who is seated.',
  live='Safe: “Mateo, you did a silent cheer and kept your hands to yourself. That’s celebrating safely.”',
  names=('Nia', 'Mateo', 'Marisol', 'Darius'),
  evidence='The child colors the safe ways to celebrate, crosses out running and crashing, and shows or says one safe way to celebrate.',
  diff='Kindergarten: point to each picture while an adult names it, then show a silent cheer. Grade 1: say “I can celebrate by ___.” Grade 2: write one word for a safe celebration.',
  answer='Safe ways: cheering for friends, safe hands, an inside voice, dancing in your own space. Unsafe: running and crashing into friends.',
  pfields=['Color the safe ways: cheer for friends · safe hands · inside voice', 'Cross out: run and crash into friends.'],
)
L[(2, '35')] = dict(
  target=('I can celebrate in ways that are safe, respectful, and include everyone.', 'Puedo celebrar de formas seguras, respetuosas y que incluyen a todos.'),
  oitems=[('star', 'Lift others up', 'Anima a otros'), ('friends', 'Include everyone', 'Incluye a todos'), ('hand', 'Stay in control', 'Mantén el control')],
  look=('Celebrations are part of finishing strong: dances, class parties, the winter celebration, Friday Cypher. Excitement is great, but a celebration only works when it works for everyone. That means cheering without put-downs, inviting people in, following the adults’ signals even when you are hyped, and keeping hands and bodies safe.', 'Las celebraciones son parte de terminar fuertes: bailes, fiestas de clase, la celebración de invierno, el Cypher del viernes. La emoción es buena, pero una celebración solo funciona cuando funciona para todos. Eso significa animar sin insultos, invitar a otros, seguir las señales de los adultos aunque estés muy emocionado y mantener las manos y el cuerpo seguros.'),
  video=('m5yCOSHeYn4', 'Kid President’s 20 Things We Should Say More Often', 'SoulPancake'),
  watch=('Which thing that Kid President says could make someone feel celebrated?', '¿Qué cosa que dice Kid President podría hacer que alguien se sienta celebrado?'),
  share=('At the class party, a group starts a dance circle. Lucia wants to join, but someone says, “Nah, you can’t dance.” Some kids laugh. The music gets louder, and kids start pushing to get in.', 'En la fiesta de la clase, un grupo empieza un círculo de baile. Lucia quiere entrar, pero alguien dice: “No, tú no sabes bailar.” Algunos se ríen. La música sube y empiezan a empujarse para entrar.'),
  qs=[('What would make this celebration work for everyone?', '¿Qué haría que esta celebración funcione para todos?'), ('What could someone say to Lucia instead?', '¿Qué le podría decir alguien a Lucia en su lugar?')],
  callout=('A celebration is only fun if it is fun for everyone.', 'Una celebración solo es divertida si es divertida para todos.'),
  strong='A strong answer names inviting Lucia in, no put-downs, and taking turns in the circle without pushing, and gives a line like “Come on in, you’ve got this!”',
  ws='Celebrate the Matchbook Way',
  steps=[('pencil', 'Sort each move: celebrates everyone or ruins it.', 'Clasifica cada acción: celebra a todos o lo arruina.'), ('star', 'Write a hype line you can use at the next celebration.', 'Escribe una frase de ánimo que puedas usar en la próxima celebración.')],
  chips=[('“Let’s go, you’ve got this!”', '“¡Vamos, tú puedes!”'), ('“Come join us!”', '“¡Ven con nosotros!”'), ('Take turns', 'Tomar turnos'), ('Follow the adult’s signal', 'Seguir la señal del adulto'), ('Safe hands', 'Manos seguras')],
  commit=('At our next celebration, I will…', 'En nuestra próxima celebración, yo…'),
  home=('Celebrate the Matchbook Way', 'What makes a celebration fun for everyone?', '¿Qué hace que una celebración sea divertida para todos?'),
  model='At our next celebration, I will invite someone in and say, “Let’s go, you’ve got this!”',
  trans_h=('Lift Others Up', 'Anima a otros'),
  trans=('Today, give one shout-out that lifts someone up.', 'Hoy, da un reconocimiento que anime a alguien.'),
  trans_l=T_L, trans_icon='star',
  behavior='If hype lines get loud or turn into roasts, model the volume once and say: “Hype lifts people up. Roasts push people out.” Cold call the next stick for a hype line at a normal volume.',
  live='Respectful: “Andre, your hype line was loud enough to hear and kind enough to share. That’s celebrating the Matchbook way.”',
  names=('Lucia', 'Andre', 'Sofia', 'Malik'),
  evidence='The student sorts the moves correctly and writes a hype line that lifts someone up with no put-down.',
  diff='Grade 3: use the chips for the hype line. Grades 4–5: explain why a put-down can ruin a celebration even if it is “just a joke.” Students may draw and dictate.',
  answer='Celebrates everyone: invite someone in, take turns, follow the adult’s signal. Ruins it: “you can’t dance,” pushing to get in, laughing at someone. A strong line to Lucia: “Come on in, you’ve got this!”',
  pfields=['Sort: invite someone in · “you can’t dance” · take turns · push to get in · follow the adult’s signal · laugh at someone', 'Celebrates everyone:', 'Ruins it:', 'My hype line:'],
)
L[(2, '68')] = dict(
  target=('I can celebrate wins with energy and respect, keeping words clean and hands safe.', 'Puedo celebrar los triunfos con energía y respeto, con palabras limpias y manos seguras.'),
  oitems=[('mic', 'Hype with clean words', 'Anima con palabras limpias'), ('friends', 'Respect the other side', 'Respeta al otro lado'), ('shield', 'Keep it safe', 'Mantenlo seguro')],
  look=('Middle school celebrations get loud, and that is fine. The line gets crossed when hype turns into roasting, cursing, trash talk that gets personal, or bodies that get out of control. The best athletes celebrate hard and still respect their opponents. Celebrating with class shows people you can be trusted with more events and more fun.', 'Las celebraciones en la secundaria son ruidosas, y está bien. Se pasa la raya cuando el ánimo se convierte en burlas, groserías, provocaciones personales o cuerpos fuera de control. Los mejores atletas celebran con todo y aun así respetan a sus oponentes. Celebrar con clase demuestra que se te puede confiar más eventos y más diversión.'),
  video=('a1mdxzs2ASo', 'Beautiful Olympic Spirit moments at the winter Olympics!', 'Olympics'),
  watch=('What do the athletes do for their opponents, even in the middle of competing?', '¿Qué hacen los atletas por sus oponentes, incluso en medio de la competencia?'),
  share=('At a grade-level dance, Isaiah’s class wins the dance-off. His friends start chanting a curse word at the other class, and someone shoves a student from the other side.', 'En un baile del grado, la clase de Isaiah gana la competencia de baile. Sus amigos empiezan a gritarle una grosería a la otra clase, y alguien empuja a un estudiante del otro lado.'),
  qs=[('Where did the celebration cross the line?', '¿En qué momento la celebración se pasó de la raya?'), ('What could the winning class do instead to celebrate hard and keep respect?', '¿Qué podría hacer la clase ganadora para celebrar con todo y mantener el respeto?')],
  callout=('Celebrate hard. Keep it clean. Keep it safe.', 'Celebra con todo. Mantenlo limpio. Mantenlo seguro.'),
  strong='A strong answer names the curse-word chant and the shove as the line, and suggests a clean chant, a “good game” or fist bump to the other class, and stepping back from anyone getting heated. Celebrating with respect keeps events like this happening.',
  ws='Celebrate With Class',
  steps=[('scale', 'Sort: hype or over the line.', 'Clasifica: ánimo o se pasa de la raya.'), ('mic', 'Write a clean celebration line and a respect move.', 'Escribe una frase limpia para celebrar y una acción de respeto.')],
  chips=[('“Let’s gooo!”', '“¡Vamos!”'), ('“Good game.”', '“Buen juego.”'), ('Handshake or fist bump', 'Saludo de mano o de puño'), ('Clean chant', 'Porra limpia'), ('Step back if it gets heated', 'Retírate si se calienta')],
  commit=('The next time we celebrate, I will hype with… and show respect by…', 'La próxima vez que celebremos, animaré con… y mostraré respeto así:…'),
  home=('Celebrate With Class', 'What does a good winner do?', '¿Qué hace un buen ganador?'),
  model='The next time we celebrate, I will hype with “Let’s gooo!” and show respect by saying “good game” to the other side.',
  trans_h=('Celebrate With Class', 'Celebra con clase'),
  trans=('Today, keep your hype clean and your hands safe. Celebrate people, not at people.', 'Hoy, mantén tu ánimo limpio y tus manos seguras. Celebra a las personas, no te burles de ellas.'),
  trans_l=T_L, trans_icon='mic',
  behavior='If students test the line by saying real curse words “as examples,” stop it right away: “We name it, we don’t say it.” Redirect to the clean line and cold call the next stick.',
  live='Respectful: “Camila, saying ‘good game’ to the other side is a power move. That’s celebrating with class.”',
  names=('Camila', 'Jordan', 'Brianna', 'Isaiah'),
  evidence='The student sorts hype from over-the-line moves and writes a clean celebration line plus one respect move toward the other side.',
  diff='Grade 6: use the chips for the line and the respect move. Grades 7–8: explain how one person crossing the line can cost the whole grade an event. Accept oral responses.',
  answer='Hype: clean chant, “good game,” fist bump. Over the line: cursing at the other side, shoving, personal trash talk. A strong plan pairs a clean line with a respect move such as “good game” or a fist bump.',
  pfields=['Sort: clean chant · cursing at the other side · “good game” · shoving · fist bump · personal trash talk', 'Hype:', 'Over the line:', 'My clean celebration line and respect move:'],
)

# ---------------- DAY 3 · Ready to Rest, Ready to Return ----------------
L[(3, 'k2')] = dict(
  target=('I can take my calm tools and kind words with me on winter break.', 'Puedo llevar mis herramientas de calma y mis palabras amables a las vacaciones de invierno.'),
  oitems=[('lungs', 'Calm tools', 'Herramientas de calma'), ('heart', 'Kind words', 'Palabras amables'), ('door', 'Come back ready', 'Regreso listo')],
  look=('Winter break is coming. Some days of break feel fun and busy. Some days feel quiet, or we might miss school and our friends. All of those feelings are okay. Our calm tools come with us: belly breaths, counting to four, and kind words. And school will be right here when we come back!', 'Ya vienen las vacaciones de invierno. Algunos días se sienten divertidos y ocupados. Otros días se sienten tranquilos, o tal vez extrañamos la escuela y a nuestros amigos. Todos esos sentimientos están bien. Nuestras herramientas de calma vienen con nosotros: respirar con la barriga, contar hasta cuatro y las palabras amables. ¡Y la escuela estará aquí cuando regresemos!'),
  lookicons=[('lungs', 'Belly breath', 'Respirar con la barriga'), ('clock', 'Count to 4', 'Cuenta hasta 4'), ('heart', 'Kind words', 'Palabras amables'), ('door', 'Back in January', 'De regreso en enero')],
  video=('trHsHWzu6Qw', 'Elmo’s Learning About Kindness!', 'Sesame Street'),
  watch=('What is one kind thing Elmo learns to do?', '¿Qué cosa amable aprende a hacer Elmo?'),
  share=('At the park, a kid takes the swing you were waiting for. You feel mad.', 'En el parque, un niño toma el columpio que estabas esperando. Te enojas.'),
  A=('lungs', 'Take a belly breath and use kind words.', 'Respiro con la barriga y uso palabras amables.'), B=('stop', 'Yell and push.', 'Grito y empujo.'),
  sframe=('Point to the choice you can use on break.', 'Señala la opción que puedes usar en las vacaciones.'),
  answer_share='choice A, “Take a belly breath and use kind words.”', name_it='Our calm tools work everywhere, at school and on break.',
  ws='My Calm Backpack',
  steps=[('pencil', 'Color the tools to pack in your calm backpack.', 'Colorea las herramientas para tu mochila de calma.'), ('heart', 'Draw one kind thing you can do on break.', 'Dibuja una cosa amable que puedes hacer en las vacaciones.')],
  picons=[('lungs', 'Belly breath', 'Respirar con la barriga'), ('clock', 'Count to 4', 'Cuenta hasta 4'), ('heart', 'Kind words', 'Palabras amables')],
  commit=('On break, I can stay calm by…', 'En las vacaciones, puedo mantener la calma así:…'),
  home=('My Calm Backpack', 'What is one kind thing we can do for someone this winter?', '¿Qué cosa amable podemos hacer por alguien este invierno?'),
  model='On break, I can stay calm by taking a belly breath and counting to four.',
  trans_h=('Pack Your Calm', 'Empaca tu calma'),
  trans=('Today, practice one calm tool so it is ready for break.', 'Hoy, practica una herramienta de calma para que esté lista para las vacaciones.'),
  trans_l=T_L, trans_icon='lungs',
  behavior='If students start calling out gifts or trips, redirect kindly: “Today we pack calm tools, not presents. Show me your belly breath.” Keep every share about tools and kind acts, not plans.',
  live='Safe: “Keyla, you showed a slow belly breath. That’s packing your calm.”',
  names=('Keyla', 'Josiah', 'Marisol', 'Darius'),
  evidence='The child colors at least two calm tools, draws one kind act, and shows or names one tool to use on break.',
  diff='Kindergarten: point to each tool while an adult models it. Grade 1: say “On break I can ___.” Grade 2: write the name of one tool and one kind act.',
  answer='All three tools are correct: belly breath, counting to four, kind words. Any safe, kind act a child draws is correct: sharing, helping, saying thank you, drawing a card.',
  pfields=['Color the tools to pack: belly breath · count to 4 · kind words', 'Draw one kind thing you can do on break.'],
)
L[(3, '35')] = dict(
  target=('I can make a simple plan to rest, stay calm, and come back ready in January.', 'Puedo hacer un plan sencillo para descansar, mantener la calma y regresar listo en enero.'),
  oitems=[('bed', 'Rest and recharge', 'Descansa y recarga'), ('lungs', 'Keep a calm tool', 'Ten una herramienta de calma'), ('target', 'Set a January goal', 'Fija una meta para enero')],
  look=('A break is a chance to rest and recharge. Breaks feel different for everyone: exciting, boring, busy, or quiet, and some people miss school. Whatever it feels like, two things help: keeping one calm tool ready, and having one small goal to come back to. A goal is specific and doable, like “read 15 minutes most days,” not “be better.”', 'Las vacaciones son una oportunidad para descansar y recargar energía. Se sienten diferentes para cada persona: emocionantes, aburridas, ocupadas o tranquilas, y algunos extrañan la escuela. Sea como sea, dos cosas ayudan: tener lista una herramienta de calma y tener una meta pequeña para cuando regreses. Una meta es específica y posible, como “leer 15 minutos casi todos los días,” no “ser mejor.”'),
  video=('1coLSh71tdc', 'Setting Goals Explained for Elementary Students', 'Fresberg Cartoon'),
  watch=('How do they turn a big idea into a goal you can actually do?', '¿Cómo convierten una idea grande en una meta que sí puedes cumplir?'),
  share=('Malik says, “My goal is to be good at reading.” Sofia says, “My goal is to read 15 minutes before bed four nights a week.”', 'Malik dice: “Mi meta es ser bueno en lectura.” Sofia dice: “Mi meta es leer 15 minutos antes de dormir cuatro noches a la semana.”'),
  qs=[('Whose goal is easier to actually do? Why?', '¿La meta de quién es más fácil de cumplir? ¿Por qué?'), ('How could Malik make his goal specific?', '¿Cómo podría Malik hacer su meta más específica?')],
  callout=('Small and specific beats big and blurry.', 'Pequeña y específica le gana a grande y borrosa.'),
  strong='A strong answer picks Sofia’s goal because it says what, how long, and how often, and rewrites Malik’s as something like “read one chapter every day after lunch.”',
  ws='Ready to Return',
  steps=[('lungs', 'Choose one calm tool to keep ready on break.', 'Elige una herramienta de calma para tener lista en las vacaciones.'), ('target', 'Write one small, specific goal for January.', 'Escribe una meta pequeña y específica para enero.')],
  chips=[('Belly breathing', 'Respirar con la barriga'), ('Count to ten', 'Contar hasta diez'), ('Read 15 minutes', 'Leer 15 minutos'), ('Practice math facts', 'Practicar las tablas'), ('One kind act', 'Un acto amable')],
  commit=('When we come back in January, my goal is…', 'Cuando regresemos en enero, mi meta es…'),
  home=('Ready to Return', 'What is one small goal you want to work on in January?', '¿Qué meta pequeña quieres trabajar en enero?'),
  model='When we come back in January, my goal is to practice my 6s facts for five minutes a day.',
  trans_h=('Ready to Return', 'Listos para regresar'),
  trans=('Today, finish strong. Your January goal starts with today’s effort.', 'Hoy, termina fuerte. Tu meta de enero empieza con el esfuerzo de hoy.'),
  trans_l=T_L, trans_icon='target',
  behavior='If students start comparing break plans or gifts, redirect: “Plans stay private. Today we only write tools and goals.” If a student seems worried about break, check in privately after the lesson and follow the school’s usual support steps.',
  live='Responsible: “Lucia, your goal says what, how long, and how often. That’s a goal you can actually do.”',
  names=('Lucia', 'Andre', 'Sofia', 'Malik'),
  evidence='The student names a calm tool for break and writes a January goal that says what, how long, and how often, plus a first step.',
  diff='Grade 3: use the chips for the tool and the goal. Grades 4–5: explain why a specific goal is easier to keep than a big one. Students may draw and dictate.',
  answer='Sofia’s goal is easier to do because it is specific (what, how long, how often). A specific rewrite of Malik’s goal names a time and an amount. Any calm tool is correct; any specific, doable goal is correct, including non-academic goals.',
  pfields=['My calm tool for break:', 'My January goal (what, how long, how often):', 'My first step:'],
)
L[(3, '68')] = dict(
  target=('I can set a SMART goal for January and plan how I will reset when we come back.', 'Puedo fijar una meta SMART para enero y planear cómo me voy a reajustar cuando regresemos.'),
  oitems=[('bed', 'Rest on purpose', 'Descansa con intención'), ('target', 'Set a SMART goal', 'Fija una meta SMART'), ('door', 'Plan your return', 'Planea tu regreso')],
  look=('Time off can reset you or knock you off track. The difference is a plan. A SMART goal is Specific, Measurable, Achievable, Relevant, and Time-bound. It turns “do better next semester” into something you can track. Pair it with a return plan: what you will do the first morning back to get on routine fast.', 'El tiempo libre te puede reajustar o sacarte del camino. La diferencia es un plan. Una meta SMART es específica, medible, alcanzable, relevante y con fecha límite. Convierte “hacerlo mejor el próximo semestre” en algo que puedes seguir. Combínala con un plan de regreso: qué harás la primera mañana de vuelta para retomar la rutina rápido.'),
  video=('xQuFcjwi1yo', 'SMART Goals for Students', 'Twinkl USA'),
  watch=('What does each letter in SMART stand for?', '¿Qué significa cada letra de SMART?'),
  share=('Brianna writes, “Next semester I’ll get better grades.” Isaiah writes, “By January 29, I will turn in every math assignment on time, and I will check my grades every Friday.”', 'Brianna escribe: “El próximo semestre sacaré mejores calificaciones.” Isaiah escribe: “Para el 29 de enero, entregaré a tiempo todas las tareas de matemáticas y revisaré mis calificaciones cada viernes.”'),
  qs=[('Which goal is SMART, and which letters does it hit?', '¿Cuál meta es SMART y qué letras cumple?'), ('How would you rewrite Brianna’s goal so it is SMART?', '¿Cómo reescribirías la meta de Brianna para que sea SMART?')],
  callout=('A goal you can measure is a goal you can win.', 'Una meta que puedes medir es una meta que puedes ganar.'),
  strong='A strong answer says Isaiah’s goal is SMART: specific (every math assignment), measurable (on time, checked weekly), achievable, relevant to grades, and time-bound (January 29). A rewrite of Brianna’s: “By the end of January, I will raise my science grade by finishing every lab and checking my grades every Friday.”',
  ws='My SMART Reset',
  steps=[('target', 'Write a SMART goal for January.', 'Escribe una meta SMART para enero.'), ('door', 'Write your first-day-back plan.', 'Escribe tu plan para el primer día de regreso.')],
  chips=[('Specific', 'Específica'), ('Measurable', 'Medible'), ('Achievable', 'Alcanzable'), ('Relevant', 'Relevante'), ('Time-bound', 'Con fecha límite')],
  commit=('My SMART goal for January is…', 'Mi meta SMART para enero es…'),
  home=('My SMART Reset', 'What is one goal you want to reach by the end of January?', '¿Qué meta quieres alcanzar para fines de enero?'),
  model='My SMART goal for January is to turn in every ELA assignment on time through January 29 and check my grades every Friday.',
  trans_h=('Finish Strong', 'Termina fuerte'),
  trans=('Today counts. Finish the semester strong, then rest on purpose.', 'Hoy cuenta. Termina el semestre fuerte y luego descansa con intención.'),
  trans_l=T_L, trans_icon='door',
  behavior='If students say goals are corny, keep it real: “Then make one about something you actually care about: a sport, art, music, grades.” Accept non-academic goals. Cold call the next stick.',
  live='Responsible: “Isaiah, your goal has a date and a way to measure it. That’s a goal you can win.”',
  names=('Camila', 'Jordan', 'Brianna', 'Isaiah'),
  evidence='The student writes a goal with a specific target, a way to measure it, and a date, plus a concrete first-day-back plan.',
  diff='Grade 6: use the chips to check each letter. Grades 7–8: name one obstacle and how you will handle it. Accept oral responses.',
  answer='Isaiah’s goal is SMART; Brianna’s is not (no target, no measure, no date). Any goal with a clear target, a measure, and a date is correct, including non-academic goals. A strong return plan names a concrete first-morning action, such as checking the planner or getting to class early.',
  pfields=['S · What exactly:', 'M · How I will measure it:', 'T · By when:', 'My first-day-back plan:'],
)

# K-2 rooms can teach the day-matched Lee & Tee topic instead.
LEETEE = {1: ('00-our-morning-meeting', 'Our Morning Meeting'), 2: ('11-right-size-voice', 'Right-Size Voice'),
          3: ('03-belly-breathing', 'Belly Breathing')}
HUB_MM_P = 'Three 15-minute lessons with the established six phases for the last week before winter break: look how far we have come, celebrate the Matchbook way, and ready to rest, ready to return. Thursday, December 17: Morning Spark (Would You Rather), then Friday Cypher moves to Thursday. No school for students Friday, December 18.'
HUB_INTRO = 'Lessons on seeing your own growth, celebrating with respect, and getting ready to rest and return. Monday through Wednesday instruction; Thursday is Morning Spark, then Friday Cypher. No school for students Friday.'
