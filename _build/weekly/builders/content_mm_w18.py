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

SUBTITLE = 'Look back at how far we have come, then build something winter for our school: one project over two days, on display before break.'
INTRO_H = 'Finish Strong, Shine Bright: Growth, Then Winter Creation Days'
INTRO_P = 'The last week before winter break opens with growth: students see how far they have come since August. Tuesday and Wednesday are Winter Creation Days: Morning Spark and Morning Meeting become build time for one project over two days. K–2 makes pipe cleaner crafts. Grades 3–8 make ornaments for the hallway trees or a piece for the door decoration contest. Thursday’s Morning Spark is setup time, so every creation is on display before Friday Cypher on Thursday.'
SCHEDULE_PS = ['<b>Monday, December 14:</b> Look How Far We’ve Come (six-phase lesson).', '<b>Tuesday, December 15 and Wednesday, December 16:</b> Winter Creation Days. Morning Spark and Morning Meeting are both build time. Each room picks its option on Tuesday and finishes the same project on Wednesday.', '<b>Thursday, December 17:</b> the last school day before break. Morning Spark is setup time: ornaments go on the hallway trees and door pieces go up. Then Friday Cypher moves to Thursday at the usual Morning Meeting time.', '<b>Friday, December 18:</b> no school for students.']
CARDS_H = 'Monday lesson and Winter Creation Days'
GUIDE_H = 'Teach Finish Strong, Shine Bright'
GUIDE_P = 'Monday is the six-phase lesson on growth: look how far we have come. Tuesday and Wednesday are Winter Creation Days, one project over two days: plan and build on Tuesday, finish and show on Wednesday. Each deck has premade option slides; show your room’s option and skip the rest. K–2 picks one of two pipe cleaner crafts. Grades 3–8 pick Option A, ornaments for the hallway trees, or Option B, a piece for the door decoration contest. Morning Spark on those days hands straight into build time, and Thursday’s Morning Spark is setup time before Friday Cypher on Thursday.'
PRIVACY_P = ('<b>Respect and privacy, every day:</b> growth is measured against each student’s own starting line, never against a classmate, and scorecards and goals stay private unless a student chooses to share. '
             'Winter break looks different for every family. Students do not share travel, gifts, or home plans; the lessons stay on calm tools, kind acts, and goals. Some students feel excited about break and some feel worried or will miss school, and both are okay. '
             'If a share points to a worry about break or a safety concern, say: “Thank you for telling me. Let’s talk after,” and follow the school’s support and reporting steps privately. '
             'Welcome responses by writing, drawing, speaking, pointing, signing, or a student’s usual communication tool, and in any language.')
LIVESCHOOL_P = '<b>LiveSchool points:</b> award during the work, name the Safe, Respectful, or Responsible behavior out loud, then tap. Each lesson script includes the exact words. Monday, connect points to growth students can see. On Winter Creation Days, award points for safe tool use, sharing materials, doing a job, helping without taking over, and leading clean-up. About four positives for every correction. Never award points for being quiet or for finishing first.'
BEHAVIOR_P = '<b>Behavior supports:</b> the last week before break brings big energy, and build days add scissors, glue, and pipe cleaners. Materials stay in the bin until the build slide; one short reminder names the expectation, then keep moving. Unsafe tool use means the tool rests and the student takes a holding or gluing role for the day. Each day’s Transition note has the exact words for the most likely disruption. Safety comes first: any unsafe behavior gets immediate adult support through the school’s usual steps.'
JUMP_EXTRA = ['Thursday December 17: Morning Spark is setup time in <b>Morning Spark</b> (Spark and Ember Week 10), then Friday Cypher moves to Thursday.', 'Friday December 18: no school for students.']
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

from content_mm_w18_craft import CRAFT_DAYINFO, CRAFT_L, CRAFT_DAYS, PHOTO, PHOTO_ALT  # Tuesday and Wednesday: Winter Creation Days
DAYINFO.update(CRAFT_DAYINFO); L.update(CRAFT_L)
# K-2 rooms can teach the day-matched Lee & Tee topic instead.
LEETEE = {1: ('00-our-morning-meeting', 'Our Morning Meeting')}  # Tuesday and Wednesday are build days for K-2 too
HUB_MM_P = 'Monday is a 15-minute six-phase lesson on growth. Tuesday and Wednesday are Winter Creation Days: Morning Spark and Morning Meeting become build time for one project (K–2 pipe cleaner crafts; grades 3–8 hallway tree ornaments or the door decoration contest). Thursday, December 17: Morning Spark is setup time, then Friday Cypher moves to Thursday. No school for students Friday, December 18.'
HUB_INTRO = 'Monday: seeing your own growth. Tuesday and Wednesday: Winter Creation Days, one project over two days. Thursday: Morning Spark setup, then Friday Cypher. No school for students Friday.'
